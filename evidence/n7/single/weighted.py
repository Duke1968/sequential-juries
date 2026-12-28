"""Exact coefficient certificates for the stopped six-list ending.
Run with Python 3 and SymPy. Every polynomial uses integer coefficients.
"""
from collections import defaultdict
from fractions import Fraction as F
from math import comb, lcm

from sympy import Poly, symbols

Y, R, T = symbols('y r t')


def poly(expr):
    return Poly(expr, Y, R, T, domain='ZZ')


y, r, t, one = map(poly, (Y, R, T, 1))


def check(p, lower, b):
    """Test p for 0<=y<=1, 0<=t<=64/169 and lower/(1-b*t)<=r<=1."""
    ny, nr, nt = p.degree_list()
    # At t=64Z/[169(1+Z)], use A/B=lower/(1-b*t).
    # r=(A+B*X)/(B*(1+X)) and y=W/(1+W).
    scale = lcm(lower.denominator, (1-b*F(64,169)).denominator)
    a, d, e = int(lower*scale), scale, int((1-b*F(64,169))*scale)
    assert 0 < a < e <= d
    # First homogenize in y.
    data = defaultdict(int)
    for (i,j,k), val in p.terms():
        for h in range(i,ny+1):
            data[h,j,k] += int(val)*comb(ny-i,h-i)
    # The X^m coefficient of r^j times [B(1+X)]^nr at a fixed t
    # is the sum of choose(j,l) choose(nr-j,m-l) A^(j-l) B^(nr-j+l).
    middle = defaultdict(int)
    for (h,j,k), val in data.items():
        for m in range(nr+1):
            for l in range(max(0,m+j-nr),min(j,m)+1):
                middle[h,m,j-l,k] += val*comb(j,l)*comb(nr-j,m-l)
    # A=a(1+Z), B=d+eZ. Include the denominator [169(1+Z)]^nt.
    out = defaultdict(int)
    for (h,m,f,k), val in middle.items():
        core = val*a**f*64**k*169**(nt-k)
        for u in range(nr-f+1):
            term = core*comb(nr-f,u)*d**(nr-f-u)*e**u
            for v in range(nt-k+f+1):
                out[h,m,k+u+v] += term*comb(nt-k+f,v)
    assert len(out) == (ny+1)*(nr+1)*(nt+nr+1)
    assert min(out.values()) >= 0
    return len(out)


def bracket(x, v):
    return ((1+x*x)*(2-t*v*v)+2*x*(1-t*v*v)
            -(1+x)*v*(2-t*(v*v+x))-2*v*v)


def active(num, den):
    x = r+(1-r)*y
    plus = (2+t*r*(1-r))*(2+t*r*(x-r))
    minus = (2-t*r*(1+r))*(2-t*r*(x+r))
    return ((1-t*r*r)**2*((den+num)*bracket(x,r)*minus
                            +den*bracket(x,-r)*plus)
            -4*den*(x-r*r)*plus*minus)


def clipped(num, den):
    j = y
    x = r+(1-r)*j
    d = 2+t*r*(x-r)
    minus = (2-t*r*(1+r))*(2-t*r*(x+r))
    h = 2-j+t*r*j
    return (den*(1-j)*(1-t*r*r)**2*bracket(x,-r)*d
            +4*num*(1-j)*(x-r*r)*d*minus
            -(den+num)*(x+r)*h**2*(1-r)*minus)


def decreasing():
    j = y*(1-t*r)
    x = r+(1-r)*j
    d = 2+t*r*(x-r)
    u = t*(x-2*r)
    h = 2-j+t*r*j
    return (8*r*(1-j)*d**2+((1-r)*h**2+2*(x+r)*h*(u-1))*d
            -(x+r)*h**2*(1-r)*u)


def half(p):
    degree = p.degree(Y)
    data = {m:int(c)*2**(degree-m[0]) for m,c in p.terms()}
    return Poly.from_dict(data, Y, R, T, domain='ZZ')


def verify():
    test = [('monotone',half(decreasing()),F(3,8),F(0))]
    for name,lower,b,num,den in [('B',F(7,16),F(57,64),1,2),
                                  ('E',F(9,16),F(17,32),1,10),
                                  ('D',F(13,16),F(0),0,1)]:
        test += [(name+' active',active(num,den),lower,b),
                 (name+' clipped',half(clipped(num,den)),lower,b)]
    counts = []
    for name,p,lower,b in test:
        try:
            counts.append(check(p, lower, b))
        except AssertionError:
            raise SystemExit('[FAIL] weighted V4 ' + name)
    assert counts == [850,936,825,936,825,560,825]
    print('[PASS] weighted V4 coefficients', counts, 'total', sum(counts))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('[FAIL] assertions required')
    verify()
