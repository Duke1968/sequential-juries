"""Exact global signs for the active middle exchange through six voters."""
from fractions import Fraction as Q
from math import prod
from sympy import Poly, ZZ, cancel, symbols
import sys


def positive(f, bounds):
    args = [x for x, a, b, d in bounds]
    p = Poly(f, *args, domain=ZZ)
    degrees = p.degree_list()
    bases = []
    for (x, a, b, d), n in zip(bounds, degrees):
        X = Poly(x, *args, domain=ZZ)
        bases.append([(a+b*X)**i*(d+d*X)**(n-i) for i in range(n+1)])
    q = sum(int(c)*prod(b[i] for b, i in zip(bases, m)) for m, c in p.terms())
    assert len(q.coeffs()) == prod(n+1 for n in degrees) and min(q.coeffs()) > 0
    return len(q.coeffs())


def verify():
    v, w, y, h = symbols("v w y h")
    bounds = ((v,0,1,2),(h,0,1,1),(y,11,20,20))
    lo = 16*(1+v)/33
    A = (2+w+v)/4
    pa = (1+v)*(1+lo/w)/4
    gamma = 2*(1-y)
    counts = []
    for t in (Q(0),Q(1,4)):
        T = t*y*y
        ma = Q(1,4)-(1+y*y)*t/2
        L = ((1-2*t)/(8*w)-pa*gamma*ma/((1+w)*A))*(5*A*A/16)*(1-y*A/2)
        M = (Q('.27')*(w-v)*(Q('.5')+Q('.21')*T)
             +4*v/(1+w)*Q(25,96)*(1-(w-v)/2)*(Q('.5')-Q('.79')*t))/(8*w*y)
        for e in (0,1):
            gap = Q('.06')*(1-Q('1.5')*T) - 5*t/(256*y*(1+w)) - M - e*L
            num, den = cancel(gap).as_numer_denom()
            factor = cancel(den/(y*w*(1+w)))
            assert factor.is_Integer and factor > 0
            counts.append(positive(33**4*num.subs(w,lo+(1-lo)*h), bounds))
    assert counts == [18,100,36,150]
    print('[PASS] active middle exchange, coefficient counts',*counts)


if __name__ == '__main__':
    try:
        if not __debug__: raise RuntimeError("enable assertions")
        verify()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
