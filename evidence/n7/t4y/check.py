"""Rational diagnostic for the exceptional tie and direct prefix comparison."""
from fractions import Fraction as Q
from random import Random
from n7.five_last.witnesses import likelihood

def test():
    if not __debug__:raise RuntimeError("assertions required")
    rng=Random(712217)
    n=0
    for swapped in (0,1):
        done=0
        while done<180:
            M=Q(rng.randint(1,999),1000)
            x,z,a,b=[Q(rng.randint(1,500),1000),Q(rng.randint(251,500),1000),
                     Q(rng.randint(251,499),1000),Q(1,2)]
            if done%3:b=(a+b)/2
            y,w=sorted(Q(i,1000) for i in rng.sample(range(501,1000),2))
            if w<Q(8,13):continue
            if swapped:y,w=w,y
            K=lambda v,h:(v+h)/(2+M*M*v*(h-v))
            v,m=K(x/2,y),K(-x/2,y)
            if v>=z:continue
            r=K(-K(m,z),1)
            J=K(K(-v,z),1)
            if r>=a or J>=w:continue
            A=tuple(M*s for s in (x,y,z,1,a,w,b))
            if len(set(A))<7:continue
            rival=[0,*sorted((1,5),key=A.__getitem__),3,*sorted((2,6),key=A.__getitem__,reverse=True)]
            assert likelihood(rival,A)[0]>likelihood('0123456',A)[0]
            done+=1
            n+=1
    print('[PASS]',n,'direct six-vote prefix comparisons at live ++--')

if __name__=='__main__':test()
