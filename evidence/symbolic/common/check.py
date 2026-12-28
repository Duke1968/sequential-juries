"""Exact common vote identities and the two-variable tally certificate."""
from pathlib import Path
import os
import sys

venv = Path(__file__).resolve().parents[2] / ".venv" / "bin" / "python3"
if __name__ == "__main__" and venv.exists() and Path(sys.prefix) != venv.parents[1]:
    os.execv(venv, [str(venv), *sys.argv])

import sympy as S


def verify():
    count = 0

    def same(left, right):
        nonlocal count
        if S.cancel(left-right) != 0:
            raise ValueError(f"identity {count+1}")
        count += 1

    c, t, p, v = S.symbols("c t p v")
    m, d = (1+v/p)/2, c*p*(1-v**2/p**2)/4
    D, F = 2+t*v*(p-v), 2-t*v*(p+v)
    P, Q = (p+v)*D/(4*p), (p-v)*F/(4*p)
    r, s = (p+v)/D, (p-v)/F
    same(P.subs(t, c*c), m+c*v*d)
    same((P*r).subs(t, c*c), v*m+d/c)
    same(P+Q, 1)
    same(P*r-Q*s, v)
    same(P*r+Q*s, (p*p+v*v)/(2*p))
    same(r.diff(v), (2-t*(p*p-2*p*v-v*v))/D**2)
    same(r.diff(p), 2*(1-t*v*v)/D**2)
    same(P.diff(v), (2+t*(p*p-3*v*v))/(4*p))
    same(P.diff(p), -v*(2-t*(p*p+v*v))/(4*p**2))
    alpha, gamma = S.symbols("alpha gamma")
    same((P*r/2+Q*(gamma-alpha*s)).subs(p, 1).diff(v, 2),
         (1-2*alpha)/4+3*t*gamma*v/2)

    u, z, w, a = S.symbols("u z w a")
    n, K = z-u, 2-u*(z+u)
    H = n*(w*K-n)**2/(16*z*w*K)
    L = (z*z+u*u)/(4*z)+H
    B = 2*n*n+7*n*n*z*z+18*n*z*(1-z*z)+12*(1-z*z)**2
    same(8*w*z*K**3*L.diff(u, 2), w*K**3*(2+3*u*w)+n*B)
    same(L.diff(u).subs(u, z), S.Rational(1, 2)-w*(1-z*z)/(8*z))
    same(L.diff(u).subs({u: -z, w: z}), -S.Rational(1, 2))

    J = 16*z*H.subs(w, z)
    loss = (J.subs(u, -a)-J.subs(u, a))/2
    divisor = z*(2-z*a-a*a)*(2+z*a-a*a)
    numerator = a*(z*z-a*a)*(3*z*z+a*a-2-z*z*a*a*(2+z*z-a*a))
    same(loss*divisor, numerator)
    target = (z-S.Rational(2, 3))**2*divisor-numerator
    x, y = S.symbols("x y")
    poly = S.Poly(target, a, z)
    # Substitute a=x/[2(1+x)], z=(2+3y)/[3(1+y)] and clear denominators.
    i, j = poly.degree_list()
    transformed = S.cancel(target.subs({a: x/(2+2*x), z: (2+3*y)/(3+3*y)})
                           * (2+2*x)**i * (3+3*y)**j)
    coeffs = S.Poly(transformed, x, y, domain=S.QQ).coeffs()
    if min(coeffs) < 0:
        raise ValueError("tally sign")
    print(f"[PASS] {count} common identities and {len(coeffs)} positive tally coefficients")


if __name__ == "__main__":
    try:
        verify()
    except Exception as error:
        sys.exit(f"[FAIL] {type(error).__name__} {error}")
