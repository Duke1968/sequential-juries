"""Threshold checks by state likelihoods and complete integer screens."""
from fractions import Fraction as Q
from itertools import combinations, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint, rho, winners
from select_order import SEEDS


def K(u,h):
    return (h+u)/(2+u*(h-u))


def score(a,seq):
    word=''.join(str(a.index(x)) for x in seq)
    v=joint(a,word)
    assert rho(a,word)==v
    return v


def check():
    if not __debug__:
        raise RuntimeError('enable assertions')
    count=full=0
    tails=set()
    triples=[tuple(Q(j,12) for j in row) for row in combinations((1,3,5,7,8,9,10,11),3)]
    triples.extend(tuple(Q(i,d) for i in nums)
                   for nums,d in [((106,118,125),2629),((59,64,81),2871)])
    for j,(x,y,z) in enumerate(triples):
        b=K(K(x/2,y),z)
        T=(x,y,z,b)
        if len(set(T))<4:continue
        tails.add(sorted(T).index(b))
        for small in ((1,4,7),(1,10**5,10**6),(999998,999999,1000000)):
            low=tuple(Q(i,small[-1]*10**9) for i in small)
            e=low[-1]
            a=low+tuple(sorted(T))
            def compare(w):
                return score(a,(w,)+T+tuple(q for q in low[::-1] if q!=w))
            best=compare(e)
            for w in low[:2]:
                assert (best-compare(w))*b*1024>e*(e-w)
                count+=1
            if j>=len(triples)-2 or (j%8==0 and small[0]==1 and small[1]==4):
                names,top=winners(a)
                assert set(names).intersection(SEEDS)
                assert max(rho(a,o) for o in SEEDS)==top
                full+=1
    assert len(tails)==3 and full>=6
    print('[PASS]',count,'strict threshold exchanges by joint likelihood and gains,',
          full,'full scans including exact copying boundaries')


if __name__=='__main__':
    check()
