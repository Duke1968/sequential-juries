"""Symbolic small-ability proof. Only exact rational operations."""
from fractions import Fraction as Q
from itertools import combinations

# (low count, high count, low coefficient, high coefficient, one-based winner)
CASES = (
    (9, 2, 45, 73, (5, 8, 9, 10, 7, 11, 6, 4, 3, 2, 1)),
    (6, 3, 1, 7, (3, 6, 7, 8, 9, 4, 5, 2, 1)),
    (9, 2, 1, 3, (5, 7, 9, 10, 11, 6, 8, 4, 3, 2, 1)),
    (14, 1, 23, 47, (4, 10, 11, 12, 14, 13, 15, 2, 8, 9, 7, 6, 5, 3, 1)),
)


def coefficient(b, differentiate=False):
    """Return F and, if requested, its gradient by position at b."""
    quota = len(b)//2 + 1
    g = [Q(0)]*len(b)

    def visit(r, s, v, mass):
        if r == quota or s == quota:
            t = Q(1 if r == quota else -1, 2)
            return t*v, t
        i = r+s
        h = b[i]
        if abs(v) == h:
            raise ArithmeticError("threshold equality")
        if abs(v) > h:
            return visit(r+(v > 0), s+(v < 0), v, mass)
        p = (h+v)/(2*h)
        q = 1-p
        a, u = visit(r+1, s, (v+h)/2, mass*p if differentiate else 0)
        c, w = visit(r, s+1, (v-h)/2, mass*q if differentiate else 0)
        f = p*a+q*c
        if not differentiate:
            return f, 0
        d = (a-c)/(2*h)
        g[i] += mass*((p*u-q*w)/2 - v*d/h)
        return f, (p*u+q*w)/2 + d

    # Start at the root, including both possible first ballots.
    return visit(0, 0, Q(0), Q(1))[0], g


def check(m, t, low, high, expected):
    n = m+t
    if not (n % 2 and 0 < low < high and low % 2 and high % 2):
        raise ArithmeticError("coefficient hypotheses")
    slots = range(n)
    def pattern(H):
        return tuple(Q(high if i in H else low) for i in slots)

    scores = sorted((coefficient(pattern(H))[0], H) for H in combinations(slots, t))
    value, H = scores[-1]
    margin = value-scores[-2][0]
    score, g = coefficient(pattern(H), True)
    order = sorted(slots, key=lambda i: (i in H, g[i]))
    slope = min(g[j]-g[i] for i, j in zip(order, order[1:]) if (i in H) == (j in H))
    winner = tuple(1+order.index(i) for i in slots)
    if score != value or margin <= Q(1, 10000) or slope <= Q(1, 100000) or winner != expected:
        raise ArithmeticError(f"n={n}, gap={margin}, slope={slope}, winner={winner}")
    print(f"[PASS] n={n}  ratios={low}/{high}  patterns={len(scores)}  "
          f"gap={margin}  slope={slope}  winner={winner}", flush=True)


if __name__ == "__main__":
    try:
        for case in CASES:
            check(*case)
    except ArithmeticError as exc:
        raise SystemExit(f"[FAIL] {exc}")
