"""Exact polynomial proof of the strongest-second rotations.

Run .venv/bin/python3 symbolic/secondproof/proof.py after the project gate.
The chart substitution, quadratics and branch indices follow README.md.
"""
from collections import Counter
from functools import cache
from math import comb, lcm
import sys
import numpy as np
from sympy.polys.rings import ring
from sympy.polys.domains import ZZ

R, x, h, t = ring("x,h,t", ZZ)
FACTORS = []


def factor(poly):
    """A single positive denominator, stored by index with its multiplicity."""
    if poly not in FACTORS:
        FACTORS.append(poly)
    return Counter([FACTORS.index(poly)])


def times(poly, n, factors):
    out = poly * n
    for i, power in factors.items():
        for _ in range(power):
            out *= FACTORS[i]
    return out


class Q:
    """Rational polynomial P / (N product_i FACTORS[i]**D[i])."""
    def __init__(self, P=0, N=1, D=None):
        self.P = R(P) if isinstance(P, int) else P
        self.N = N
        self.D = D or Counter()

    def __neg__(self):
        return Q(-self.P, self.N, self.D)

    def __add__(self, q):
        if not isinstance(q, Q):
            q = Q(q)
        if not self.P:
            return q
        if not q.P:
            return self
        d = self.D | q.D
        n = lcm(self.N, q.N)
        a = times(self.P, n // self.N, d - self.D)
        b = times(q.P, n // q.N, d - q.D)
        return Q(a + b, n, d)

    __radd__ = __add__

    def __sub__(self, q):
        return self + (-q)

    def __truediv__(self, n):
        if type(n) is not int or n <= 0:
            raise ValueError("scalar divisor")
        return Q(self.P, n * self.N, self.D)

    def __mul__(self, q):
        if isinstance(q, Q):
            return Q(self.P * q.P, self.N * q.N, self.D + q.D)
        return Q(self.P * q, self.N, self.D)

    __rmul__ = __mul__


def branches(flavor, herd):
    """Arrays P, V, PV, PV^2 for old A K S then new A K S."""
    out = []
    new = (x, h, R.one) if flavor == 1 else (h, x, R.one)
    for old, (u, b, d) in ((True, (x, R.one, h)), (False, new)):
        for i, (j, e) in enumerate(((1, -1), (-1, 1), (-1, -1))):
            A = 8 + t*j*u*(2*b - j*u)
            n = 2*(2*b + j*u)
            m = d*A + e*n
            H = 2*A*A + t*e*n*(d*A - e*n)
            F, K, L = factor(A), factor(H), factor(b*d)
            if old and herd and i == 0:
                n, m = R.zero, R.zero
            P = Q(n*m*H, 256, L + F + F)
            V = Q(m*A, 1, K)
            M = Q(n*m*m, 256, L + F)
            E = Q(n*m**3, 256, L + K)
            out.append((P, V, M, E))
    return list(zip(*out))


def structural(flavor, herd):
    P, V, _, _ = branches(flavor, herd)
    if not herd:
        yield 'rA>=sA', V[3] - V[0]
        yield 'aA>=bA', P[3] - P[0]
    yield 'rS>=sS', V[5] - V[2]
    yield 'aS>=bS', P[5] - P[2]
    yield 'rA<=sK', V[1] - V[3]
    yield 'rK>=sK-cap', V[4] - V[1] + Q(t*(1-h))/20
    yield 'sK>=rS-cap', (V[1] - V[5] + Q(1-h)/200)*(1+t)**3
    if flavor == 1:
        yield 'aK<=bK', P[1] - P[4]


class Quad:
    """A z^2 + B z + C."""
    def __init__(self, A=0, B=0, C=0):
        self.A, self.B, self.C = (v if isinstance(v, Q) else Q(v) for v in (A, B, C))

    def __add__(self, other):
        return Quad(self.A + other.A, self.B + other.B, self.C + other.C)

    def __sub__(self, other):
        return Quad(self.A - other.A, self.B - other.B, self.C - other.C)

    def __mul__(self, q):
        return Quad(self.A*q, self.B*q, self.C*q)

    def __truediv__(self, q):
        return Quad(self.A/q, self.B/q, self.C/q)

    def bil(self, u, v):
        return self.A*(u*v) + self.B*((u+v)/2) + self.C


def spline(flavor, herd):
    P, V, M, E = branches(flavor, herd)
    b = P[1]
    B = (M[3]-M[0]) + (M[4]-M[1]) + (Q(h-x)/4 if flavor == 2 else 0)
    C = 8 + t

    def phi(i, j):
        """P_i (z - V_j)^2 / 4."""
        if i == j:
            return Quad(P[i], -M[i]*2, E[i])/4
        return Quad(P[i], -P[i]*V[j]*2, P[i]*V[j]*V[j])/4

    def linear(i, j):
        """P_i z (z - V_j)."""
        return Quad(P[i], -(M[i] if i == j else P[i]*V[j]))

    def upper(i, j):
        return linear(i, j)*C/64 - phi(i, j)/4

    A = phi(3, 3) - phi(0, 0) + (linear(0, 3)-linear(0, 0))*(1+t)/24
    old_S = Quad() - phi(2, 2) - upper(2, 2)
    old_K = Quad() - phi(1, 1) - upper(1, 1)
    S = old_S + phi(5, 5) + upper(2, 5)
    left = B - b*(1-h)/500
    L = A + Quad(B=left)
    yield 'base', left
    yield 'A+A', L.bil(V[3], V[3])
    g = (V[5]-V[2]) - (V[5]-V[3])*(2*(1-h))
    yield 'A+cap', L.bil(V[3], V[3]) - P[2]*g*(g*12 + V[3]*C)/64
    yield 'A+S', L.bil(V[2], V[2])
    mid = (V[3] + V[2])/2
    for j in (3, 2):
        yield 'A+mid'+str(j), L.bil(mid, V[j])
        yield 'S+end'+str(j), (L+old_S).bil(V[5], V[j])
    yield 'S+S', (L+old_S).bil(V[5], V[5])
    AS = A + S + Quad(B=B)
    yield 'S+K', AS.bil(V[5], V[1])
    yield 'K+K', AS.bil(V[1], V[1])
    AK = AS + old_K
    yield 'K+k', AK.bil(V[1], V[4])
    yield 'S+k', AK.bil(V[5], V[4])
    for i in ((4,) if flavor == 1 else (4, 1)):
        total = AK + phi(4, 4) + upper(i, 4) - Quad(B=b*(t*(1-h))/100)
        yield 'k+k'+str(i), total.bil(V[4], V[4])
        yield 'k+1'+str(i), total.bil(V[4], Q(1))
        yield '1+1'+str(i), total.bil(Q(1), Q(1))


@cache
def matrix(n, a, b, c, d):
    """Expansion coefficients of (a+bX)^i (c+dX)^(n-i), by column."""
    return tuple(
        (j, i, sum(
            comb(i, l)*a**(i-l)*b**l * comb(n-i, j-l)*c**(n-i-j+l)*d**(j-l)
            for l in range(max(0, i+j-n), min(i, j)+1)
        )) for i in range(n+1) for j in range(n+1)
    )


def change(P, axis, pars):
    arr = np.moveaxis(P, axis, 0)
    out = np.zeros_like(arr)
    for j, i, value in matrix(len(arr)-1, *pars):
        if value:
            out[j] += value*arr[i]
    return np.moveaxis(out, 0, axis)


def tensor(P):
    a = np.zeros(tuple(n+1 for n in P.degrees()), dtype=object)
    for idx, k in P.items():
        a[idx] = int(k)
    return a


def xmh(P):
    """Substitute x = h+X."""
    out = R.zero
    for (i, j, k), v in P.items():
        for a in range(i+1):
            key = (a, i+j-a, k)
            out[key] = out.get(key, 0) + v*comb(i, a)
    return out


UNIT = (0, 1, 1, 1)


def substitute(P, chart):
    # First reach 0 <= X <= H. Then set X=H r.
    if chart == 'lo1':
        F = change(tensor(P), 1, (15, 6, 32, 0))
        pars = (0, 15, 26, 26)
    elif chart == 'lo2':
        F = change(tensor(xmh(P)), 1, (15, 6, 26, 0))
        pars = (0, 11, 32, 32)
    elif chart in ('hi1', 'herd1'):
        F = tensor(P)
        pars = (15, 26, 26, 26) if chart == 'hi1' else (2, 3, 4, 4)
    elif chart in ('hi2', 'herd2'):
        F = change(change(tensor(P), 0, (1, -1, 1, 0)), 1, (1, -1, 1, 0))
        pars = (0, 11, 32, 32) if chart == 'hi2' else (1, 2, 4, 4)
    else:
        raise ValueError(chart)
    size = max(i+j for i, j, k in P)
    out = np.zeros((len(F), size+1, F.shape[2]), dtype=object)
    for i, row in enumerate(F):
        cols = min(size+1-i, len(row))
        out[i, i:i+cols, :] = row[:cols]
        if np.any(row[cols:]):
            raise ValueError("unexpected degree")
    return change(change(change(out, 0, UNIT), 1, pars), 2, UNIT)


def count(arr, name):
    if np.any(arr < 0) or not np.any(arr > 0):
        raise ValueError(name)
    return np.count_nonzero(arr)


def small_rotation():
    """The x >= 1/2 >= h >= z case after old agreement herds."""
    P, V, M, E = branches(2, True)
    K, S, A = V[1], V[2], V[3]
    B = M[3] + M[4] - M[1] + Q(h-x)/4
    yield 'A-S', A-S
    yield 'K-A', K-A
    yield 'B', B

    def old(i):
        # 32 h^2 W_i z(z-V_i), where W_i=P_i(3-V_i/h)^2/32.
        W = P[i]*(9*h*h) - M[i]*(6*h) + E[i]
        WV = M[i]*(9*h*h) - E[i]*(6*h) + E[i]*V[i]
        return Quad(W, -WV)

    first = Quad(P[3], -M[3]*2, E[3])*(8*h*h) + Quad(B=B*(32*h*h)) - old(2)
    last = first - old(1)
    yield 'start', first.bil(A, A)
    yield 'first mixed', first.bil(A, K)
    yield 'knot', first.bil(K, K)
    yield 'last mixed', last.bil(K, Q(h))
    yield 'end', last.bil(Q(h), Q(h))


def small_substitute(poly):
    """Put D=8-tx(2+x), h=[2(4-2x)+D H]/[2D(1+H)]."""
    coeff = tensor(poly)
    numerator = [(0, 0, 0, 8), (1, 0, 0, -4), (0, 1, 0, 8),
                 (1, 1, 1, -2), (2, 1, 1, -1)]
    denominator = [(0, j, 0, 16) for j in (0, 1)] + [
        (i, j, 1, v) for i, v in ((1, -4), (2, -2)) for j in (0, 1)]

    def mul(arr, items):
        nx, nh, nt = arr.shape
        out = np.zeros((nx+2, nh+1, nt+1), dtype=object)
        for i, j, k, v in items:
            out[i:i+nx, j:j+nh, k:k+nt] += v*arr
        return out

    # After stage j the accumulator is the degree-j truncation times denominator^j.
    accum = coeff[:, 0:1, :]
    for j in range(1, coeff.shape[1]):
        term = coeff[:, j:j+1, :]
        for _ in range(j):
            term = mul(term, numerator)
        accum = mul(accum, denominator) + term
    return change(change(accum, 0, (1, 2, 2, 2)), 2, UNIT)


def run():
    # Use x for n, t for T in the positive-sign derivative check.
    A, D = 1-x, 2-t*x*(1+x)
    H = D*(D-A)*(D-3*A) + A*t*(1+2*x)*(D**2-A**2)
    derivative = 2*D**2*(8*x+t) - 8*H
    lower = (1+x)*(6*x**3 + 3*x**2 - 14*x + 8)
    n = count(change(change(tensor(derivative), 0, UNIT), 2, UNIT), "derivative")
    n += count(change(tensor(lower), 0, UNIT), "lower")
    nstruct = nspline = 0
    for chart in ('hi1', 'hi2', 'lo1', 'lo2', 'herd1', 'herd2'):
        args = (int(chart[-1]), 'herd' in chart)
        for name, q in structural(*args):
            n += count(substitute(q.P, chart), f"{chart} {name}")
            nstruct += 1
        for name, q in spline(*args):
            n += count(substitute(q.P, chart), f"{chart} {name}")
            nspline += 1
    if (nstruct, nspline) != (41, 105):
        raise ValueError("incomplete proof")
    small = [count(small_substitute(q.P), name) for name, q in small_rotation()]
    if len(small) != 8:
        raise ValueError("incomplete small rotation")
    print(f"[PASS] Strongest second: 2 scalar, {nstruct} structural, {nspline} quadratic checks, "
          f"{n:,} positive coefficients, no negatives")
    print(f"[PASS] Small rotation: {len(small)} checks, {sum(small):,} positive coefficients, no negatives")


if __name__ == '__main__':
    try:
        run()
    except Exception as exc:
        sys.exit(f"[FAIL] {type(exc).__name__} {exc}")
