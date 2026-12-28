"""Rational diagnostics for the six-tie threshold 8C >= 6+17q.

Only the exhaustive oracle is imported. It bounds every one of 5,040 orders
by directed integer arithmetic and resolves overlapping scores exactly.
State likelihoods independently verify the proposed ties and strict losses.
"""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint, rho, winners

SIX = tuple('3456'+''.join(s) for s in permutations('012'))
EPS = Q(1, 10**7)


def cases():
    # Keep q fixed when varying C. The extra ratio makes the case just
    # below the proposed line land exactly on C=2.
    for q in [Q(j,17) for j in range(10,17)] + [(10+8*EPS)/17, 1-EPS]:
        boundary = (6+17*q)/8
        # Small scale and tight clustering approximate the limiting
        # profile from the strict domain on both sides of the line.
        p, step = Q(1,10**6), EPS/100
        weak = (q-3*step, q-2*step, q-step, q, 1-step, Q(1))
        for shift in (-EPS, Q(0), EPS):
            C = boundary+shift
            if C >= 2:
                yield tuple(p*v for v in weak+(C,))
        # Exact equality with large scale, dispersed lower voters and
        # a fifth ability between the fourth and sixth.
        p = 1/(boundary+EPS)
        yield tuple(p*v for v in (q/1000, q/3, 9*q/10, q, (1+q)/2, Q(1), boundary))
    for q in (Q(1,20), Q(1,2), Q(10,17)-EPS):
        yield tuple(v/6 for v in (q/5, q/2, 4*q/5, q, 1-EPS, Q(1), Q(2)))


def unanimity(a):
    # Physical bias magnitude on the history +++-.
    x, y, p, c = a[3:]
    v = x/2
    for b in (y, p):
        v = (b+v)/(2+v*(b-v))
    return (c-v)/(2-v*(c+v))


def check():
    on = above = below = 0
    for row in cases():
        A, B, D, x, y, p, c = row
        assert 2*p <= c < 1 and 0 < A < B < D < x < y < p
        gap = 8*c-6*p-17*x
        names, value = winners(row)
        k = unanimity(row)
        if gap >= 0:
            assert k >= x, row
            assert names == SIX, (row, names)
            assert all(joint(row,order) == value for order in SIX), row
            on += gap == 0
            above += gap > 0
        else:
            assert gap == -8*p*EPS and k < A, row
            after = (A+k)/(2+k*(A-k))
            assert after < B, row
            good, bad = (joint(row, order) for order in ('3456021','3456012'))
            assert good == rho(row,'3456021') and bad == rho(row,'3456012')
            assert bad < good <= value and '3456012' not in names, row
            below += 1
    assert (on,above,below) == (18,12,8)
    print('[PASS]',on,'on 8C=6+17q,',above,'above,',below,
          'strict last-pair losses below, 5040 orders each')


if __name__ == '__main__':
    try:
        if not __debug__:
            raise RuntimeError('enable assertions')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
