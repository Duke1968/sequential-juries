"""Exact rational spot checks against the independent two-state voting tree."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from random import Random
import sys
import proof

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts'))
from verify import exact


def live(u, b, d, t):
    """Direct Bayes updates, with a zero entry for a missing dissent."""
    def vote(v, ability):
        if v <= -ability:
            return F(0), F(0)
        D = 2 + t*v*(ability-v)
        return (ability+v)*D/(4*ability), (ability+v)/D

    res = []
    for j, e in ((1, -1), (-1, 1), (-1, -1)):
        p, v = vote(j*u/2, b)
        q, r = vote(e*v, d)
        res.append((p*q, r))
    return tuple(zip(*res))


def evaluate(poly, x, h, t):
    """Evaluate integer polynomials by homogeneous powers of rational coordinates."""
    powers, den = [], 1
    for q, d in zip((x, h, t), poly.degrees()):
        powers.append([q.numerator**i*q.denominator**(d-i) for i in range(d+1)])
        den *= q.denominator**d
    a, b, c = powers
    return F(sum(int(v)*a[i]*b[j]*c[k] for (i, j, k), v in poly.items()), den)


def rational(q, x, h, t):
    value = evaluate(q.P, x, h, t)/q.N
    for i, power in q.D.items():
        value /= evaluate(proof.FACTORS[i], x, h, t)**power
    return value


def bounds(x, h, t):
    b, s = live(x, F(1), h, t)
    a, r = live(min(x, h), max(x, h), F(1), t)
    B = (min(x, h)-x)/4 + sum(a[i]*r[i]-b[i]*s[i] for i in (0, 1))
    C, L = (8+t)/64, (1+t)/24
    g = r[2]-s[2]-2*(1-h)*(r[2]-r[0])
    B0 = B-b[1]*(1-h)/500
    mid = (r[0]+s[2])/2

    def pieces(u, v, clipped=False):
        uv, av = u*v, (u+v)/2
        def phi(k):
            return F(0) if clipped and u < k else (u-k)*(v-k)/4
        def lin(k):
            return F(0) if clipped and u < k else uv-av*k
        def extra(k):
            return C*lin(k) - phi(k)/4
        A = a[0]*phi(r[0])-b[0]*phi(s[0])+b[0]*L*(lin(r[0])-lin(s[0]))
        S = -b[2]*(phi(s[2])+extra(s[2]))
        K = -b[1]*(phi(s[1])+extra(s[1]))
        Q = B0*av+A
        AS = B*av+A+S+a[2]*phi(r[2])+b[2]*extra(r[2])
        AK = AS+K
        last = AK+a[1]*phi(r[1])-av*b[1]*t*(1-h)/100
        return Q, Q+S, AS, AK, tuple(last+m*extra(r[1]) for m in (a[1], b[1]))

    def lower(z):
        Q, QS, AS, AK, _ = pieces(z, z, True)
        if z <= r[2]:
            return QS
        if z <= r[1]:
            return AK
        return min(pieces(z, z)[4])

    def tests():
        yield B0
        yield pieces(r[0], r[0])[0]
        yield pieces(r[0], r[0])[0]-b[2]*g*(12*g+r[0]*(8+t))/64
        yield pieces(s[2], s[2])[0]
        for v in (r[0], s[2]):
            yield pieces(v, mid)[0]
            yield pieces(v, r[2])[1]
        yield pieces(r[2], r[2])[1]
        yield pieces(r[2], s[1])[2]
        yield pieces(s[1], s[1])[2]
        yield pieces(s[1], r[1])[3]
        yield pieces(r[2], r[1])[3]
        for i in range(1 if x <= h else 2):
            for u, v in ((r[1], r[1]), (r[1], F(1)), (F(1), F(1))):
                yield pieces(u, v)[4][i]
    return s, r, lower, tests


def small_bounds(x, h, t):
    b, s = live(x, F(1), h, t)
    a, r = live(h, x, F(1), t)
    B = (h-x)/4+a[0]*r[0]+a[1]*r[1]-b[1]*s[1]
    def lower(z):
        return B*z + a[0]*max(0, z-r[0])**2/4 - sum(
            b[i]*(3-s[i]/h)**2*z*max(0, z-s[i])/32 for i in (1, 2))
    def tests():
        yield r[0]-s[2]
        yield s[1]-r[0]
        yield B
        for u, v in ((r[0], s[1]), (s[1], h)):
            yield 32*h*h*lower(u)
            yield 32*h*h*(2*lower((u+v)/2)-(lower(u)+lower(v))/2)
        yield 32*h*h*lower(h)
    return s, r, lower, tests


def run():
    rng = Random(7807)
    examples = [(F(x, 1000), F(h, 1000), F(c, 1000)) for x, h, c in (
        (499, 500, 800), (501, 500, 800), (998, 999, 999), (999, 998, 999),
        (3, 800, 100), (999, 500, 2), (900, 430, 200), (700, 476, 500))]
    for _ in range(50):
        examples.append((F(rng.randrange(1, 1000), 1000), F(rng.randrange(500, 1000), 1000),
                         F(rng.randrange(1, 1000), 1000)))
    for x, c in product((F(5, 8), F(99, 100)), (F(1, 25), F(99, 100))):
        for j in (-1, 1):
            knot = (1+j*x/2)/(2+c*c*j*x/2*(1-j*x/2))
            examples.extend((x, knot+F(i, 10**9), c) for i in ((0, 1) if j < 0 else (-1, 0, 1)))
    exercised, symbolic, count = set(), 0, 0
    for x, h, c in examples:
        t = c*c
        small = h < F(1, 2)
        s, r, lower, tests = (small_bounds if small else bounds)(x, h, t)
        chart = ('small',) if small else (1 if x <= h else 2, s[0] == 0)
        if chart not in exercised:
            exercised.add(chart)
            expr = proof.small_rotation() if small else proof.spline(*chart)
            for value, (name, q) in zip(tests(), expr, strict=True):
                if value != rational(q, x, h, t):
                    raise ValueError((chart, name, x, h, t))
                symbolic += 1
        top = h if small else F(1)
        knots = {F(0), top} | {v for v in s+r if 0 < v < top}
        knots = sorted(knots)
        zs = knots[1:] + [(u+v)/2 for u, v in zip(knots, knots[1:])]
        for z in zs:
            for w in (z, z*F(7, 11), z/13):
                a = tuple(c*v for v in (x, F(1), h, z, w))
                gap = (exact(a, '02134' if x <= h else '20134')-exact(a, '01234'))/c
                if not z*gap >= lower(z) >= 0:
                    raise ValueError((x, h, c, z, w, gap, lower(z)))
                count += 1
    if len(exercised) != 5 or symbolic != 78:
        raise ValueError((exercised, symbolic))
    print(f"[PASS] {symbolic} rational polynomial comparisons and {count} exact voting-tree comparisons")


if __name__ == '__main__':
    try:
        run()
    except Exception as exc:
        sys.exit(f"[FAIL] {type(exc).__name__} {exc}")
