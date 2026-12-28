"""Exact likelihood differences, exchange rates and derivative secants."""
from random import Random
from subprocess import PIPE, run
import sys

from n7.q1open.check import D, score
from n7.secondhigh7.third_check import OLD, NEW

PROMOTE = (5, 1, 3, 2, 4, 0, 6)


def profile(b):
    x, y, w, c, d, e, t = b
    return [x, y, w, t, c, d, e]


def audit(exe):
    rng = Random(632150)
    inputs, expected = [], []
    for n in range(252):
        k, j = n % 7, rng.randrange(1, 64)
        c, x, low, mid, high = sorted(rng.sample(range(D//2+1, D-1), 5))
        e = rng.randrange(1, c)
        if n < 42:
            c, x, low, mid, high = 2070, 2100, 2101, 2102, 2103
        elif n < 84:
            c, x, low, mid, high = D-10, D-8, D-6, D-4, D-2
            e, j = c-1, 63
        y, d, w = [(low, mid, high), (mid, low, high), (high, low, mid)][n % 3]
        b = [x, y, w, c, d, e, j*j]
        inc = 2*j+1 if k == 6 else 1
        a, u, v = sorted((1, 2, 4), key=b.__getitem__)
        seq = [(a, u, v, 0, 3), (0, u, v, a, 3), (0, a, v, u, 3),
               (a, u, v, 3, 0)][n % 4]
        h, i, l, r, s = [q+(q >= 3) for q in seq]
        fresh = (h, i, l, 3, r, s, 6)
        inputs.append(' '.join(map(str, (k, inc, *b, *seq))))
        p = profile(b)
        old = score(p, j, OLD)
        gap = score(p, j, fresh)-old
        promoted = (score(p, j, PROMOTE)-old)*D/(d-x)
        sorted_gap = score(p, j, NEW)-old
        b[k] += inc
        p = profile(b)
        jj = j+(k == 6)
        der = (score(p, jj, fresh)-score(p, jj, OLD)-gap)*D/inc
        expected.append((gap, promoted, sorted_gap, der))
    result = run([exe], input='\n'.join(inputs)+'\n', text=True, stdout=PIPE, check=True)
    rows = result.stdout.splitlines()
    if len(rows) != len(inputs):
        raise SystemExit('[FAIL] first6 incomplete probe')
    for n, row in enumerate(rows):
        S, lower, sorts, a, b, c, d = map(int, row.split())
        gap, rate, sorting, der = expected[n]
        if not (lower <= S*rate and (not sorts or sorting > 0)
                and a <= S*gap <= b and c <= S*der <= d):
            raise SystemExit(f'[FAIL] first6 {inputs[n]}')
    print('[PASS] first6', len(rows), 'exact midpoint, derivative, sorting and exchange checks')


if __name__ == '__main__':
    audit(sys.argv[1])
