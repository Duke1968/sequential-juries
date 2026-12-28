"""Exact rational enclosures for the three small-q comparisons in README.md."""
from fractions import Fraction as F
from functools import lru_cache
import sys

ZERO = F(0)
ONE = F(1)
HALF = F(1, 2)
TOP = F(4, 3)


@lru_cache(None)
def limit(C,t):
    return min(HALF, 2*C/5, F(2,7) + t/9 + (C-1)/2)


@lru_cache(None)
def D(z,b,t):
    return 2+t*z*(b-z)


def K(z,b,t):
    return (b+z)/D(z,b,t)


def P(z,b,t):
    return (b+z)*D(z,b,t)/(4*b)


def residual(zlo,zhi,blo,t,H,lam):
    low = K(-zhi,blo,t) / H
    if low >= 1:
        return ZERO
    phi = ((2-lam)/4 if low < HALF else low*(1-low)*(2-lam*(1+low)))
    return (D(-zlo,blo,t)/2)**2 * phi


def verify(branch,box):
    (Cl,Ch),(tl,th),(ul,uh) = box
    H = limit(Ch,th)
    lam = F(3,4)**(4-int(branch == 2))
    M = (3-th)**2/64 if branch == 2 else (3-th)/16
    if branch == 0:
        return M > residual(HALF,HALF,Cl,tl,H,lam)
    rev = (Cl-1)*(Cl*(3-Cl)-1-3*uh*uh)/(4*H*H)
    A = residual(K(ul,Cl,th),K(uh,Ch,tl),ONE,tl,H,lam)
    B = residual(K(-uh,Cl,tl),K(-ul,Ch,th),ONE,tl,H,lam)
    p = P(uh,Cl,th) if A >= B else P(ul,Ch,tl)
    return M+rev > Ch*(p*A+(1-p)*B)


def certify(branch):
    tail = F(1,4) if branch == 2 else ZERO
    stack = [(((ONE, TOP), (ZERO, ONE), (ZERO, tail)),0)]
    leaves = depth = 0
    while stack:
        box,level = stack.pop()
        (Cl,Ch),(tl,th),(ul,uh) = box
        th = min(th,1/(Cl*Cl))
        uh = min(uh,limit(Ch,th)/2)
        if th < tl or uh < ul:
            continue
        box = ((Cl,Ch),(tl,th),(ul,uh))
        if verify(branch,box):
            leaves += 1
            depth = max(level,depth)
            continue
        if level >= 48 or leaves > 100000:
            sys.exit(f'[FAIL] unresolved branch {branch} at {box}')
        j = max(range(3), key=lambda j: (box[j][1]-box[j][0])*(4,1,3)[j])
        a,b = box[j]
        mid = (a+b)/2
        for cut in ((mid,b),(a,mid)):
            stack.append((box[:j]+(cut,)+box[j+1:],level+1))
    print('[PASS]', ('unit then strongest','strongest first','strongest second after weak')[branch], leaves, 'boxes depth', depth,flush=True)


if __name__ == '__main__':
    for i in range(3):
        certify(i)
