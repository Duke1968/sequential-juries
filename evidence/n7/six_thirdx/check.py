"""Independent rational diagnostics for the opening exchange and chart edges."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood


def require(test, witness):
    if not test:
        raise ValueError(witness)


def check():
    grid = [Q(i, 12) for i in range(13)]
    gain = lambda h, b: (h-b)**2/(2*h) if h>b else 0
    for j, d in enumerate(grid[1:], 1):
        for x in grid[:j]:
            for b in grid:
                debt = (0 if b>=d else (d-b)**2/(2*d*(d-x))
                        if b>=x else (1-b*b/(d*x))/2)
                require((gain(d, b)-gain(x, b))/(d-x)==debt, (x, d, b))
    M = Q(469, 500)
    a = (0,)+tuple(M*Q(n, 1000) for n in (3, 125, 692, 893, 998, 1000))
    score = lambda s: likelihood(s, a)[0]
    s = score('136452')
    for rival in ('536412', '236451', '536421', '236415'):
        require(s-score(rival)>Q(36, 100000), rival)
    require(score('345621')-s>Q(9, 1000), '345621')
    n = 0
    for M in (Q(1, 1000), Q(1, 2), Q(999, 1000)):
        for ranks in ((1, 2, 3, 4, 5, 6), (4, 6, 8, 9, 11, 12), (3, 6, 9, 10, 11, 12),
                      (995, 996, 997, 998, 999, 1000)):
            a = (0,)+tuple(M*Q(i, ranks[-1]) for i in ranks)
            pool = tuple(map(score, ('345621', '346521', '235641', '245631', '356421', '456321')))
            for x, y, w, c, d in permutations('12345'):
                if x>=y or x>=d or 3*a[int(y)]<2*M or 2*a[int(w)]<M:
                    continue
                old = x+y+'6'+w+c+d
                swap = d+y+'6'+w+c+x
                middle = x+y+w+'6'+c+d
                require(max(*pool, score(swap), score(middle)) > score(old), (a, old))
                n += 1
    print('[PASS]', n, 'rational profiles, 1014 terminal secants and four local obstructions')


if __name__ == '__main__':
    try:
        check()
    except Exception as exc:
        print('[FAIL]', type(exc).__name__, exc)
        sys.exit(1)
