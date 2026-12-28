"""An independent exact last-vote construction and all-rival isolation."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import sys
from state_enclosure import bounds,S
from likelihood import check

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'n7/core'))
from select_order import solve

DATA=[
    (1,(408881,417452,437863,438177,458592,745212),1000000,1316496,'2456310','3456210'),
    (3,(461,491,607,635,658,1000),4500,2120500,'2356410','2456310'),
    (4,(439,440,498,608,623,1000),1800,750789,'2456310','3456210')]

def final_law(a,word):
    # Physical posterior, no reflection. Each row is (plus-vote count, signed bias, mass).
    live=[(0,Q(0),Q(1))]
    total=Q(1,2)
    for k,c in enumerate(word[:6],1):
        h=a[int(c)-1]
        added=0
        new=[]
        for i,v,m in live:
            if abs(v)>=h:
                branch=[(v,Q(1))]
            else:
                added+=m*(h-abs(v))**2/(4*h)
                branch=[]
                for sign in (-1,1):
                    u=sign*v
                    d=2+u*(h-u)
                    branch.append((sign*(h+u)/d,(h+u)*d/(4*h)))
            check(sum(p for u,p in branch)==1 and sum(u*p for u,p in branch)==v,'Bayes step')
            for u,p in branch:
                j=i+(u>0)
                if max(j,k-j)<4:new.append((j,u,m*p))
        check(added>0,'prefix activity '+word)
        total+=added
        live=new
    check(word[-1]=='0' and live and all(k==3 for k,_,_ in live),'terminal tally')
    return total,[(abs(v),p) for _,v,p in live]

def example(q,nums,d,tick,c,f):
    a=tuple(Q(n,d) for n in nums)
    lo,hi=Q(tick,10**8),Q(tick+1,10**8)
    check(0<lo<hi<a[0] and sum(2*x<=a[-1] for x in (hi,)+a)==q,'profile')
    B,flat=final_law(a,c)
    H,live=final_law(a,f)
    check(min(u for u,p in flat)>=hi,'rank zero copies')
    check(all(u<=lo or u>=hi for u,p in live),'constant activity')
    active=[(u,p) for u,p in live if u<=lo]
    A=sum(p for u,p in active)
    L=4*(H-B)-2*sum(u*p for u,p in active)
    C=sum(p*u*u for u,p in active)
    F=lambda w:(A*w+L)*w+C
    check(A>0 and F(lo)<0<F(hi),'unique crossing')
    discriminant=L*L-4*A*C
    rational=all(isqrt(k)**2==k for k in (discriminant.numerator,discriminant.denominator))
    for w,expected in [(lo,c),(hi,f)]:
        names,score,_=solve((w,)+a)
        check(names==(expected,) and score==B+max(0,F(w))/(4*w),'endpoint '+expected)
    # Independent exclusion via the analytic Lipschitz bound at a single rational midpoint.
    for _ in range(55):
        mid=(lo+hi)/2
        if F(mid)<0:lo=mid
        else:hi=mid
    x=((lo+hi)/2,)+a
    slopes=Q(7,4)+sum(Q(4+3*j,8)/h for j,h in enumerate(reversed(x)))
    check(hi-lo<x[0],'admissible segment')
    T=bounds(x)
    check(T[c][0]<=B*S<=T[c][1],'reference normalization')
    outside=max(b for w,(a,b) in T.items() if w not in (c,f))
    check(Q(outside,S)+(hi-lo)*slopes/2<B,'outsider '+str(q))
    print('[PASS] q',q,c,f,'rational' if rational else 'irrational',
          'isolated root, outsider margin exceeds 1/2^',next(k for k in range(512)
          if Q(outside,S)+(hi-lo)*slopes/2+Q(1,1<<k)<B),flush=True)

if __name__=='__main__':
    try:
        for args in DATA:example(*args)
    except Exception as err:
        print('[FAIL]',type(err).__name__,str(err)[:122])
        raise SystemExit(1)
