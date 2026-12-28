"""Exact enumeration of representative two-vote comparisons."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho,joint,winners

def value(v,a,b,t):
    def g(w,u):return max(0,w-u)**2/(4*w)
    if v>=a:return g(b,v)
    out=g(a,v)
    for s in (v,-v):
        D=2+t*s*(a-s)
        out+=(a+s)*D/(4*a)*g(b,(a+s)/D)
    return out

def check():
    if not __debug__:raise RuntimeError('enable assertions')
    count=0
    for t in (Q(0),Q(1,25),Q(1,10),Q(1,5),Q(1,4)):
        lo=Q(5,8)/(1-t)
        for i in range(20):
            r=lo+(1-lo)*i/20
            d=(1+r)/(2+t*r*(1-r))
            for x in (d,(r+d)/2,(d+1)/2,r+(1-r)/10**14,1-(1-r)/10**14):
                assert value(r,1,x,t)>value(r,x,1,t)
                count+=1
    # This point violates the input relation. Dropping that relation is unsafe.
    r,x,t=Q(5,8),Q(99,100),Q(1,4)
    assert value(r,1,x,t)<value(r,x,1,t)
    # An unconditional sorting of the initial triple fails even with C>2.
    a=(Q(1,10**20),)+tuple(Q(j,116119) for j in (1,13,14,750,3516,7036))
    x,y='1326540','1236540'
    f,g=rho(a,x),rho(a,y)
    assert f==joint(a,x) and g==joint(a,y)
    assert Q(685,10**12)<f-g<Q(686,10**12)
    win,best=winners(a)
    assert len(win)==6 and all(o.startswith('3456') for o in win) and best>f
    print('[PASS] adverse triple sort, joint likelihoods and full optimum')
    print('[PASS]',count,'exact two-vote comparisons, both copying branches and relaxed counterexample')
if __name__=='__main__':
    try:check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
