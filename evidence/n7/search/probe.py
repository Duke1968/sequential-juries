import numpy as np
from ctypes import CDLL,c_int,c_char_p,c_void_p
from pathlib import Path
from collections import Counter
import csv,sys
lib=CDLL(str(Path(__file__).parent/'.build'/'probe.so'))
lib.eval_batch.argtypes=[c_int,c_void_p,c_int,c_char_p,c_void_p]
lib.eval_full.argtypes=[c_int,c_void_p,c_void_p,c_void_p]
lib.eval_batch.restype=lib.eval_full.restype=None
def batch(a,orders):
    a=np.ascontiguousarray(a,dtype=np.float64).reshape(-1,7)
    out=np.empty((len(a),len(orders)),dtype=np.float64)
    for o in orders: assert ''.join(sorted(o))=='0123456'
    lib.eval_batch(len(a),a.ctypes.data,len(orders),''.join(orders).encode(),out.ctypes.data)
    return out
def full(a):
    a=np.ascontiguousarray(a,dtype=np.float64).reshape(-1,7)
    v=np.empty((len(a),2),dtype=np.float64)
    o=np.empty((len(a),2),dtype=np.int32)
    lib.eval_full(len(a),a.ctypes.data,o.ctypes.data,v.ctypes.data)
    return np.char.zfill(o.astype(str),7),v
def records(filename):
    orders=Counter()
    leaders={}
    for r in csv.reader(open(filename)):
        if len(r)!=11:continue
        o=r[7]
        orders.update([o,r[8]])
        v=float(r[-1])
        if v>1e-12 and (o not in leaders or v>leaders[o][0]):leaders[o]=(v,np.array(r[:7],dtype=float)/1e9)
    return list(orders),leaders
def grids(a):
    # first feasible approximation on each denominator
    d=np.arange(8,4001)
    b=np.rint(d[:,None]*a).astype(np.int32)
    take=(b[:,0]>0)&(b[:,6]<d)&(np.diff(b)>0).all(1)
    return d[take],b[take]
def simple(target,a,orders):
    rel=[target]+[o for o in orders if o!=target]
    d,b=grids(a)
    screen=batch(b/d[:,None],rel)
    ok=(screen[:,0]>screen[:,1:].max(1)+1e-11)
    for y,n in zip(b[ok][:10],d[ok][:10]):
        o,v=full(y/n)
        gap=v[0,0]-v[0,1]
        if o[0,0]==target and gap>1e-11:
            return int(n),tuple(map(int,y)),str(o[0,1]),float(gap)
def tune(target,a,orders,seed,n=70):
    rng=np.random.default_rng(seed)
    keep=20;pop=np.repeat(a[None,:],keep,axis=0)
    rel=[target]+[o for o in orders if o!=target]
    prev=None
    for it in range(n):
        s=.04*(.05**(it/n))
        p=pop[rng.integers(keep,size=320)]
        mode=rng.integers(3,size=(len(p),1))
        delta=np.diff(p,prepend=0)
        m=np.where(mode==0,np.cumsum(delta*np.exp(rng.normal(size=p.shape)*.2),axis=1),p+rng.normal(size=p.shape)*s*p[:,6:]*np.where(mode==1,1,.05))
        m=np.sort(m,axis=1)*np.exp(rng.normal(size=(len(p),1))*.06)
        m=np.vstack([pop,m[(m[:,0]>0)&(m[:,6]<1)]])
        for k in range(8):
            values=batch(m,rel)
            score=values[:,0]-values[:,1:].max(1)
            ii=np.argsort(-score)
            if prev is None or not np.array_equal(prev,m[ii[0]]):
                top,v=full(m[ii[0]])
                if top[0,0]!=target or top[0,1] not in rel:
                    rel+= [x for x in top[0] if x not in rel]
                    continue
            prev=m[ii[0]].copy()
            break
        pop=m[ii[:keep]]
    return pop[0],simple(target,pop[0],rel)
if __name__=='__main__':
    orders,leaders=records(sys.argv[1])
    with open('simple.txt','w') as f:
        for i,(o,(gap,a)) in enumerate(sorted(leaders.items())):
            y=simple(o,a,orders)
            print(o,'raw',y,file=f,flush=True)
            x,e=tune(o,a,orders,100+i)
            print(o,'refined',e,'near',' '.join(f'{u:.9f}' for u in x),file=f,flush=True)
    print('[PASS] local exploration',len(leaders),'orders')
