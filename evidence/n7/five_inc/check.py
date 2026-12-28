"""Independent rational checks of the five-vote first-pair exchange."""
from fractions import Fraction as F
from random import Random
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "core"))
from exact import abilities, root, advance


def score(seq):
    sorted_seq=sorted(seq)
    a=abilities((sorted_seq[0]/3,sorted_seq[0]/2)+tuple(sorted_seq))[2:]
    digits=[a[sorted_seq.index(v)] for v in seq]
    st=root(digits[0])
    total=F(1,2)+seq[0]/4
    for i,v in enumerate(digits[1:],2):
        st,g=advance(st,v,i)
        total+=g
    return total


def direct(seq):
    def visit(i,n,p,q):
        if i==5 or max(n,i-n)==4:
            return max(p,q)
        b=seq[i]
        k=(q-p)/(p+q)/b
        if k>=1:
            return visit(i+1,n,p,q)
        if k<=-1:
            return visit(i+1,n+1,p,q)
        a=(1-k)/2
        delta=b*(1-k*k)/4
        left,right=p*(a+delta),q*(a-delta)
        return visit(i+1,n+1,left,right)+visit(i+1,n,p-left,q-right)
    return visit(0,0,F(1,2),F(1,2))


def audit():
    if not __debug__:
        raise RuntimeError('enable assertions')
    rng=Random(13611)
    count=threshold=0
    for i in range(600):
        p=(F(999,1000),F(1,100),F(4,5))[i%3]
        t=p*p
        x=F(rng.randint(1,9999),10000)
        y=x*(F(1,2) if i%7==0 else F(99999,100000) if i%5==0
             else F(rng.randint(1,999),1000))
        z,e=(F(k,1000) for k in rng.sample(range(1,1000),2))
        K=lambda v,b:(b+v)/(2+t*v*(b-v))
        u=x/2 if x/2>=y else K(x/2,y)
        m=K(-y/2,x)
        if i%6==0:z=u
        if i%6==1:z=m
        if i%6==2:e=K(-max(u,K(u,z)),1)
        if i%6==3:e=K(K(m,z) if z>m else m,1)
        if i%6==4:z=K(y/2,x)
        a=tuple(p*h for h in (x,y,z,1,e))
        if len(set(a))!=5:continue
        b=(a[1],a[0])+a[2:]
        assert score(a)==direct(a)<direct(b)==score(b),a
        count+=1
        threshold+=int(i%6!=5 or i%7==0)
    print(f"[PASS] {count} exact first-pair comparisons, {threshold} with a copying equality")


if __name__=='__main__':
    try:
        audit()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:300])
        raise SystemExit(1)
