"""Rational diagnostics for partial copying and all six completions."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random
from n7.five_last.witnesses import likelihood


def path(prefix,signs):
    p=q=Q(1,2)
    for b,s in zip(prefix,signs):
        v=s*(p-q)/(p+q)
        u=min(Q(1),max(Q(-1),v/b))
        d=b*(1-u*u)/4
        p*=(1+u)/2+s*d
        q*=(1+u)/2-s*d
        if not p+q:return 0,0
    return abs(p-q)/(p+q),p+q


def profiles():
    rng=Random(8107302)
    for M in (Q(1,100),Q(7,10),Q(9999,10000)):
        for i in range(96):
            X,Y,Z=rng.sample(range(5,100),3)
            if i%3==1:X,Y,Z=rng.randrange(2,20),rng.randrange(75,98),99
            if i%3==2:X,Y,Z=95,49,13
            pref=tuple(M*x/100 for x in (X,Y,Z,100))
            c=M/2
            r,p=path(pref,(1,-1,-1,1))
            a,b=sorted(c*n/1000 for n in rng.sample(range(2,1000),2))
            if len(set(pref+(a,b,c)))==7:yield pref+(a,b,c)
            if p and 0<r<c:
                for d in (0,Q(1,10**6),Q(1,12)):
                    a=r+d*(c-r)
                    b=(3*a+c)/4
                    if len(set(pref+(a,b,c)))==7:yield pref+(a,b,c)


def check():
    if not __debug__:raise ValueError('enable assertions')
    scans=strict=threshold=chains=small=0
    for row in profiles():
        scans+=1
        a,b,c=row[-3:]
        vals={''.join(w):likelihood('0123'+''.join(w),row) for w in permutations('456')}
        A=vals['465'][0]
        B=vals['564'][0]
        E=vals['654'][0]
        assert max(B,E)==max(t[0] for t in vals.values())
        if '4' in vals['465'][1]:
            strict+=1
            assert max(B,E)>A
        (h,ph),(r,pr),(R,pR)=(path(row,v) for v in ((1,1,1,-1),(1,-1,-1,1),(1,-1,1,-1)))
        assert ph>=pr>=pR
        if pR:
            assert R+r>=c and R>=c/2
            chains+=1
        if pr:
            assert h<=r and r>=c/4
            threshold+=r==a
            if r<a and 15*b<7*a+8*c:
                lam=max(0,6*(c-a)/(5*(a-r))-1)
                assert (B-A)/(b-a)+lam*(E-A)/(c-a)>0
                small+=r<=3*c/8
    assert threshold and chains and strict and small
    print('[PASS]',scans,'complete suffix scans,',strict,'strict,',threshold,
          'threshold equalities,',chains,'two live splits,',small,'low tied inputs')


if __name__=='__main__':
    check()
