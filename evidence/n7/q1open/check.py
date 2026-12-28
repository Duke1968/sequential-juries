"""Independent rational likelihoods for the two comparison kernels."""
from fractions import Fraction as Q
from random import Random
from subprocess import PIPE, run
import sys

D = 4096


def score(p, j, order):
    M = Q(j, 64)
    assert M*M == Q(p[3], D)
    h = [M if i == 3 else M*Q(p[i], D) for i in order]

    def win(A, B, k, m):
        if A == B == 0:
            return 0
        if k+abs(m) >= 8:
            return A if m > 0 else B
        u = max(-1, min(1, (B-A)/(h[k]*(A+B))))
        l, r = Q(1-u)/2, h[k]*(1-u*u)/4
        C, E = A*(l+r), B*(l-r)
        return win(C, E, k+1, m+1) + win(A-C, B-E, k+1, m-1)

    return (win(Q(1, 2), Q(1, 2), 0, 0)-Q(1, 2))*4/M


def audit(exe):
    rng = Random(751121)
    inputs, checks = [], []
    original = (0, 1, 2, 3, 4, 5, 6)
    reversal = (1, 0, 2, 3, 4, 5, 6)
    for n in range(280):
        k, j = n % 7, rng.randrange(1, 63)
        x, y = sorted(rng.sample(range(D//2, D-1), 2), reverse=True)
        z, c, d = (rng.randrange(D//2, D-1) for _ in range(3))
        e = rng.randrange(1, D//2)
        if n < 35:
            k, x, y = 2, 7*D//8, 13*D//16
            u = Q(x, 2*D)
            a = (Q(y, D)+u)/(2+Q(j*j, D)*u*(Q(y, D)-u))
            z = int(D*a)
        if 35 <= n < 42:
            x, y, c, d, e = D-2, D//2, D//2, D//2, D//2-1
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
            raise SystemExit(f'[FAIL] q1open diagnostic {inputs[i]}')
    print('[PASS] q1open', len(lines), 'exact likelihood differences, gradient secants and opening lower bounds')


if __name__ == '__main__':
    audit(sys.argv[1])
