"""Global rational coefficient bounds for the tied history. No subdivision."""
from fractions import Fraction as Q
from sympy import Poly, QQ, symbols

h, j, t = symbols("h j t")  # 1-r, 1-x, theta
assert __debug__


def P(a):
    return Poly(a, h, j, t, domain=QQ)


def components(a, b):
    """Return numerator and denominator for x times N0, P+, Q+, Z+, P-, Q-, Z-."""
    v, T = P(1-h), P(t)
    D1, D2 = 2+T*v*(a-v), 2-T*v*(a+v)
    J = D1*D2
    yield a*((b-v)**2*J+(a*a-v*v)*(1-T*v*v)**2), 4*J
    for D, U in [(D1, a+v), (D2, a-v)]:
        E = b*D-U
        F = 2*D**2-T*U*(b*D+U)
        yield U*E*F, 16*D**2
        yield U*E**2, 16*D
        yield U*E**3, 16*F


def fractions():
    x = P(1-j)
    for (A, B), (C, D) in zip(components(x, P(1)), components(P(1), x)):
        yield (A*D-C*B).exquo(P(j)), B*D*x


def terms(p):
    return [(m, Q(a)) for m, a in p.terms() if a]


def series(p, q):
    lower = sum(a/15**sum(m) for m, a in terms(q) if sum(m) == 0 or a < 0)
    assert lower > 0
    c, out = q.coeff_monomial(1), P(0)
    for i in range(3):
        z = Poly.from_dict({m: a/c for m, a in p.terms() if sum(m) == i}, h, j, t, domain=QQ)
        p -= z*q
        out += z
    assert all(sum(m) > 2 for m, a in terms(p))
    return out, p, lower


def upper(p):
    """Return coefficients of an affine upper bound in 1,h,t where j <= h."""
    S = [Q(0)]*3
    for (a, b, c), v in terms(p):
        n = a+b+c
        if n == 0:
            S[0] += v
        elif v > 0 or (n == 1 and not b):
            S[1 if a+b else 2] += v/15**(n-1)
    return S


def check_tie():
    data = [series(p, q) for p, q in fractions()]

    def check(weight, bound, slopes=(0, 0)):
        y = upper(sum((a*w for (a, b, c), w in zip(data, weight)), P(0)))
        for (a, b, c), w in zip(data, weight):
            part = upper(b*w)
            assert part[0] == 0 and min(part) >= 0
            for i in (1, 2):
                y[i] += part[i]/c
        maximum = y[0]+sum(max(Q(0), v-k)/15 for v, k in zip(y[1:], slopes))
        assert isinstance(maximum, Q) and maximum < bound

    check([1, 0, 0, 0, 0, 0, 0], Q('-.089'))
    check([0, 1, 0, 0, 0, 0, 0], Q('.78'))
    check([0, -1, 0, 0, 0, 0, 0], Q('-.64'))
    for s in [1, -1]:
        c = Q(s, 4)
        check([0, c, 0, 0, c, 0, 0], Q('.14') if s == 1 else 0)
        check([0, 0, 0, c, 0, 0, c], 0 if s == 1 else Q('.02'))
    w = Q('.976')
    check([1]+[w/4, Q(-1, 2), 1/(4*w)]*2, Q('.0435'), (Q('.116'), Q('-.1')))


def scalar():
    # R at the upper envelope. Concave cleared difference on 14/15 <= X <= 1.
    X = 1-t
    A = 13*(2+X)*(6+X)*(Q('.28')+Q('.49')*t)
    B = (2-X)*(6-X)*(13+2*X)*(1+Q('.27')*Q('.064'))
    p = Poly(A-B, t)
    assert min(p.eval(0), p.eval(Q(1, 15))) > 0
    assert max(p.diff().diff().eval(i) for i in (0, Q(1, 15))) < 0
    # Q* minus the competing upper bound, after clearing denominators.
    v = Q('.064')-t
    J = Q('.875')+Q('.435')*v
    d = 1-Q(25, 24)*v
    left = (1-J)*(6+2*J)*(1-v*J**2)**2*d/16
    right = Q('.28')*(Q('.0435')*d+Q('.116')*(d-Q(14, 15))-Q('.1')*v*d)*(2+Q('.153')*v)**2
    p = Poly(left-right, t)
    assert all(p.nth(i) > Q(k) for i, k in enumerate(['.00058', '.010', '.46']))
    assert sum(max(0, -p.nth(i)) for i in range(3, p.degree()+1)) < Q('.47')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('[FAIL] Assertions disabled')
    check_tie()
    scalar()
    print('[PASS] descending suffix at 5/2, seven rational differences and two univariate bounds')
