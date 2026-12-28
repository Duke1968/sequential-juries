"""Target a return to a previous strict winner on a fixed ability ray."""
from proposal import np,known,batch,full
from verify import certificate, rows
def between(a):
    d=a[0,-1]
    den=np.unique(np.rint(d/np.linspace(.03,.999,105)).astype(int))
    den=den[den>d][::-1]
    vals=batch((a[:,None,:]/den[None,:,None]).reshape(-1,7),known).reshape((len(a),len(den),8))
    best=vals.argmax(2)
    distinct=(np.diff(np.sort(best,1),axis=1)!=0).sum(1)+1
    n=(np.diff(best,axis=1)!=0).sum(1)+1
    ix=np.nonzero((n>=6)&(distinct>=5))[0]
    opt=None
    mx=0
    for i in ix:
        pos=np.r_[0,np.nonzero(np.diff(best[i])!=0)[0]+1,len(den)]
        point=np.sort(vals[i],axis=1)
        score=point[:,-1]-point[:,-2]
        ids=np.array([l+np.argmax(score[l:r]) for l,r in zip(pos[:-1],pos[1:])])
        gap=score[ids].min()
        if gap>max(mx,1e-12):
            oo,v=full(a[i]/den[ids,None])
            g=(v[:,0]-v[:,1]).min()
            if g>max(mx,1e-12):
                opt=(tuple(map(int,a[i])),tuple(map(int,den[ids])))
                mx=g
    return opt
def seek(seed,n):
 rng=np.random.default_rng(seed)
 k=200
 for d in range(19,n):
    x=rng.uniform(.30,.37,size=(k,1))
    a=np.rint(x*d)
    z=np.rint(rng.uniform(.72,.79,size=(k,1))*d)
    y=np.rint(rng.uniform(.92,.956,size=(k,1))*d)
    p=np.c_[a-1,a,a+1,z,y,y+1,np.full(k,d)]
    b=between(p)
    if b:
        print('[PASS] sampled base',b)
        if b[0]==rows[1][1] and list(b[1])==rows[1][2]:
            for d,name in zip(b[1],rows[1][3]): certificate(b[0],d,name)
            print('[PASS] six sampled winners on the same ray verified globally')
        return b
if __name__=='__main__':seek(12,1800)
