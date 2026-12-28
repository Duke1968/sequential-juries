"""Exact scalar checks for fourth.md. No interval subdivision or profile scans."""
from fractions import Fraction as Q
from itertools import product
import sys

LOW, HIGH = Q(10,17), Q(14,17)
RANGE = LOW, HIGH
TIMES = Q(0), Q(1,4)
HALF = Q(1,2)
ONE = Q(1)
ZERO = Q(0)


def positive(v):
    return max(ZERO,v)


def tangent(c,i):
    return positive(c*c+(1-2*c)*i)


def correction(v):
    return v*(4-v*v)/4


def require(margin, target, *point):
    if not isinstance(margin,Q) or margin <= Q(target):
        raise ArithmeticError((point,margin,target))


def scalar():
    # Common bounds. For lambda=0, monotonicity of (b-i)^2/[b(b^2-q^2)]
    # uses 2i>1>=b and the factorization in the proof.
    assert HALF < LOW and HIGH < ONE
    assert Q(3,4)+17*LOW/8 == 2 and Q(3,4)+17*HIGH/8 == Q(5,2)
    r2 = Q(28,85)**2
    assert HIGH/Q(5,2) == Q(28,85)
    assert Q(3,16)-Q('.16')/4 > Q('.145') > Q('.118')
    # Compare the linear coefficients after dropping a positive quadratic.
    assert Q(7,64)+(1+Q(9,16))/32 < Q('.16')
    assert (1-9*r2/16)**2/4 > Q('.211')
    assert (1-9*r2/16)/4 > Q('.229')
    assert (1+3*HIGH**2/2)/16 < Q('.13')
    assert Q(3,4)/(2+Q(1,16)) > Q('.36')
    assert 1+Q('.64')**2+Q('.64')**4 < Q('1.58')
    # correction(v) increases through v=1.
    assert correction(HALF) > Q('.46')
    assert correction(HALF+LOW/4) > HALF
    assert correction(HALF+3*LOW/8) > HALF
    assert correction(HALF+LOW*(Q(1,4)-Q('.8')/8)) > Q('.47')
    assert HALF+HIGH/4+Q('.1')/4 < ONE


def third():
    count = 0
    for q,t in product(RANGE,TIMES):
        i = Q(1,8)+15*q/16+t/2
        assert i>q and 2*i>=1+q*q
        left = (Q('.1875')-Q('.13')*t)*(1-q*q/4)
        right = tangent(Q('.68'),i)*positive(1-i+23*q/32)
        require(left-right,'.007','third one',q,t)
        count += 1
    for q in RANGE:
        i = Q(3,8)+11*q/16
        r = (1+i)/2
        assert q<i<r<1
        assert 1-r+5*q/8 <= Q('.545')
        base = Q('.211')*(1-9*q*q/16)
        def L(H):
            return base+Q('.145')*(H*H-q*q)
        for H in (i,ONE):
            v = (i+H)/2
            assert tangent(Q('.85'),v)>0
            extra = 1-i+5*q/8 if H==i else Q('.545')
            bound = (H-i)*(H-i+Q(23,32))+tangent(Q('.85'),v)*extra
            require(L(H)-bound,'.002','third H first',q,H)
            count += 1
        first = tangent(Q('.8'),i)*(1-i+Q(23,32))
        require(base-first,'.007','third unit first, H copies',q)
        require(L(r)-first-Q('.545')*tangent(Q('.85'),r),'.007','third unit first, H active',q)
        count += 2
    return count


def fourth():
    count = 0
    for q in RANGE:
        left = Q('.229')*(1-q*q)+Q('.145')*((q+Q(2,17))**2-q*q)
        unanimous = Q('1.58')*(Q(5,8)-5*q/8)**2
        other = Q(7,8)*(Q(5,8)-11*q/16)
        assert other>unanimous
        require(left-unanimous/4-3*other/4,'.0009','fourth both',q)
        count += 1
    margins = [(ZERO,('.011','.030','.031','.048')),
               (Q('.8'),('.006','.025','.016','.032'))]
    for r,targets in margins:
        p = HALF-r*LOW/4
        for (q,t),target in zip(product(RANGE,TIMES),targets):
            left = (Q('.1875')-Q('.16')*t)*(1-q*q)
            if r==0:
                left += Q('.118')*Q('.36')*q*q
            j = Q(1,8)+7*q/8+t/2
            s = Q(1,8)+(15+r)*q/16+Q('.42')*t
            e = Q(1,8)+17*q/16+Q('.46')*t
            assert min(j,s,e)>q and 2*e>=2*s>=1+q*q
            U = tangent(Q('.64'),j)*positive(1-j)
            S = tangent(Q('.68')+Q('.03')*r,s)*positive(1-s+5*q/8)
            E = tangent(Q('.75'),e)*positive(1-e+5*q/8)
            right = U/4+p*max(U,S,E)+(Q(3,4)-p)*max(U,E)
            require(left-right,target,'fourth one',r,q,t)
            count += 1
    return count


if __name__=='__main__':
    try:
        if not __debug__:
            raise RuntimeError('enable assertions')
        scalar()
        a,b = third(),fourth()
        assert (a,b)==(12,10)
        print('[PASS] fourth-ability theorem, scalar estimates,',a,'third-place and',b,'fourth-place corners')
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
