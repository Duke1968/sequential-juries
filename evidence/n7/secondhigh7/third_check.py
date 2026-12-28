"""Independent likelihood checks and exact failures without w < d."""
from fractions import Fraction as Q
from random import Random
from subprocess import PIPE, run
import sys

from n7.q1open.check import D, score

OLD = (0, 1, 3, 2, 4, 5, 6)
NEW = (0, 1, 3, 2, 5, 4, 6)


def obstruction():
    # Values below are in ascending order. Each M=j/64.
    cases = (
        ((100, 101, 102, 105, 113, 123, 200), 4, '3465120', 597),
        ((102, 103, 105, 106, 112, 128, 200), 4, '3465120', 1051),
        ((245, 251, 253, 254, 266, 312, 500), 36, '1465230', 1788),
    )
    for a, j, order, units in cases:
        M = Q(j, 64)
        w = tuple(map(int, order))
        ranks = [w[i] for i in OLD]
        p = [j*j if k == 6 else Q(a[k]*D, a[-1]) for k in ranks]
        gap = (score(p, j, OLD)-score(p, j, NEW))*M/4
        if not gap > Q(units, 10**9):
            raise SystemExit(f'[FAIL] suffix obstruction {order}')
        if order == '1465230':
            rival = tuple(ranks.index(int(k)) for k in '3456210')
            if score(p, j, rival) <= score(p, j, OLD):
                raise SystemExit('[FAIL] outside obstruction rival')
    print('[PASS] three exact failures without w < d, outside example beaten by 3456210')


def audit(exe):
    rng = Random(651412)
    samples, values = [], []
    for i in range(240):
        x, y = sorted(rng.sample(range(D//2+1, D), 2))
        d = rng.randrange(D//2+2, D)
        w = rng.randrange(D//2+1, d)
        b = rng.randrange(D*D//(2*d)+1, D)
        j = rng.randrange(1, 64)
        if i < 40:
            # Approach a fourth-voter copying threshold from both sides.
            d, b, j = D-1, D-1, 63
            x, y = 3101, 3817
            t = Q(j*j, D)
            u = Q(x, 2*D)
            v = (Q(y, D)+u)/(2+t*u*(Q(y, D)-u))
            m = (Q(y, D)-u)/(2-t*u*(Q(y, D)+u))
            r = m if i % 2 else v
            w = int(D*(1+r)/(2+t*r*(1-r)))+i//2-10
        samples.append(' '.join(map(str, (x, y, w, b, d, j*j))))
        beta = Q(b, D)
        scores = []
        for e in (Q(1, D), beta/2, beta-Q(1, D)):
            p = [x, y, w, j*j, beta*d, d, e*d]
            gap = (score(p, j, NEW)-score(p, j, OLD))/(Q(d, D)*(1-beta))
            scores.append(gap)
        values.append(min(scores))
    rows = run([exe], input='\n'.join(samples)+'\n', text=True,
               stdout=PIPE, check=True).stdout.splitlines()
    if len(rows) != len(values):
        raise SystemExit('[FAIL] missing third-position diagnostic results')
    for n, row in enumerate(rows):
        S, lower = map(int, row.split())
        if lower > S*values[n]:
            raise SystemExit(f'[FAIL] third-position comparison {samples[n]}')
    print('[PASS] secondhigh7 third', len(rows)*3, 'exact seven-vote comparisons')


if __name__ == '__main__':
    obstruction()
    if len(sys.argv) > 1:
        audit(sys.argv[1])
