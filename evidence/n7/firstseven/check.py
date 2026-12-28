"""Exact cutpoint and swap checks. No numerical approximation in pass/fail."""
from fractions import Fraction as Q
from random import Random
import sys

def score(row,t,v=Q(0),a=0):
    # Conditional normalized final half magnitude by the stopped voting tree.
    def rec(u,seq,n,m):
        if n==4 or m==4:return abs(u)/2
        c,*later=seq
        if abs(u)>=c:
            return rec(u,later,n+(u>0),m+(u<0))
        s=Q(0)
        for e in (1,-1):
            d=2+t*e*u*(c-e*u)
            s+=(c+e*u)*d/(4*c)*rec((u+e*c)/d,later,n+(e==1),m+(e==-1))
        return s
    return rec(v,row,a,2-a) if a else rec(row[0]/2,row[1:],1,0)

def run():
    r=Random(7744)
    samples=secants=thresholds=sorts=0
    for j in range(170):
        X=r.choice([Q(1,4),Q(1,2),Q(2,3),Q(4,5),Q(19,20),Q(1)-Q(1,10**10)])
        Y=r.choice([Q(1),Q(1,100),Q(r.randint(1,999),1000)])
        C=r.choice([Q(2),Q(11,5),Q(5,2)])
        p=r.choice([Q(1,10000),Q(1,4),(1-Q(1,100000))/C])
        t=p*p
        K=lambda v,w:max(v,(w+v)/(2+t*v*(w-v))) if v>=0 else (w+v)/(2+t*v*(w-v))
        f=K(-Y/2,X*Y) if X>Q(1,2) else Q(0)
        b=K(-X*Y/2,Y)
        a=2*Y*(X*X+X+1)/((1+X)*(8-t*Y*Y*(1+X*X))) if X>Q(1,2) else Q(0)
        z=r.choice([b,max(a,b),Q(1),Q(1,2),Q(r.randint(1,999),1000)])
        cut=K(-K(f,z),C)
        tiny=Q(1,10**8)
        for cc in (cut-tiny,cut,cut+tiny,Q(1),Q(1,2)):
            c=min(cc,Q(1))
            d=Q(1) if not j%2 else Q(7,8)
            e=d*r.choice([Q(1,2),Q(1)-tiny,Q(1,1000)])
            original=(Y,X*Y,z,C,c,d,e)
            suffix=(c,d,e)
            if d>c and (X<=Q(1,2) or c<=cut):
                suffix=tuple(sorted(suffix,reverse=True))
                sorts+=1
            if cut==c and X>Q(1,2):thresholds+=1
            alt=(X*Y,Y,z,C)+suffix
            assert score(alt,t)>score(original,t),(original,t,'pair')
            if a>b:
                A,E=(score(original[2:],t,u,h) for u,h in [(a,2),(b,1)])
                assert 4*C*(A-E)<=Q(85,64)*(a*a-b*b),(original,t,'secant')
                secants+=1
            samples+=1
    assert sorts and thresholds and secants
    print('[PASS]',samples,'exact stopped exchanges,',sorts,'suffix sorts,',thresholds,'copying equalities,',secants,'agreement secants')

if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
