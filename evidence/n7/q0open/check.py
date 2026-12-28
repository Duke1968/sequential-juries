"""Independent rational likelihoods for the two comparison kernels."""
from fractions import Fraction as Q
from random import Random
from subprocess import PIPE, run
import sys

from n7.q1open.check import D, score


def audit(exe):
    rng = Random(60675)
    inputs, checks = [], []
    original = (0, 1, 2, 3, 4, 5, 6)
    reversal = (1, 0, 2, 3, 4, 5, 6)
    for n in range(252):
        k, j = n % 7, rng.randrange(1, 64)
        x, y = sorted(rng.sample(range(D//2, D-1), 2), reverse=True)
        z = rng.randrange(D//2, D-1)
        e, d, c = sorted(rng.sample(range(D//2, D-1), 3))
        if n < 35:
            k, x, y = 2, 7*D//8, 13*D//16
            u = Q(x, 2*D)
            a = (Q(y, D)+u)/(2+Q(j*j, D)*u*(Q(y, D)-u))
            z = int(D*a)
        if 35 <= n < 63:
            x, y, z, c, d, e, j = D-2, D-3, D-4, D-1, D-2, D-3, 63
        if 63 <= n < 91:
            x, y, z = D//2+2, D//2+1, D//2
            c, d, e = D-1, D-2, D-3
        if n % 2:
            c, d = d, c
        p = [x, y, z, j*j, c, d, e]
        inc = 2*j+1 if k == 3 else 1
        a, b, f, g, h = sorted((0, 1, 2, 4, 5), key=p.__getitem__)
        order = ((f, g, h, 3, b, a, 6), (b, g, h, 3, f, a, 6),
                 (b, f, h, 3, g, a, 6), (f, g, h, 3, a, b, 6))[n % 4]
        inputs.append(' '.join(map(str, (k, inc, *p, *order[:6]))))
        old = score(p, j, original)
        delta = score(p, j, order) - old
        flip = (score(p, j, reversal)-old)*x/(2*(x-y))
        p[k] += inc
        jj = j + (k == 3)
        new_delta = score(p, jj, order)-score(p, jj, original)
        checks.append((delta, (new_delta-delta)*D/inc, flip))
    out = run([exe], input='\n'.join(inputs)+'\n', text=True, stdout=PIPE, check=True)
    lines = out.stdout.splitlines()
    assert len(lines) == len(checks)
    for i, row in enumerate(lines):
        S, u, v, r, s, T, low, ok = map(int, row.split())
        gap, slope, flip = checks[i]
        if not (u <= gap*S <= v and r <= slope*S <= s and low <= flip*T
                and bool(ok) == (low > 0)):
            raise SystemExit(f'[FAIL] q0open diagnostic {inputs[i]}')
    print('[PASS] q0open', len(lines), 'exact likelihood differences, gradient secants and opening lower bounds')


if __name__ == '__main__':
    audit(sys.argv[1])
