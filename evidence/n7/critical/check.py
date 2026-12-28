"""Exact diagnostics on each side of the algebraic critical ratio."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import permutations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import winners, rho, joint
from select_order import k, solve

def near(C):
    """Rational approximation from below to the limiting scale l=1."""
    n=10**24
    left,right=0,3*n//10
    while right-left>1:
        mid=(left+right)//2
        p=Q(mid,n)
        s=k(k(-p/2,p),p)
        if k(-s,C*p)<p:
            left=mid
        else:
            right=mid
    p=Q(left-1,n)
    u=k(k(p/2,p),p)
    z=k(k(k(-u,C*p),p),p)/p
    z=Q(z*n//1,n)
    gap=Q(1,10**29)
    return tuple(p*w for w in (z,1-4*gap,1-3*gap,1-2*gap,1-gap,1,C))

def check():
    if not __debug__: raise RuntimeError('enable assertions')
    cases=['2.46','2.462','2.465','2.465197359983933846',
           '2.465197359983933847','2.465198','2.47','2.49']
    for i,ratio in enumerate(cases):
        profile=near(Q(ratio))
        target='3456120' if i<4 else '3456210'
        opts,value,stats=solve(profile)
        assert opts==(target,) and stats['scored']==(2 if i<4 else 1),ratio
        assert solve(profile,all_ties=False)[:2]==(opts,value)
        assert rho(profile,target)==joint(profile,target)
        if i in (3,4):
            assert winners(profile,240)==(opts,value),ratio
    m=0
    for ratio in ('2.46','2.464','2.465198','2.47'):
        x,y,p=Q(98,1000),Q(99,1000),Q(1,10)
        C=Q(ratio)
        l=k(-k(k(-x/2,y),p),C*p)
        for c in [l,(x+l)/2]:
            v=k(-l,c)
            w=k(l,c)
            for a,b in [(c/6,c/3),(l/5,(c+l)/2),(l/3,w),(k(-v,w),w),(v/2,v),(l,(w+c)/2)]:
                if not 0<a<b<c:continue
                profile=(a,b,c,x,y,p,C*p)
                vals={'3456'+s:rho(profile,'3456'+s) for s in map(''.join,permutations('012'))}
                want=tuple(sorted(o for o in vals if vals[o]==max(vals.values())))
                assert solve(profile)[:2]==(want,max(vals.values())),(ratio,a,b)
                m+=1
    print('[PASS] both root endpoints against 5,040 permutations, eight near-limit profiles and',m,'tie tests')
if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
