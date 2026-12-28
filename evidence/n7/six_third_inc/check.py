"""Independent likelihood checks of the third-position comparisons."""
from fractions import Fraction as F
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.six_front.check import reliability


def moment(seq, M, k):
    def visit(rest, a, b):
        u = (a-b)/(a+b)
        if not rest:
            return (a+b)*abs(u/M)**k
        h = rest[0]
        cut = -u/h
        if abs(cut) >= 1:
            return visit(rest[1:], a, b)
        m, v = (1-cut)/2, h*(1-cut*cut)/4
        p, q = a*(m+v), b*(m-v)
        return visit(rest[1:], p, q)+visit(rest[1:], a-p, b-q)
    return visit(seq, F(1, 2), F(1, 2))


def check(M, x, r, w, c, d):
    old = (M*x, M*x*r, M, M*w, M*c, M*d)
    new = (old[1], old[0], *old[2:])
    delta = 1-r
    T = (M*x)**2
    L = x*x*(1+r)*(1-T*(1+(1-T)*r*r)/4)/16
    f = (moment(new[:2], M, 2)-moment(old[:2], M, 2))/delta
    assert f >= L
    assert moment(new[:3], M, 1)-moment(old[:3], M, 1) == delta*f/2
    prev = moment(old[:3], M, 2)
    now = moment(new[:3], M, 2)
    def state(i, u, h):
        D = 2+M*M*(i*u)*(h-i*u)
        return (h+i*u)/D, (h+i*u)*D/(4*h)
    def slope(v):
        Z = M*M*v*v
        k = M*M*(1-v*v)/(1-Z)
        return 1-(1-Z)*(1+k)/(4-k*Z)+k*(1-Z)*(k-Z)/(4-k*Z)**2
    a, _ = state(1, x/2, r*x)
    b, q = state(-1, x/2, r*x)
    z, _ = state(-1, r*x/2, x)
    assert (now-prev)/delta >= slope(a)*f-(slope(a)-slope(b))*q*(z*z-b*b)/delta
    candidates = [new]
    if c < d:
        candidates.append((*new[:4], M*d, M*c))
    s = sorted(old)
    for word in ('345621', '235641', '346521', '245631'):
        candidates.append(tuple(s[int(j)-1] for j in word))
    val = reliability(old)
    assert any(reliability(row)>val for row in candidates)


def main():
    g = Random(714)
    for i in range(192):
        M = (F(1, 1000), F(999, 1000), F(g.randrange(1, 100), 100))[i%3]
        x = (F(3, 5), F(999, 1000), F(g.randrange(60, 100), 100))[i//3%3]
        r = (F(1, 2), F(99999, 100000), F(g.randrange(50, 100), 100))[i//9%3]
        w, c, d = (F(k, 100) for k in g.sample(range(1, 100), 3))
        try:
            check(M, x, r, w, c, d)
        except AssertionError:
            print("[FAIL] third position", M, x, r, w, c, d)
            return 1
    print("[PASS] third position, 192 exact moment and likelihood comparisons")
    return 0


if __name__ == "__main__":
    sys.exit(main())
