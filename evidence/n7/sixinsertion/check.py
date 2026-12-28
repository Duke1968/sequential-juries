"""Exact comparisons outside the prior stopped insertion criterion."""
import sys
from pathlib import Path
from random import Random
from fractions import Fraction as Q
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sixstrong'))
from trio import K,theta,a_slope,advance,root,rho,joint

def value(order):
    states=root(order[0].as_integer_ratio())
    value=order[0]/4
    n=1
    last=Q()
    for i,t in enumerate(order[1:],2):
        states,g=advance(states,t.as_integer_ratio(),i)
        if i<7:
            n+=int(g>0)
            value+=g
        else:last=g
    return value,n==6 and not last

def case(row,i):
    x,y,z,b,c,d,a=row
    if not (row[i]<a<min(z,b,d) and d<c):return
    if i==1 and y<=x/2:return
    if i==0 and y<a:return
    if b<2*c and d>K(b/2,c):return
    h=row[i]
    u=Q() if i==0 else x/2
    lam=a*(h*h-u*u)/(h*(a*a-u*u))
    omit=row[:i]+row[i+1:-1]
    swap=row[:i]+(a,)+row[i+1:-1]
    prev,canonical=value(row)
    delete,_=value(omit)
    future,_=value(swap)
    assert (1-lam)*delete+lam*future>prev,(row,i)
    if canonical:
        A=sorted(row)
        codes=[''.join(str(A.index(v)) for v in order) for order in [row,omit+(h,a),swap+(h,)]]
        vals=[rho(A,o) for o in codes]
        assert vals==[joint(A,o) for o in codes]
        assert max(vals[1:])>vals[0]
    return i,c>theta(b) and a_slope(z/2,b,c,d)<0,canonical,d>2*a

def run():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(8801)
    tests=[]
    for _ in range(1800):
        x,h,a,z,b,d,c=[Q(w,200) for w in rng.sample(range(1,200),7)]
        h,a,z,b,d,c=sorted([h,a,z,b,d,c])
        for B,D in [(b,d),(d,b)]:
            for i in range(2):
                row=[x,z,B,c,D,a]
                row.insert(i,h)
                v=case(tuple(row),i)
                if v:tests.append(v)
    stats=[sum(p) for p in zip(*tests)]
    assert len(stats)==4 and all(stats)
    print('[PASS]',len(tests)-stats[0],'first and',stats[0],'second insertions,',stats[1],
          'outside prior slope test,',stats[2],'canonical,',stats[3],'with d > 2a')
if __name__=='__main__':
    try:run()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
