"""Use the independent likelihood/derivative harness on all 60 rank orders."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random
from n7.q2open import check


def profiles():
    rng=Random(157193)
    for perm in permutations(range(5)):
        if perm[0]<perm[1]:
            continue
        a=sorted(rng.sample(range(129,256),5))
        for d in (1,128):
            yield rng.randrange(7), tuple(Q(a[i],256) for i in perm)+(Q(d,256),Q(rng.randrange(1,256),256))
    for k in range(1,9):
        x,y,c,m=Q(29,32),Q(21,32),Q(31,32),Q(k,9)
        def K(s,h):
            return (h+s)/(2+m*m*s*(h-s))
        w=K(K(x/2,y),1)
        yield 2,(x,y,w,c,Q(23,32),Q(1,4),m)


if __name__=='__main__':
    check.profiles=profiles
    check.main()
