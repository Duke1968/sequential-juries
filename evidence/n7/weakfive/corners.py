"""Exact scalar checks for wedge.md. No profile or interval search."""
from fractions import Fraction as Q
import sys

LOW, HIGH = Q(12,17), Q(16,17)


def gain(v, voters):
    """Exact unstopped gain at zero scale by direct posterior recursion."""
    if not voters:
        return Q(0)
    b, *later = voters
    if b <= v:
        return gain(v, later)
    u, w = (b+v)/2, (b-v)/2
    return w*w/b + (u*gain(u, later)+w*gain(w, later))/b


def tangent(x, centre):
    return centre*(1-centre)+(1-2*centre)*(x-centre)


def common():
    for n, bound in [(3, Q(7,8)), (4, Q(6,5))]:
        z = Q(3,4)**(n-1)
        # s[2-z(1+s)] increases through s=1.
        assert 2-3*z > 0 and 2-2*z <= bound
    assert Q(6,5)/16 == Q('.075') < Q('.118') < (3-Q(1,4))**2/64
    assert HIGH/(Q(1,2)+17*HIGH/8) == Q(32,85)
    assert (1-9*Q(32,85)**2/16)**2/4 > Q('.211')


def third():
    # Twice the maximum unweighted gain with 3-i observations left.
    lam = [1-Q(3,4)**(2-i)/2 for i in range(3)] + [Q(0)]
    assert lam == [Q(23,32), Q(5,8), Q(1,2), Q(0)]
    margins = []
    for j in range(4):
        for h in (Q(4,5) if j else LOW, HIGH):
            C = Q(1,2)+17*h/8
            a = (C-3*h/4)/2
            assert a == Q(1,4)+11*h/16 and (1+a)/2 >= h
            assert (C-Q(1,2)-h/4)/2 == 15*h/16
            s, prior = a, Q(0)
            for i in range(j):
                d = h-s
                assert d >= 0
                prior += d*(d+lam[i])
                s = (s+h)/2
            factor = 1-s+lam[j]*h
            if j:
                centre, tol = Q(4,5), Q('.012')
                assert 1-Q(5,16)/2**j > lam[j]
            else:
                centre, tol = Q(25,34), Q('.00004')
                assert factor == Q(3,4)+h/32 <= Q('.78')
                factor = Q('.78')
            upper = prior + tangent(s,centre)*factor
            direct = 4*a*gain(a,[h]*j+[Q(1)]+[h]*(3-j))
            assert direct <= prior+s*(1-s)*(1-s+lam[j]*h) <= upper
            margin = Q('.211')*(1-9*h*h/16)-upper
            assert margin > tol, (j,h,margin)
            margins.append(margin)
    assert min(margins) == Q(13,289000)
    return len(margins)


def trailer(v, voters):
    """Zero-scale gains on a 3-1 history when posterior favors the trailer."""
    if not voters or v >= voters[0]:
        return Q(0)
    b, *later = voters
    u = (b+v)/2
    return (b-v)**2/(4*b) + u/b*trailer(u,later)


def fourth():
    ratio = Q(32,85)**2
    assert (1-9*ratio/16)/4 > Q('.229')
    assert 4*Q('.69')*(3*LOW/4)*(2+3*LOW/4) > 2
    assert Q(1,2)/(2*(2-Q(3,16))) < Q('.2')
    assert (LOW/2)*(4-1)/4 > Q('.05')
    assert Q('.55')/(2-3*ratio/4) < Q('.31')
    assert (1+Q('.31')/Q('.9'))*(1+ratio/8)/2 < Q('.72')
    margins = []
    # At r=.9 use the larger of the two admissible split weights.
    for h in (LOW,HIGH):
        C = Q(1,2)+17*h/8
        e = (C-h/2)/2
        E = max(0,tangent(e,Q(14,17)))*(1-e+5*h/8)
        assert e > h and 4*e*gain(e,[Q(1),h,h]) <= E
        for r in (Q(0),Q('.9'),Q(1)):
            ell = r*h
            L = Q('.229')*(1-h*h)+Q('.118')*(h*h-ell*ell)
            j = (C-(3*h/4+ell/8))/2
            s = (C-(3*h/4-ell/8))/2
            assert Q('.69') < j <= s < 1 and s <= e
            J = j*(1-j)**2+2*max(0,h-(1+j)/2)**2
            V = Q(7,8)*(1-s)
            assert 4*j*trailer(j,[Q(1),h,h]) <= J
            assert 4*s*gain(s,[Q(1)]*3) <= V
            q = (1-ell/(2*h))/2
            if r > Q('.9'):
                q *= Q('.72')
            R = max(w for b in (E,J) for w in (b,(1-q)*b+q*V))
            margin = L-R
            assert margin > Q('.0004'), (h,r,margin)
            margins.append(margin)
    assert min(margins) == Q(32679,78608000)
    return len(margins)


if __name__ == '__main__':
    try:
        if not __debug__:
            raise RuntimeError("enable assertions")
        common()
        n, m = third(), fourth()
        print('[PASS]', n, 'third-position and', m, 'fourth-position corners, exact rational gains')
    except Exception as exc:
        print('[FAIL]', type(exc).__name__, exc)
        sys.exit(1)
