"""Check the d<x<c comparisons using exact state likelihoods."""
from fractions import Fraction as Q
from itertools import permutations
from check import likelihood, require


def verify():
    count = 0
    for M in (Q(1, 1000), Q(1, 2), Q(999, 1000)):
        for ranks in ((1, 2, 3, 4, 5, 6), (1, 3, 6, 8, 11, 12), (1, 6, 7, 10, 11, 12),
                      (1, 9, 10, 11, 12, 13), (2, 9, 10, 11, 13, 16),
                      (6, 9, 10, 11, 23, 24), (995, 996, 997, 998, 999, 1000)):
            a = (0,)+tuple(M*Q(i, ranks[-1]) for i in ranks)
            score = lambda s: likelihood(s, a)[0]
            pool = max(map(score, ('345621', '346521', '235641', '245631', '356421', '456321')))
            for x, y, w, c, d in permutations('12345'):
                if not d<x<min(y, c) or 3*a[int(y)]<2*M or 2*a[int(w)]<M:
                    continue
                old = x+y+'6'+w+c+d
                require(max(pool, score(x+y+w+'6'+c+d))>score(old), (a, old))
                count += 1
    print('[PASS]', count, 'additional exact profiles with d<x<c')


if __name__ == '__main__':
    try:
        verify()
    except Exception as exc:
        print('[FAIL]', type(exc).__name__, exc)
        sys.exit(1)
