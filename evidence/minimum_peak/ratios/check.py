"""Arithmetic checks for last_four.md and penultimate.md."""
from fractions import Fraction as F
from itertools import product
from math import prod

def check(test):
    if not test:
        raise ArithmeticError("inconsistent bound")

def bound(k, b):
    a,c,d = (1-b)/2, (1-3*b/4)/2, (1-b/2)/2
    J = lambda x:x*(b-x)/(2*b)
    R = lambda x:(b-x)*(5*b-3*x)/(8*b)
    L = lambda x:(b-x)**2/(2*b)
    U,V,W,Y = J(a)*9*b/8, J(a)*b/8, c*L(c), d*R(d)+J(d)*b/4
    cap = F(1,2)+b*b/8-b
    for j in range(1,k+1):
        n=k+1-j
        total=0
        for prefix in product([1,-1],repeat=n):
            i=prefix.count(prefix[-1])
            l=n-i
            cost=(U if i==k else V if i==k-1 else W if l==k-2 else Y if l==k-1 else 0)
            if i<k-1 and l<k-2:check(i+2<k+1 and l+3<k+1)
            total+=cost*2**(j-1)
        check(total<cap)
    worst=max(2*(U+(k-1)*(V+W)+Y),4*(V+W))
    check(worst<cap)
    if k==4:check((U,V,W,Y,worst,cap)==(F(9,392),F(1,392),F(475,150528),F(143,25088),F(2297,25088),F(37,392)))
    if k==7:check((U,V,W,Y,worst,cap)==(F(21,1024),F(7,3072),F(539,245760),F(133,40960),F(259,2560),F(121,1152)))
    print(f"[PASS] n={2*k+1} B/M<={b} loss budget {worst} < {cap}")

def penultimate():
    b=F(3,5)
    kap=F(33,50)
    weights=[F(1,2),F(1,4),F(1,8),F(1,8)]
    check(all(kap**i*b/4<w for i,w in enumerate(weights)))
    check(F(1,2)+b*b/8*sum(kap**i for i in range(4))>b)
    check(kap*16/31>F(34,100))
    for d,expected in [(F(1,2),F(5083,48600)),(F(3,5),F(1,135))]:
        check(4*d+d**3-4*d*d-1-(F(7,3)-34*d/25)*(20*d/9-1)**2==expected>0)
    print("[PASS] penultimate moment and endpoint bounds")

try:
    penultimate()
    for k in range(4,8):bound(k,F(3,7) if k==4 else F(5,12))
except ArithmeticError as exc:
    print("[FAIL]",exc)
    raise SystemExit(1)

