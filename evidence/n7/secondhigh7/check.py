"""Compare the interval lower bounds with exact state likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import PIPE, run
import sys

from n7.q1open.check import D, score


def suffix(mass, prior, b, e, m, sort):
    h = (mass, mass*b, mass*e) if sort else (mass*b, mass, mass*e)

    def win(A, B, k, lead):
        if A == B == 0:
            return 0
        if k+abs(lead) >= 4:
            return A if lead > 0 else B
        s = max(-1, min(1, (B-A)/(h[k]*(A+B))))
        L, R = Q(1-s)/2, h[k]*(1-s*s)/4
        C, F = A*(L+R), B*(L-R)
        return win(C, F, k+1, lead+1) + win(A-C, B-F, k+1, lead-1)

    return win((1+prior)/2, (1-prior)/2, 0, m)


def audit(exe):
    rng = Random(658514)
    lines, exact = [], []
    old = (0, 1, 2, 3, 4, 5, 6)
    new = (0, 1, 2, 3, 5, 4, 6)
    for i in range(280):
        j = rng.randrange(1, 64)
        x, y, z = sorted(rng.sample(range(D//2+1, D), 3))
        d = rng.randrange(D//2+2, D)
        b = rng.randrange(D*D//(2*d)+1, D)
        if i < 35:
            b, d, j = D-1, D-1, 63
            x, y, z = D-5, D-4, D-3
        if 35 <= i < 70:
            b, d, j = D-1, D//2+2, 63
        if 70 <= i < 105:
            b, d, j = D-1, 2500, 63
            x, y, z = 2150, 3900, 4020
        w = rng.randrange(0, 4*D//5)
        if i % 4 == 1 and b <= 4*D//5:
            w = b
        lines.append(' '.join(map(str, (w, x, y, z, b, d, j*j))))
        M = Q(j, 64)
        h, beta = M*d/D, Q(b, D)
        prior = h*w/D
        tails = (Q(1, D), beta/2, beta-Q(1, D))
        bound = []
        for last in tails:
            p = [x, y, z, j*j, beta*d, d, last*d]
            gap = (score(p, j, new) - score(p, j, old))/(Q(d, D)*(1-beta))
            cases = [gap]
            for lead in (2, -2, 0):
                args = h, prior, beta, last, lead
                v = suffix(*args, True)-suffix(*args, False)
                cases.append(4*v/(h*(1-beta)))
            bound = list(map(min, bound, cases)) if bound else cases
        exact.append(bound)
    proc = run([exe], input='\n'.join(lines)+'\n', text=True, stdout=PIPE, check=True)
    rows = proc.stdout.splitlines()
    if len(rows) != len(lines):
        raise SystemExit('[FAIL] secondhigh7 missing output')
    for n, row in enumerate(rows):
        S, *bounds = map(int, row.split())
        for i, (L, value) in enumerate(zip(bounds, exact[n])):
            if L > S*value:
                raise SystemExit(f'[FAIL] secondhigh7 {lines[n]} {i=} {L=} {float(value)=}')
    print('[PASS] secondhigh7', 3*len(lines), 'exact seven-vote and',
          9*len(lines), 'conditional comparisons')


if __name__ == '__main__':
    audit(sys.argv[1])
