"""Rational replay of the exchange and the short-opening alternative."""
from fractions import Fraction as Q
from random import Random
from n7.five_last.witnesses import likelihood


def profiles():
    rng=Random(273562)
    for M in (Q(1,10000),Q(2,3),Q(9999,10000)):
        for i in range(160):
            H=Q(rng.randrange(6154,10000),10000)
            e,d,c=sorted(Q(j,10000) for j in rng.sample(range(50,5001),3))
            if i%4==0:c=Q(1,2)
            y=(c/2,c/2+Q(1,10**7),d/2,Q(rng.randrange(1,5000),10000))[i%4]
            x=min(d,y)*(Q(99999,100000) if i%3 else Q(1,7))
            row=x,y,H,Q(1),c,d,e
            if len(set(row))==7:yield tuple(M*v for v in row)


def check():
    if not __debug__:raise RuntimeError('enable assertions')
    counts=[0,0,0]
    for a in profiles():
        x,y,H,M,c,d,e=a
        old=likelihood('0123456',a)[0]
        if 32*c<5*M or 2*y>=c:
            assert likelihood('5123406',a)[0]>old
            counts[0 if 32*c<5*M else 1]+=1
        if 2*y<=c and 32*c>=5*M:
            alt='5423106' if d>y else '1423506'
            assert likelihood(alt,a)[0]>old
            counts[2]+=1
    assert min(counts)>0
    print('[PASS]',*counts,'exact comparisons for small c, exchange and small y')


if __name__=='__main__':
    check()
