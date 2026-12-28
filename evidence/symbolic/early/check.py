"""Exact identities and sign checks for the two early-placement lemmas."""
import sys
from pathlib import Path

venv = Path(__file__).resolve().parents[2] / ".venv" / "bin" / "python3"
if __name__ == "__main__" and venv.exists() and Path(sys.prefix) != venv.parents[1]:
    import os
    os.execv(venv, [str(venv), *sys.argv])

import sympy as s

Q = s.Rational
checks = 0


def equal(a, b):
    global checks
    checks += 1
    if s.cancel(a-b) != 0:
        raise ValueError(f"identity {checks}")


def nonnegative(expr, *ranges):
    """Clear positive denominators. Substitute q/(1+q) on each interval."""
    global checks
    checks += 1
    subs = {}
    for arg in ranges:
        v, lo, hi = arg if isinstance(arg, tuple) else (arg, 0, 1)
        subs[v] = (lo + hi*v)/(1+v)
    num, den = s.fraction(s.cancel(expr.subs(subs)))
    if not ranges:
        ok = expr >= 0
    else:
        ok = (min(s.Poly(num, *subs).coeffs()) >= 0
              and min(s.Poly(den, *subs).coeffs()) >= 0 and den != 0)
    if not ok:
        raise ValueError(f"coefficient sign {checks}")


def verify():
    u, b, t, x, y, z, r, n, d, h, R, U = s.symbols("u b t x y z r n d h R U")
    Dp, Dm = 2+t*u*(b-u), 2-t*u*(b+u)
    vp, vm = (b+u)/Dp, (b-u)/Dm
    pp, pm = (b+u)*Dp/(4*b), (b-u)*Dm/(4*b)
    equal(pp+pm, 1)
    equal(pp*vp-pm*vm, u)
    equal(pp*vp+pm*vm, (b*b+u*u)/(2*b))
    for v, D in [(vp, Dp), (vm, Dm)]:
        equal(v.diff(b), 2*(1-t*u*u)/D**2)

    H = 64-(16+4*U)*R+R**2
    N = 48-16*U+4*U**2-(8+U)*R
    equal((pp*vp**2+pm*vm**2).subs({u:r/2,b:y}),
          y*y/4 + r*r*(N/(4*H)).subs({R:t*r*r,U:t*y*y}))
    equal(4*N-(3-U)*H, 16*U**2+R*(16-8*U-4*U**2-(3-U)*R))
    nonnegative(16-8*U-4*U**2-(3-U)*R, R, U)
    nonnegative(H-44, R, U)

    # Second strongest placement, including the convex envelope.
    g = lambda q: (1-q)*(3-q)**2/32
    equal((1-n)**2/4+(1-n)*(1+n)**2/32, g(n))
    nonnegative(-g(n).diff(n), n)
    equal(g(n).diff(n).subs(n,0)+Q(1,2), Q(1,32))
    equal(g(n).diff(n,2), (7-3*n)/16)
    nonnegative(vp.subs({u:x/2,b:1})-Q(1,2), (x,0,Q(1,2)), t)
    nonnegative(vm.subs({u:x/2,b:1})-Q(1,2)+x/4-t*x*(1-x*x/4)/8,
                (x,0,Q(1,2)), t)
    nonnegative(Q(3,16)-x*(2-x)/4, (x,0,Q(1,2)))
    nonnegative((2-d)/(2+t*z*z*(1-d)*d)-1+(1+t/4)*d/2,
                (d,0,Q(1,4)), (z,0,Q(1,2)), t)
    f = d*d/4+(1-d/2)*g(1-(1+t/4)*d/2)+(d/2)*g(d/2)
    equal(f/d, (13+t)/64+(68+4*t+t*t)*d/512+
          (256-80*t-4*t*t+t**3)*d*d/16384-
          (128+48*t+12*t*t+t**3)*d**3/32768)
    nonnegative(Q(243,1024)+37*t/2048-f/d, (d,0,Q(1,4)), t)
    nonnegative(Q(1,4)+t/48-Q(243,1024)-37*t/2048, t)
    nonnegative((3-t/4)/64-Q(3,16)*(1-15*t/32)*(Q(1,4)+t/48), t)

    # Strongest first with a herding second voter.
    e, D0 = h-Q(1,2), 2-t*(h+Q(1,2))/2
    B = h**3/4-e**2
    equal(B,(1-h)*(-h*h+3*h-1)/4)
    nonnegative(B, (h,Q(1,2),1))
    equal(2+t*n*z*z*(1-n)-(1+n), (1-n)*(1+t*n*z*z))
    nonnegative(9-(1-n)**2*(8+(1+n)**3), n)
    equal(81*e*e/(128*h)-9*e*z/16+h*z*z/8, (4*h*z-9*e)**2/(128*h))
    nonnegative(B-81*e*e/(128*h), (h,Q(1,2),Q(7,10)))
    equal(Q(4,27)-n*(1-n)**2,(1-3*n)**2*(4-3*n)/27)
    nonnegative(Q(7,5)-9*Q(4,27)-Q(1,16))
    nonnegative(Q(9,40)-Q(4,27)-Q(1,16))
    nonnegative(4-7*t/4-D0**2, (h,Q(1,2),1), t)
    nonnegative(2*t-2*D0*t*e-t*t*e*e, (h,Q(1,2),1), t)
    equal(Q(7,5)*(4-7*t/4)+Q(9,40)*2*t, Q(28,5)-2*t)
    nonnegative(B+3*h/16-Q(7,40), (h,Q(7,10),1))
    nonnegative(B+(h*(3-t)/16-Q(7,40)+t/16)*z*z, (h,Q(7,10),1),t,z)


if __name__ == "__main__":
    try:
        verify()
    except Exception as error:
        print(f"[FAIL] {type(error).__name__} {error}")
        sys.exit(1)
    print(f"[PASS] {checks} symbolic identities and sign checks for both early-placement lemmas")
