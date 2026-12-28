from fractions import Fraction as Q
from random import Random
from itertools import product
from functools import lru_cache
rng=Random(8851)
def kids(v,h,t):
    if v>=h:
        yield Q(1),v,1
        return
    for i in [1,-1]:
        q=(h+i*v)/(2*h)
        r=(h*h-v*v)/(4*h)
        p=q+i*t*v*r
        yield p,(i*v*q+r)/p,i
@lru_cache(6000)
def score(v,hist,t,seq):
    if not seq or abs(hist)>len(seq):
        return v
    return sum(p*score(u,1+i*hist,t,seq[1:]) for p,u,i in kids(v,seq[0],t))
def delta(v,m,t,b,c,d):
    return score(v,m,t,(Q(1),*sorted([b,c,d],reverse=True)))-score(v,m,t,(b,Q(1),c,d))
def threshold(v,m,b):
    if v>=b: return (1-v)**2/2 if m==3 else Q(0)
    if b==Q(9,20):
        if m==3:return Q(7,64)
        if m==-1:return -Q(36,1000)
        return -Q([36,27,18,9][int(8*v)],1000)
    if m==3:return Q(11,100) if v>=Q(3,16) else Q(1,12)
    if m==-1:return -Q(35 if v>=Q(11,100) else 43,1000)
    return -Q([430,430,320,275,225,188,125,75][int(16*v)],10000)
def random_pair():
    return tuple(Q(rng.randint(1,120),120) for _ in range(2))
def conditional():
    k=0
    for b,m,t in product([Q(9,20),Q(1,2)],(-1,1,3),(Q(0),Q(1,2),Q(1))):
        for v in [Q(i,16) for i in range(15)]+[b,Q(11,100),b-Q(1,2**24),b+Q(1,2**24)]:
            for c,d in [random_pair(),random_pair(),(Q(1),Q(1)),(Q(0),Q(0)),(b,b)]:
                val=delta(v,m,t,b,c,d)
                bound=threshold(v,m,b)
                assert val>=bound and (v>=b or val>bound)
                k+=1
    print('[PASS]',k,'conditional rational comparisons on chart, clipping and zero-gain boundaries')
def joint():
    k=0
    for x,y,t in [(Q(2,5),Q(2,5),Q(0)),(Q(2,5),Q(1,2),Q(0)),(Q(1),Q(1,4),Q(1)),(Q(1),Q(1,2),Q(1))]+[(*random_pair(),Q(rng.randint(0,23),23)) for _ in range(50)]:
        P,u,_=next(kids(x/2,y,t))
        for z,b in product([u,Q(3,8),Q(3,4),Q(9,10),Q(1),Q(1,25)],[Q(9,20),Q(1,2)]):
            if b>Q(9,20) and z<Q(3,8) and u<min(z,Q(3,10)) and P<Q(7,10):continue
            c,d=random_pair()
            old=score(x/2,1,t,(y,z,b,Q(1),c,d))
            new=score(x/2,1,t,(y,z,Q(1),*sorted([b,c,d],reverse=True)))
            assert new>old
            k+=1
    print('[PASS]',k,'whole-order rational comparisons including u=z, u=.3, P=.7, z=.375')
if __name__=='__main__':
    conditional()
    joint()
