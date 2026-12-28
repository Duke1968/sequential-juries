"""Exact symbolic signs for the strongest-first opening swap."""
from math import comb
from pathlib import Path
import os
import sys

venv = Path(__file__).resolve().parents[2] / ".venv" / "bin" / "python3"
if __name__ == "__main__" and venv.exists() and Path(sys.prefix) != venv.parents[1]:
    os.execv(venv, [str(venv), *sys.argv])

import sympy as S
from sympy import Rational as Q

checks = 0
largest = 0


def same(name, left, right):
    global checks
    if S.cancel(left-right) != 0:
        raise ValueError(name)
    checks += 1


def pos(name, expr, *variables):
    """Nonnegative power coefficients after the positive orthant substitution."""
    global checks, largest
    num, den = S.cancel(expr).as_numer_denom()
    if den.subs(dict.fromkeys(variables, Q(1, 2))) < 0:
        num, den = -num, -den
    for f in (num, den):
        poly = S.Poly(f, *variables, domain=S.QQ)
        terms = poly.as_dict()
        size = 1
        for i, n in enumerate(poly.degree_list()):
            size *= n+1
            acc = {}
            for k, value in terms.items():
                for j in range(k[i], n+1):
                    key = (*k[:i], j, *k[i+1:])
                    acc[key] = acc.get(key, 0) + value * comb(n-k[i], j-k[i])
            terms = acc
        if not terms or min(terms.values()) < 0:
            raise ValueError(name)
        largest = max(largest, size)
    checks += 1


def suffix():
    u, k, t, w, z, n = S.symbols("u k t w z n")
    # Normalize Z=1. Here t stands for t Z^2.
    K = 2-t*u*(1+u)
    L = (1+u*u)/4 + (1-u)*(w*K-1+u)**2/(16*w*K)
    pos("positive-side curvature", L.diff(u, 2)-Q(1, 4), u, w, t)
    slope = (1-n)*(3*n-1-t*(1+n)/2)/(16*n)
    same("slope at zero", L.diff(u).subs({u: 0, w: 1/(2*n)}), slope)
    pos("slope bound", (Q(1, 16)-slope).subs(n, (1+k)/2), k, t)
    pos("small Z slope", slope.subs({n: (1+k)/2, t: 16*t/25}), k, t)
    outer = Q(1, 2)-1/(6*z)-(z-u)*(3-u/z)**2/(32*(1-2*u))
    pos("outer endpoint", S.cancel(outer.subs(z, 1-u)).subs(u, k/2), k)


def secants():
    # Normalize Z=1. The sum of the two secant arguments is h.
    s, h, t, k, y = S.symbols("s h t k y")

    def J(j):
        K = 2-t*j*(1+j)
        return (1-j)*(K-1+j)**2/K

    A = S.cancel((J(s)-J(h-s))/(h*(h-2*s)))

    def trial(label, h0, h1, T, bound):
        e = (bound-A).subs(s, k*h/2).subs({h: h0+y*(h1-h0), t: t*T})
        pos(label, e, k, y, t)

    trial("inner upper", Q(1, 2), 1, 1, Q(4, 3))
    trial("inner lower", Q(1, 4), Q(1, 2), Q(16, 25), Q(4, 3))
    trial("inner weak", Q(1, 4), 1, 1, 2)
    pos("inner wide", (Q(4, 3)-A).subs(s, h-1+k*(1-h/2)).subs(h, 1+y), k, y, t)


def third():
    h, k, t, z, u, alpha, gamma = S.symbols("h k t z u alpha gamma")
    p = (h+u)*(2+t*u*(h-u))/(4*h)
    q = 1-p
    r = (h+u)/(2+t*u*(h-u))
    s = (h-u)/(2-t*u*(h+u))
    same("mean", p*r+q*s, (h*h+u*u)/(2*h))
    same("span", r+s-h, h*t*t*u*u*(h*h-u*u)/((2+t*u*(h-u))*(2-t*u*(h+u))))
    same("agreement curvature", (p*r/2+q*(gamma-alpha*s)).diff(u, 2),
         (1-2*alpha)/(4*h)+3*t*gamma*u/(2*h))
    same("velocity", -4*h*q*s.diff(u),
         (h-u)*(2-t*(h*h+2*h*u-u*u))/(2-t*u*(h+u)))

    def small(name, expr):
        pos(name, S.cancel(expr).subs(u, h*k).subs(h, z/2), k, z, t)

    small("small voter spread", r-s-7*u/8)
    small("small voter speed", p*r.diff(u)-q*s.diff(u)-Q(2, 5))
    small("small voter clipped", p*r.diff(u)-u/(3*h))


def pairchecks():
    x, t, k = S.symbols("x t k")
    delta = (1-x*x)*(8-t*(1+x*x))/(32*x)
    a = 2*(x*x+x+1)/((1+x)*(8-t*(1+x*x)))
    m = 2*(2-x)/(8-t*x*(2+x))
    d = 2*(2*x-1)/(8-t*(2*x+1))
    R = (2*x-1)*(8-t*(2*x+1))/(32*x)/delta
    v = 2*(2*x+1)/(8+t*(2*x-1))
    C = S.cancel(R*(m*m-d*d))

    def pair(name, expr):
        pos(name, S.cancel(S.together(expr)).subs(x, (1+k)/2), k, t)

    pair("herd small", 5*C/12-a*a+m*m)
    pair("herd large", C/3+(Q(1, 4)+m*m)**2-a*a)
    pair("herd wide", C/4+(Q(4, 5)-a)**2+m*m-a*a)
    for h, label in ((v, "v"), (S.Integer(1), "1")):
        A = 7*(v-a)**2/64-(a*a-m*m)/4
        pair("active small "+label, A/2+C/12-3*(a-m)*(h-m)/32)
        for Z, tag in ((h/2, "h/2"), (S.Integer(1), "1")):
            pair("active large "+label+","+tag,
                 A*Z+C*h/12-3*(a-m)*(h-m)**2/32+h*((Z-(h+m)/2)/40-Q(1, 400)))


if __name__ == "__main__":
    try:
        suffix()
        secants()
        third()
        pairchecks()
    except Exception as e:
        sys.exit(f"[FAIL] {type(e).__name__} {e}")
    print(f"[PASS] {checks} exact identities and coefficient checks, at most {largest} coefficients")
