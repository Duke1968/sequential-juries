"""Exact two-history check for the analytical 3456 comparison."""
from fractions import Fraction as Q
from itertools import combinations
from rule import _value

def vote(r,d):
    # Probability and resulting signed posterior for each positive-mass ballot.
    if abs(r)>=d:
        yield (1 if r>0 else -1),Q(1),r
        return
    for j in (1,-1):
        u=j*r
        D=2+u*(d-u)
        yield j,(d+u)*D/(4*d),j*(d+u)/D

def conditional(r,u,v):
    return sum(w*z*(1+abs(t))/2 for _,w,s in vote(r,u) for _,z,t in vote(s,v))

def check():
    if not __debug__: raise RuntimeError("enable assertions")
    n=losses=ties=0
    for C in (17500,17800,19000,20000):
        for den in (C+1,25000,10**7):
            for row in combinations((2900,5200,7200,9390,9850,9996,9997,9998,9999),4):
                u,v,X,Y,p,c=map(lambda a: Q(a,den),row+(10000,C))
                def score(tail):
                    return _value(tuple(a.as_integer_ratio() for a in (X,Y,p,c)+tail),4)[0]
                diff=score((v,u))-score((u,v))
                assert diff>=0,(C,den,row)
                ties+=int(diff==0)
                def hist(signs):
                    w,r=Q(1),X/2
                    for a,j in zip((Y,p,c),signs):
                        (z,r),=((z,t) for k,z,t in vote(r,a) if k==j)
                        w*=z
                    return w*(conditional(r,v,u)-conditional(r,u,v))
                B,E=hist((-1,-1,1)),hist((-1,1,-1))
                if B<0:
                    assert E>-B and diff>0,(C,den,row)
                    losses+=1
                n+=1
    assert losses and ties,(losses,ties)
    print('[PASS]',n,'exact stopped comparisons,',losses,'split losses compensated,',ties,'ties')
if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)
