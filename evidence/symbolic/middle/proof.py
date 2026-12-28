"""Exact integer coefficient proof of the strongest-fourth comparison.

Run from the project root with .venv/bin/python3 symbolic/middle/proof.py.
See README.md for the polynomial list and the analytic reduction.
"""
from functools import lru_cache
from itertools import product
from math import comb
from sympy.polys.domains import ZZ
from sympy.polys.rings import ring

R, x, u, t = ring("x,u,t", ZZ)
one = R.one


@lru_cache(None)
def change(n, d, a, b, c):
    """Coefficients of (a+bz)^d (1+z)^(n-d) c^(n-d)."""
    return tuple(
        (j, c**(n-d) * sum(
            comb(d, i) * a**(d-i) * b**i * comb(n-d, j-i)
            for i in range(max(0, j+d-n), min(j, d)+1)
        )) for j in range(n+1)
    )


def transform(poly, ranges):
    for axis, (a, b, c) in enumerate(ranges):
        degree = max(idx[axis] for idx in poly)
        out = {}
        for idx, k in poly.items():
            for d, m in change(degree, idx[axis], a, b, c):
                if m:
                    key = idx[:axis] + (d,) + idx[axis+1:]
                    out[key] = out.get(key, 0) + m*k
        poly = {idx: k for idx, k in out.items() if k}
    return poly


def check(name, poly, rx, ru, triangle=False):
    if triangle:
        # Parametrize a/c <= u <= x by u=(a+(cx-a)r)/c, 0 <= r <= 1.
        a, b, c = ru
        if a != b:
            raise ValueError("bad lower endpoint")
        m = poly.degree(u)
        out = R.zero
        for j in range(m+1):
            coeff = R.from_dict({(i, 0, k): v for (i, h, k), v in poly.items() if h == j})
            out += coeff * (a + (c*x-a)*u)**j * c**(m-j)
        poly, ru = out, (0, 1, 1)
    coeffs = transform(poly, (rx, ru, (0, 1, 1)))
    if not coeffs or min(coeffs.values()) < 0:
        raise ValueError(f"{name} at ranges {rx}, {ru}, triangle={triangle}")
    return len(coeffs)


def branch(p, q, v, e):
    n = p+v
    A = 2+t*v*(p-v)
    m = q*A+e*n
    B = 2*A**2+e*t*n*(q*A-e*n)
    return n, A, m, B


def tie():
    terms = [(sgn, e, *branch(p, q, e*u, -1))
             for sgn, p, q in ((1, one, x), (-1, x, one)) for e in (1, -1)]
    # 16x times the old minus new mixed mass. Check both possible herd statuses.
    for clip in [False, True]:
        num, den = R.zero, one
        for s, e, n, A, m, B in terms:
            if s == 1 and e == 1 and clip:
                continue
            a, b = -s*n*m*B, A**2
            num, den = num*b+a*den, den*b
        yield check("mixed mass", num, (1, 2, 2), (0, 1, 2))
    # Flags specify whether to include the fifth vote on the plus/minus path.
    for j, k, flags in ([(1, 2, f) for f in product((0, 1), repeat=2)]
                        + [(9, 10, (1, 1)), (1, 1, (1, 1))]):
        for rx in ([(2, 3, 4), (3, 4, 4)] if flags[0] == 0 else [(1, 2, 2)]):
            # 64x times the base difference plus the proposed loss budget.
            num = (1-x)*(80*(x-u*u)+30*x+(8*(1-x)**2 if j == k else 0))
            den = 5*one
            for s, e, n, A, m, B in terms:
                if flags[0 if e == 1 else 1]:
                    a, b = s*n*m*(j*B+k*A*m)**2, j*k*A**2*B
                elif s == 1 and e == 1 and rx[0] == 2:
                    a, b = n*(2*x-1)*((2*x+1)*A-4*n), one
                else:
                    a, b = 4*s*n*m**2, A
                num, den = num*b+a*den, den*b
            yield check(f"tie {j}/{k}, {flags}", num, rx, (0, 1, 2))


def agreement():
    n, A, m, B = branch(one, x, -u, 1)
    h, D, l, E = branch(x, one, -u, 1)
    # 16x D times the lower bound for the small-x gain before subtracting the budget.
    Q0 = 4*x*(1-u)**2*D-h*l*l
    yield check("small", 27*Q0-(27*x**3+16*x)*D, (0, 1, 2), (0, 0, 1), triangle=True)
    # Q and M are 16x A² D² times the weighted bias and mass differences.
    Q = (n*m*m*D-h*l*l*A)*A*D
    M = n*m*B*D**2-h*l*E*A**2
    target = (1-x)*(30*x+8*(1-x)**2)*A**2*D**2
    for expr, label in [(20*Q, "bias"), (10*Q+5*M, "bias and mass")]:
        yield check(label, expr-target, (1, 2, 2), (0, 1, 2))
        yield check(label, u*expr-(1-u)*target, (2, 3, 4), (1, 1, 2), triangle=True)
        yield check(label, u*expr-(1-u)*target, (3, 4, 4), (2, 3, 4))
    # Here u denotes the posterior k, rather than the incoming agreement bias.
    # Polynomial equals 1440x times the lower bound on S(-k,x,w)-2k/15.
    herd = 360*(x-u)**2 + 2*(x+u)*(9-5*(x+u))**2 - 192*x*u
    yield check("herding", herd, (0, 3, 8), (0, 0, 1), triangle=True)
    yield check("herding", herd, (3, 6, 8), (0, 3, 8))


if __name__ == "__main__":
    try:
        counts = [*agreement(), *tie()]
        if len(counts) != 19:
            raise ValueError("incomplete certificate")
        print(f"[PASS] Strongest fourth: {len(counts)} polynomial expansions, "
              f"{sum(counts)} positive coefficients, no negative coefficients")
    except Exception as exc:
        print(f"[FAIL] {exc}")
        raise SystemExit(1)
