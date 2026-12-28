"""Independent checks of suffix algebra, moment derivatives and rank coverage."""

from collections import Counter
from itertools import permutations

import sympy as sp


def check(name, residue):
    value = sp.cancel(residue)
    if value != 0:
        raise SystemExit(f"[FAIL] {name}: {value}")


def pair():
    r, x, y, u = sp.symbols("r x y u")

    def D(v, a):
        return 2 + v*(a-v)

    def p(v, a):
        return (a+v)*D(v, a)/(4*a)

    def k(v, a):
        return (a+v)/D(v, a)

    def P(a, b):
        return p(r, a)*p(k(r, a), b)

    def Q(a, b):
        return p(r, a)*(b+k(r, a))**2/(4*b)

    K = (x*x+y*y)*(2-r*r)+2*x*y*(1-r*r)-(x+y)*r*(2-r*r-x*y)-2*r*r
    B = (16-2*(x*x+y*y)-12*r*r+2*r**4+r*(x+y)*(8-3*r*r-x*y)
         + r*r*(x*x+4*x*y+y*y))
    F = (x-y)*(1-r*r)**2/(16*x*y*D(r, x)*D(r, y))
    E = 16*x*y*D(r, y)*((x+r)**2/(4*x)-Q(y, x))/(y-r)
    A = (y*(2-r*r)-r)/(1-r*y)
    check("active Q", Q(x, y)-Q(y, x)-F*K)
    check("active P", P(x, y)-P(y, x)-F*(2*(x+y)+r*(x-r)*(y-r))*B/(D(r, x)*D(r, y)))
    check("copy Q", E.diff(x)-2*D(r, y)*(x*(2-r*r-y*r)-y+r))
    check("positive decomposition", K.subs(r, u)-(x*(x-u)+y*(y-u))*(2-u*u)
          - 2*(1-u*u)*(x*y-u*u)-u*(x*y*(x+y)-2*u**3))
    check("probability derivative", p(r, x).diff(x)+r*(2-x*x-r*r)/(4*x*x))
    check("bias derivative", k(r, x).diff(x)-2*(1-r*r)/D(r, x)**2)
    check("copy threshold", k(r, A)-y)
    mass, bias_mass, w = sp.symbols("mass bias_mass w")
    s = bias_mass/mass
    M = mass*p(s, w)
    J = mass*(w+s)**2/(4*w)
    check("Jacobian 11", M.diff(mass)-(w+s**3)/(2*w))
    check("Jacobian 12", M.diff(bias_mass)-(2+w*w-3*s*s)/(4*w))
    check("Jacobian 21", J.diff(mass)-(w*w-s*s)/(4*w))
    check("Jacobian 22", J.diff(bias_mass)-(w+s)/(2*w))


def moments():
    v, s, t = sp.symbols("v s t")
    V, T, H = v*v, t*v*v, s*s-v*v
    r = t*H/(1-T)
    D = 4-r*T
    # Sum both signs of the posterior update, then subtract the old square.
    J = sum((s+b)**3/(4*s*(2+t*b*(s-b))) for b in (v, -v)) - V
    check("moment increment", J-H*(1-T)/D)
    check("ability derivative", J.diff(s)-8*s*(1-T)/D**2)
    check("input derivative", J.diff(v)-2*v*(1-T)*(r*(r-T)/D**2-(1+r)/D))
    check("scale derivative", J.diff(t)+2*H*V*(2-r)/D**2)
    check("copy limit", J.subs(s, v))


def ranks():
    # Count after the local two-suffix restriction, before opening filters.
    targets = [(0,0,0,0,0,240), (0,0,40,0,40,160),
               (0,32,48,16,48,96), (12,72,36,36,36,48)]
    for q, want in enumerate(targets):
        counts = Counter()
        for x, y, z, c, d, e in permutations(range(6)):
            if e >= min(c, d):
                continue
            if z < q:
                case = (x >= q) + (y >= q)
            elif y < q:
                case = 3 + (x >= q)
            else:
                case = 5
            if case in (2, 4) and (max(c, d) < q or (min(c, d) < q) != (q == 3)):
                raise SystemExit(f"[FAIL] suffix chart q={q} {(x,y,z,6,c,d,e)}")
            if case == 3 and (min(c, d) < q or (e < q) != (q == 3)):
                raise SystemExit(f"[FAIL] two openers q={q} {(x,y,z,6,c,d,e)}")
            counts[case] += 1
        got = tuple(counts[i] for i in range(6))
        if got != want:
            raise SystemExit(f"[FAIL] q={q} {got} vs {want}")


if __name__ == "__main__":
    pair()
    moments()
    ranks()
    print("[PASS] 11 suffix identities, 5 moment identities, 4 x 240 rank partitions")
