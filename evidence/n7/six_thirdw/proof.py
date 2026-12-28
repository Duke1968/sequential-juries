"""Exact signs used by the third-place comparison. No sampling."""
import sympy as sp
from math import comb


def require(condition, label):
    if not condition:
        raise SystemExit("[FAIL] " + label)


def lift(table, axis):
    """Replace z by Z/(1+Z) and clear its positive denominator."""
    d = max(k[axis] for k in table)
    out = {}
    for k, v in table.items():
        key = list(k)
        for j in range(k[axis], d + 1):
            key[axis] = j
            t = tuple(key)
            out[t] = out.get(t, 0) + v * comb(d - k[axis], j - k[axis])
    return {k: v for k, v in out.items() if v}


def orientation():
    r, t = sp.symbols("r t")

    def moment(h, x):
        return x + (h*h - x)*(1 - t*x)**2 / ((2 - t*x)**2 - t*t*h*h*x)

    delta = moment(1, r*r/4) - moment(r, sp.Rational(1,4))
    num, den = sp.cancel(delta/(1-r*r) - sp.Rational(3,64)).as_numer_denom()
    sign = sp.sign(den.subs({r: sp.Rational(1,2), t: 0}))
    for f in (sign*num, sign*den):
        scaled = f.subs(r, (1+r)/2) * 2**sp.degree(f, r)
        terms = sp.Poly(scaled, r, t, domain=sp.ZZ).as_dict()
        for axis in range(2):
            terms = lift(terms, axis)
        require(terms and min(terms.values()) > 0, "pair orientation")
    print("[PASS] orientation, r in [1/2,1], t in [0,1]")


def convexity():
    s, B, C, r = sp.symbols("s B C r")

    def ratio(z):
        u = 2 + B*z*(1-z)
        v = B*(1+z)**2
        n = C*u**4 + (3-2*C)*v*u**2 - 2*v**2
        d = 4*u**4 - (4+C)*v*u**2 + v**2
        return (1+z)*u*n, d

    def even(expr):
        a = sp.Poly(sp.expand(expr), s, B, C, domain=sp.ZZ)
        require(all(i % 2 == 0 for i,j,k in a.monoms()), "parity")
        return sp.Poly.from_dict({(i//2, j, k): v for (i,j,k), v in a.terms()},
                                 (r, B, C), domain=sp.ZZ)

    m, v = ratio(s)
    n, w = ratio(-s)
    p, q = even(m*w + n*v), even(v*w)
    a = p.diff(r)*q - q.diff(r)*p
    deriv = a.diff(r)*q - 2*a*q.diff(r)
    # B = C * u for u in [0,1].
    terms = {(i,j,k+j): int(v) for (i,j,k), v in deriv.terms()}
    for axis in range(3):
        terms = lift(terms, axis)
    require(terms and min(terms.values()) > 0, "second derivative")
    print(f"[PASS] ordered two-vote second moment convexity, {len(terms)} positive coefficients")


if __name__ == "__main__":
    orientation()
    convexity()
