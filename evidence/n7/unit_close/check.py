"""Exact endpoint checks and obstructions to the unrestricted fifth exchange."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho,joint

def remaining(v,tail,n,h):
    if n+h==8 or not tail:return Q(0)
    b=tail[0]
    if v>=b:return remaining(v,tail[1:],n+1,h+1)
    ans=(b-v)**2/(4*b)
    for s in (1,-1):
        D=2+s*v*(b-s*v)
        ans+=(b+s*v)*D/(4*b)*remaining((b+s*v)/D,tail[1:],n+1,1+s*h)
    return ans

def checks():
    if not __debug__:raise ArithmeticError
    rng=Random(162513)
    count=joint_checks=0
    for _ in range(650):
        i=rng.randrange(13,15)
        C=Q(i,8) if rng.randrange(2) else Q(rng.randrange(16250,17501),10000)
        p=rng.choice((Q(1,2000),Q(99,100)/C,Q(rng.randint(1,569),1000)))
        t=p*p
        K=lambda u,w:(w+u)/(2+t*u*(w-u))
        q=rng.choice((Q(5,16),Q(1,2),Q(99999,100000),Q(rng.randrange(320,1000),1000)))
        ag=rng.randrange(2)
        v=min(q,Q(2+ag,4))*rng.choice((Q(1),Q(0),Q(rng.randrange(1,1000),1000)))
        cut=K(-K(min(v,Q(1,2)),q),C)
        c=cut+(1-cut)*rng.choice((Q(1,10**9),Q(1,2),Q(99,100)))
        e=Q(rng.randrange(1,1000),1000)
        score=lambda seq:remaining(p*v,tuple(p*z for z in seq),2,2*ag)
        assert score((1,C,c,q,e))>score((q,C,c,1,e)),(p,v,q,C,c,e,ag)
        count+=1
        x,y,d,e=(Q(i,1000) for i in rng.sample(range(1,1000),4))
        d,e=max(d,e),min(d,e)
        if q in (x,y,d,e) or q<=max(x/2,K(x/2,y)):continue
        H=max(x,y)
        if max(x,y,q)<=Q(5,8) or H<=Q(15,32):continue
        if H<=Q(5,8) and (t>=Q(1,5) or (q>=Q(9,10) and d>=Q(7,10))):continue
        if H<=Q(3,4) and q>=Q(19,20) and d>=Q(4,5) and t>=Q(3,10):continue
        row=(x,y,q,C,1,d,e)
        sortedrow=sorted(row)
        ab=tuple(p*z for z in sortedrow)
        old=''.join(str(sortedrow.index(w)) for w in row)
        new=old[:2]+old[4]+old[3]+old[2]+old[5:]
        assert rho(ab,new)>rho(ab,old),(row,p)
        assert joint(ab,new)>joint(ab,old),(row,p)
        joint_checks+=1
    assert joint_checks>20
    witnesses=(
       tuple(Q(3,5)*u for u in (Q(1,50),Q(1,10),Q(9,10),Q(19,20),Q(99,100),1,Q(13,8))),
       tuple(Q(u,10**6) for u in (10,5200,7400,7470,9999,10000,16250)),
    )
    for a in witnesses:
        for f in (joint,rho):
            assert f(a,'0146532')>f(a,'0156432')
    print('[PASS]',count,'conditional sixth comparisons,',joint_checks,'joint fifth comparisons, two unrestricted counterexamples')
if __name__=='__main__':
    try:checks()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:500])
        sys.exit(1)
