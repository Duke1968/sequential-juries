"""Rigorous product-box certificates. Python 3 standard library only."""
from itertools import combinations
from math import comb, factorial

# Each center is in thousandths. Ranks and positions in the output start at 1.
# (number of low ranks, low center, high center, predicted winner, failed properties)
CASES = (
    (9, 40, 65, (5, 8, 9, 10, 7, 11, 6, 4, 3, 2, 1), (2,)),
    (6, 40, 250, (4, 6, 7, 8, 9, 3, 5, 2, 1), (3,)),
    (9, 33, 100, (5, 7, 9, 10, 11, 6, 8, 4, 3, 2, 1), (4,)),
    (14, 49, 100, (4, 10, 11, 12, 14, 13, 15, 2, 8, 9, 7, 6, 5, 3, 1), (2, 3, 4)),
)
S = 10**30
R = S // 10**10


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


class I:
    """Closed intervals with endpoints in units 1/S. No binary floats."""
    __slots__ = ("l", "u")

    def __init__(self, l, u):
        require(l <= u, "inverted interval")
        self.l, self.u = l, u

    def __neg__(x):
        return I(-x.u, -x.l)

    def __add__(x, y):
        return I(x.l + y.l, x.u + y.u)

    def __sub__(x, y):
        return I(x.l - y.u, x.u - y.l)

    def __mul__(x, y):
        p = x.l*y.l, x.l*y.u, x.u*y.l, x.u*y.u
        return I(min(p)//S, -(-max(p)//S))

    def __truediv__(x, y):
        require(y.l > 0, "division without positive denominator")
        lo = y.u if x.l >= 0 else y.l
        hi = y.l if x.u >= 0 else y.u
        return I((S*x.l)//lo, -((-S*x.u)//hi))


ZERO, HALF, ONE, TWO, THREE, FOUR = (I(i, i) for i in (0, S//2, S, 2*S, 3*S, 4*S))


def box(c):
    z = c*(S//1000)
    return I(z-R, z+R)


def evaluate(order, derivatives=False):
    """Return reliability and optionally its partial derivatives by position."""
    n = len(order)
    quota = n//2 + 1
    g = [ZERO]*n

    def node(yes, no, x, mass):
        # x is public Pr(+) minus Pr(-). Center accuracy at 1/2 before recursion.
        if yes == quota:
            return x*HALF, HALF
        if no == quota:
            return -x*HALF, -HALF
        i = yes+no
        h = order[i]
        if x.l > h.u:
            return node(yes+1, no, x, mass)
        if -x.u > h.u:
            return node(yes, no+1, x, mass)
        require(max(x.u, -x.l) < h.l, f"undecided threshold at ballot {i+1}")
        dp, dm = TWO+x*(h-x), TWO-x*(h+x)
        xp, xm = (x+h)/dp, (x-h)/dm
        p = (x+h)*dp/(FOUR*h)
        q = ONE-p
        vp, ap = node(yes+1, no, xp, mass*p if derivatives else ZERO)
        vm, am = node(yes, no+1, xm, mass*q if derivatives else ZERO)
        v = p*vp+q*vm
        if not derivatives:
            return v, ZERO
        px = (TWO+h*h-THREE*x*x)/(FOUR*h)
        ph = x*(h*h+x*x-TWO)/(FOUR*h*h)
        j, k = p*ap/dp, q*am/dm
        vh = ph*(vp-vm) + j*(ONE-x*xp) - k*(ONE-x*xm)
        g[i] = g[i]+mass*vh
        vx = px*(vp-vm) + j*(ONE-(h-TWO*x)*xp) + k*(ONE+(h+TWO*x)*xm)
        return v, vx

    # Reflection exchanges first votes and leaves the conditional accuracy equal.
    v, a = node(1, 0, order[0]*HALF, ONE)
    g[0] = a*HALF
    return HALF+v, g if derivatives else None


def failures(w):
    n = len(w)
    k, j = n//2, w.index(n)
    upper = [i for i, rank in enumerate(w) if rank > k]
    tail = [w[i] for i in upper if i > j]
    holds = (1 <= j <= k and sorted(w[:j]) == list(w[:j]),
             upper[-1]-upper[0] == k,
             sorted(tail, reverse=True) == tail)
    return tuple(i for i, ok in enumerate(holds, 2) if not ok)


def certify(m, a, b, expected, bad):
    n = len(expected)
    low, high = box(a), box(b)
    require(0 < low.l < low.u < high.l < high.u < S, "invalid profile box")
    require(n % 2 == 1 and 0 < m < n, "invalid counts")
    slots = range(n)

    def pattern(t):
        return [high if i in t else low for i in slots]

    values = {t: evaluate(pattern(t))[0] for t in combinations(slots, n-m)}
    require(len(values) == comb(n, m), "missing pattern")
    best = max(values, key=lambda t: values[t].l)
    gap = values[best].l - max(v.u for t, v in values.items() if t != best)
    require(gap > 0, f"pattern overlap {n},{m},{a},{b}")
    score, g = evaluate(pattern(best), True)
    require((score.l, score.u) == (values[best].l, values[best].u), "inconsistent score")
    word = [0]*n
    slope = S
    for group, offset in ((False, 1), (True, m+1)):
        positions = sorted((i for i in slots if (i in best) == group), key=lambda i: g[i].l)
        for i, j in zip(positions, positions[1:]):
            slope = min(slope, g[j].l-g[i].u)
        for rank, i in enumerate(positions, offset):
            word[i] = rank
    require(slope > 0, "derivative overlap")
    require(tuple(word) == expected and failures(word) == bad, f"unexpected winner {word}")
    require(len(values)*factorial(m)*factorial(n-m) == factorial(n), "coverage error")
    # The explicit profile adds (i-8)*10^-11 to each rank i's center.
    step = S//10**11
    require(max(7, abs(n-8))*step <= R, "explicit profile outside box")
    bound = min(gap, slope*step//S)
    require(bound > 0, "insufficient margin")
    print(f"[PASS] P{bad}  n={n}  centers={a},{b}  patterns={len(values)}  "
          f"pattern_gap>={gap}  slope_gap>={slope}  explicit_gap>={bound}  winner={tuple(word)}",
          flush=True)


if __name__ == "__main__":
    try:
        for case in CASES:
            certify(*case)
        print(f"[PASS] all bounds in units 1/{S}, centers in 1/1000, radius {R}/{S}")
    except ArithmeticError as exc:
        raise SystemExit(f"[FAIL] {exc}")
