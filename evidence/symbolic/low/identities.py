"""Derive both low-third bounds and compare the cleared polynomials to verify.target."""
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import os
import sys

here = Path(__file__).resolve()
venv = here.parents[2] / ".venv" / "bin" / "python3"
if __name__ == "__main__" and venv.exists() and Path(sys.prefix) != venv.parents[1]:
    os.execv(venv, [str(venv), *sys.argv])

import sympy as S


def run():
    # Load the sibling checker by path, avoiding a collision with scripts/verify.py.
    spec = spec_from_file_location("low_certificate", here.with_name("verify.py"))
    cert = module_from_spec(spec)
    spec.loader.exec_module(cert)
    count = 0

    def same(name, left, right):
        nonlocal count
        if S.cancel(left-right) != 0:
            raise ValueError(name)
        count += 1

    x, z, b, t, a, y = S.symbols("x z b t a y")
    u, H, v, d, r, k = S.symbols("u H v d r k")
    D, N, g = S.symbols("D N g")

    def den(j, p):
        return 2+t*j*(p-j)

    def prob(j, p):
        return (p+j)*den(j, p)/(4*p)

    def mag(j, p):
        return (p+j)/den(j, p)

    # Conditional update and the two chord comparisons.
    pp, pm = prob(u, H), prob(-u, H)
    vp, vm = mag(u, H), mag(-u, H)
    same("mass", pp+pm, S.Integer(1))
    same("signed mean", pp*vp-pm*vm, u)
    same("mean magnitude", pp*vp+pm*vm, (H**2+u**2)/(2*H))
    same("ordered support", vp-vm,
         2*u*(2-t*(H**2+u**2))/(den(u, H)*den(-u, H)))
    for sign in (-1, 1):
        j = sign*u
        same("ability derivative", mag(j, H).diff(H), 2*(1-t*u**2)/den(j, H)**2)
        same("scale chord", (H+j)/2-mag(j, H), t*j*(H**2-u**2)/(2*den(j, H)))
        same("zero scale mass", prob(j, H).subs(t, 0), (H+j)/(2*H))
    same("magnitude increment", (H**2+u**2)/(4*H)-u/2, (H-u)**2/(4*H))

    # On 0 <= v <= z, d=z-v. At d=2b the two formulas agree to first order.
    same("correction monotonicity", ((d-r)**2/d).diff(d), 1-r**2/d**2)
    inactive = d**2/(4*z)
    active = inactive+d*(2*b-d)**2/(32*z*b)
    same("combined square", active, d*(d+2*b)**2/(32*z*b))
    for j in (0, 1):
        same("join", active.diff(d, j).subs(d, 2*b), inactive.diff(d, j).subs(d, 2*b))
    same("active curvature", active.diff(d, 2), (3*d+4*b)/(16*z*b))
    same("inactive curvature", inactive.diff(d, 2), 1/(2*z))
    same("slope jump at z", active.diff(d).subs(d, 0), b/(8*z))
    half = S.Rational(1, 2)
    same("origin, inactive", half-inactive.diff(d).subs(d, z), S.Integer(0))
    same("origin, active", half-active.diff(d).subs(d, z), (2*b-z)*(3*z-2*b)/(32*z*b))

    # Old order. D,N remain indeterminates while clearing the denominator.
    D0, N0 = 2*(8-t*x*(2+x)), 4*(2-x)
    same("old agreement", mag(x/2, 1)-half,
         x*(2-t*(1-x/2))/(4*den(x/2, 1)))
    same("old disagreement", mag(-x/2, 1), N0/D0)
    same("old split mass", prob(-x/2, 1), (2-x)*D0/64)
    same("old second value", (prob(x/2, 1)*mag(x/2, 1)+prob(-x/2, 1)*mag(-x/2, 1))/2,
         S.Rational(1, 4)+x**2/16)
    old_gain = (H-u)**2/(4*H)
    for sign in (-1, 1):
        j = (H+sign*u)/2
        old_gain += (j/H)*active.subs(d, z-j)
    old_extra = (2-x)*D/64*old_gain.subs({u: N/D, H: g/2})
    old_num = S.cancel(16384*g*z*b*D**3*old_extra)
    T = 128*z*b*D**2*(g*D/2-N)**2
    for sign in (-1, 1):
        R = g*D/2+sign*N
        B = 2*D*z-R
        T += R*B*(16*b*D*B+(4*b*D-B)**2)
    same("old T", old_num, (2-x)*T)

    # New order. Compute both contributions directly from conditional votes.
    L, M = 8+t*a*(2*y-a), 8-t*a*(2*y+a)
    F = 2*(2*y+a)
    J = 2*L**2-t*F*(L+F)
    agreement = prob(a/2, y)
    U = mag(a/2, y)
    dissent = prob(-U, 1)
    bias = mag(-U, 1)
    same("new opening mass", agreement, (2*y+a)*L/(32*y))
    same("new opening magnitude", U, F/L)
    same("new dissent mass", dissent, (L-F)*J/(4*L**3))
    same("new dissent magnitude", bias, L*(L-F)/J)
    same("tangent remainder", (b-k)**2/(4*b)-(3*b-4*k)/16, (b-2*k)**2/(16*b))
    moment = agreement*U**2+prob(-a/2, y)*mag(-a/2, y)**2
    base_num = S.cancel(16*L*M*(moment/4-x**2/16))
    tangent_num = S.cancel(2048*y*L**2*agreement*dissent*(3*b-4*bias)/16)
    same("new C", base_num, (a*a-x*x)*L*M+(4*y*y-a*a)*(4-t*a*a)**2)
    same("new E", tangent_num, (2*y+a)*(L-F)*(3*b*J-4*L*(L-F)))

    # Positive denominators for 0 <= x,t <= 1 and 0 <= a <= y <= 1.
    same("D lower bound", D0/2, 5+(1-x)*(x+3)+(1-t)*x*(2+x))
    same("u <= 1/2", D0-2*N0, 2*x*(4-t*(2+x)))
    same("M lower bound", M, 5+(1-a)*(a+3)+2*a*(1-y)+(1-t)*a*(2*y+a))
    same("L-F lower bound", L-F, 2+4*(1-y)+2*(1-a)+t*a*(2*y-a))
    same("J positivity", J, (L-F)*(2*L+F)+(1-t)*F*(L+F))

    # Clear the three denominators independently. Substitute directly into the
    # resulting integer polynomials, without reusing any code that constructs T,C,E.
    l, m, C, E, O = S.symbols("l m C E O")
    divisor = 16384*g*z*b*D**3*y*l**2*m
    raw = C/(16*l*m)+E/(2048*y*l**2)-O/(16384*g*z*b*D**3)
    cleared = S.cancel(divisor*raw)
    same("common denominator", cleared, 8*g*z*b*D**3*(128*y*l*C+m*E)-O*y*l**2*m)

    def evaluate(expr, values):
        names = sorted(expr.free_symbols, key=str)
        polynomial = S.Poly(expr, *names, domain=S.ZZ)
        result = cert.R.zero
        for powers, coeff in polynomial.terms():
            term = int(coeff)*cert.one
            for name, exponent in zip(names, powers):
                if exponent:
                    term *= values[name]**exponent
            result += term
        return result

    # r = g D/2. Expose the factor of two in D before conversion to ZZ.
    Dh = S.Symbol("Dh")
    for big, top in product((False, True), repeat=2):
        X, Z, B, scale = cert.R.gens
        values = {x: X, z: Z, b: B, t: scale, a: Z if top else X, y: X if top else Z,
                  g: cert.one if big else 2*B}
        for symbol, expression in ((D, D0), (Dh, D0/2), (N, N0), (l, L), (m, M),
                                   (C, base_num), (E, tangent_num), (O, old_num.subs(D, 2*Dh))):
            values[symbol] = evaluate(expression, values)
        if evaluate(cleared, values) != cert.target(big, top):
            raise ValueError(f"target big={big} top={top}")
    print(f"[PASS] Low third: {count} identities and four exact target comparisons")


if __name__ == "__main__":
    try:
        run()
    except Exception as error:
        sys.exit(f"[FAIL] {type(error).__name__} {error}")
