"""Independent exact all-order tests for 8a7 >= 4a6+17a5 and a7 >= 2a6.

Only the exhaustive oracle is imported. Its 5,040 integer enclosures exclude
strict losers, then exact rational scores settle every overlapping interval.
The predicted tie classes and split thresholds below use physical abilities.
"""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint, winners

ALL = tuple(''.join(s) for s in permutations('012'))


def K(v, a):
    # Positive bias toward this vote, conditional on its being cast.
    assert v > -a
    return v if v >= a else (v+a)/(2+v*(a-v))


def thresholds(row):
    A,B,D,x,y,p,C = row
    # Signs +++- and +--+ (each has strictly positive probability).
    k = K(-K(K(x/2,y),p),C)
    split = K(-K(K(-x/2,y),p),C)
    suffix = (ALL if k >= B else ('021','201','210') if k >= A
              else ('201','210') if K(k,D) >= A else ('210',))
    return tuple('3456'+s for s in suffix), split


def herd_cases():
    # Both inequalities are equalities. Straddle each of the three
    # posterior switches and include exact equality at every switch.
    p = Q(1,10)
    x,y,D = Q(7,100),12*p/17,Q(69,1000)
    k = K(-K(K(x/2,y),p),2*p)
    for sign in (-1,0,1):
        shift = Q(sign,10**10)
        for A,B,n in [(Q(3,50),k+shift,6 if sign <= 0 else 3),
                      (k+shift,Q(67,1000),3 if sign <= 0 else 2),
                      (K(k,D)+shift,Q(67,1000),2 if sign <= 0 else 1)]:
            yield (A,B,D,x,y,p,2*p),n


def profiles():
    yield from herd_cases()
    for h in (Q(12,17),Q(13,17),Q(16,17),1-Q(1,10**6)):
        boundary = (4+17*h)/8
        for gap in (0,Q(1,10**7)):
            p = Q(1,10**5)
            yield tuple(p*(h-Q(j,10**9)) for j in range(4,-1,-1))+(p,p*(boundary+gap)),1
        p = 1/(boundary+Q(1,10**6))
        yield tuple(p*h*q for q in (Q(1,10000),Q(1,3),Q(1,2),Q(2,3),1))+(p,p*boundary),6
    # Strictly interior examples at C=2 and very close to the boundary.
    for h in (Q(1,4),Q(2,3),Q(12,17)-Q(1,10**9)):
        p = Q(1,6)
        yield tuple(p*h*q for q in (Q(1,7),Q(2,7),Q(4,7),Q(6,7),1))+(p,2*p),None


def split_live():
    # Below the line by 10^-7 in C. The first example has C exactly 2.
    eps = Q(1,10**7)
    p = Q(1,10**5)
    for h in ((12+8*eps)/17,Q(13,17),Q(16,17),1-Q(1,10**6)):
        C = (4+17*h)/8-eps
        yield tuple(p*(h-Q(j,10**9)) for j in range(4,-1,-1))+(p,p*C)


def check():
    counts = {n:0 for n in (1,2,3,6)}
    eq = below = 0
    for a,n in profiles():
        A,B,D,x,y,p,C = a
        assert C >= 2*p and 8*C >= 4*p+17*y, a
        eq += 8*C == 4*p+17*y
        expected,split = thresholds(a)
        assert split >= D and (n is None or len(expected)==n), (a,split,expected,n)
        names,value = winners(a)
        assert names == expected and value == joint(a,'3456210'), (a,names,expected)
        counts[len(names)] += 1
    for a in split_live():
        A,B,D,x,y,p,C = a
        assert C >= 2*p and 8*C < 4*p+17*y, a
        _,split = thresholds(a)
        # All three suffix choices can add information after +--+.
        # This tests the split condition, without claiming a failure of ADO.
        assert split < A, (a,split)
        names,value = winners(a)
        assert names == ('3456210',) and value == joint(a,'3456210'), (a,names)
        below += 1
    assert min(counts.values()) > 0
    print('[PASS]',sum(counts.values()),'wedge scans,',eq,'on the line, all four tie classes,',
          below,'split-live profiles below, 5040 orders each')


if __name__=='__main__':
    try:
        if not __debug__: raise RuntimeError('enable assertions')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
