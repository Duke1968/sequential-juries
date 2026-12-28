"""Diagnostic checks for the strongest-voter insertion theorem. Python 3 and SymPy."""
from fractions import Fraction as F
from itertools import permutations
from random import Random
from collections import defaultdict
import sys
import sympy as sp


def check_identities():
    x, y, r, s, w, m = sp.symbols("x y r s w m")
    def check(expr, label):
        if sp.cancel(expr) != 0:
            raise AssertionError(label)
    def D(r, h):
        return 2 + r*(h-r)
    def p(r, h):
        return (h+r)*D(r, h)/(4*h)
    def K(r, h):
        return (h+r)/D(r,h)
    def q(r, h):
        return (h+r)**2/(4*h)
    def P(x,y):
        return p(r,x)*p(K(r,x),y)
    def U(x,y):
        return p(r,x)*q(K(r,x),y)
    def J(r):
        return ((x*x+y*y)*(2-r*r)+2*x*y*(1-r*r)
                -(x+y)*r*(2-r*r-x*y)-2*r*r)
    L = (16-2*(x*x+y*y)-12*r*r+2*r**4 + r*(x+y)*(8-3*r*r-x*y)
         +r*r*(x*x+4*x*y+y*y))
    c = (x-y)*(1-r**2)**2/(16*x*y)
    check(P(x,y)-P(y,x)-c*(2*(x+y)+r*(x-r)*(y-r))*L/(D(r,x)*D(r,y))**2, "P")
    check(U(x,y)-U(y,x)-c*J(r)/(D(r,x)*D(r,y)), "U")
    check(J(r)-((x*(x-r)+y*(y-r))*(2-r*r)+2*(1-r*r)*(x*y-r*r)
                +r*(x*y*(x+y)-2*r**3)), "J positive input")
    check(J(-s)-(x*x-y*y+2*(y*y-s*s)+(1-s*s)*(x+y)**2
                 +s*(x+y)*(2-s*s-x*y)), "J negative input")
    check((1+s)*(1+(1+s)**2)-8*s-(2*(1-s)**2+s*s+s**3), "lower bound")
    check(sp.diff(q(r,x)-U(y,x),x)-(1-r**2/x**2-p(r,y)*(1-K(r,y)**2/x**2))/4,
          "copy derivative")
    check(sp.diff(8*(q(r,x)-U(y,x))-(x-y)**2/x,x)
          -(1-2*p(r,y)+(y*y-2*r*r+2*p(r,y)*K(r,y)**2)/x**2), "copy margin")
    a, b, h = p(s,w), q(s,w), K(s,w)
    check(a*h-b, "posterior")
    check(b-s-(w-s)**2/(4*w), "unanimity increment")
    check(a-sp.diff(b,s)-s*(w*w-s*s)/(4*w), "tail derivative")
    check(2*m*sp.diff(a,s)+a*sp.diff(h,s)-a
          -((2*m-h)*sp.diff(a,s)-s*(w*w-s*s)/(4*w)), "tail induction")
    for f, v, z in [(a, (w+s**3)/(2*w), (2+w*w-3*s*s)/(4*w)),
                    (b, (w*w-s*s)/(4*w), (w+s)/(2*w))]:
        check(f-s*sp.diff(f,s)-v, "mass derivative")
        check(sp.diff(f,s)-z, "moment derivative")
    print("[PASS] symbolic pair, copying, transport and derivative identities", flush=True)


def children(A,B,h):
    # A and B are the two joint masses. Integrate the two signal densities.
    u = max(F(-1), min(F(1), (B-A)/(h*(A+B))))
    p = (1-u)/2
    v = h*(1-u*u)/4
    if u < 1:
        yield 1, A*(p+v), B*(p-v)
    if u > -1:
        yield 0, A*(1-p-v), B*(1-p+v)


def outcomes(order, threshold):
    def visit(i, plus, A, B):
        if plus == threshold or i-plus == threshold:
            yield i, A+B, (A if plus == threshold else B)
            return
        for yes, a, b in children(A, B, order[i]):
            yield from visit(i+1, plus+yes, a, b)
    yield from visit(0,0,F(1,2),F(1,2))


def accuracy(order):
    return sum(z for _,_,z in outcomes(order, len(order)//2+1))


def last_exchange(w, s):
    """Return the number of weaker votes before the short proof's insertion."""
    k = len(w)//2
    indices = set()
    def visit(i, plus, A, B):
        if max(plus,i-plus) > k or i == len(w):
            return
        if i >= s:
            assert max(plus,i-plus) == k
            signed = (A-B if plus < k else B-A)/(A+B)
            if signed < w[i]:
                indices.add(i)
        for yes, a, b in children(A,B,w[i]):
            visit(i+1,plus+yes,a,b)
    visit(0,0,F(1,2),F(1,2))
    assert indices, "no eligible exchange"
    return max(indices)


def check_word(w, M):
    k = len(w)//2
    law = defaultdict(F)
    for t, p, _ in outcomes(w, k):
        law[t] += p
    assert sum(law.values()) == 1
    s = max(law)
    rho = {t:accuracy(w[:t]+(M,)+w[t:]) for t in range(k, 2*k+1)}
    alpha, loss = (M-max(w))**2/(32*M), M/4
    d = alpha/(alpha+loss)
    for t in range(k, 2*k):
        later = sum(p for j,p in law.items() if j>t)
        for j in range(t+1, 2*k+1):
            assert rho[t]-rho[j] >= alpha*law[t]-loss*later, ("insertion bound",t,j)
        if t >= s:
            assert rho[t] >= rho[t+1]+alpha*law[t], ("ordered tail",t)
    assert rho[s] > max(v for t,v in rho.items() if t>s), "strict exclusion"
    assert rho[last_exchange(w,s)] > rho[2*k], "short proof's insertion"
    assert max(rho.values())-rho[2*k] >= loss*d**k/(1-d**k), "profile bound"
    return s


def sample():
    rng=Random(34177)
    for data, denom, exhaustive in [
        ((1,2,3),4,True), ((2,3,8,12,16),20,True), ((18,19,20,21,22),23,True),
        ((1,2,3,8,11,14,20),24,True), ((88,89,90,91,92,93,94),95,False),
        ((1,3,4,5,7,9,11,19,24),30,False), ((1,2,4,8,16,32,64,128,256,512,1024),2048,False)
    ]:
        a=tuple(F(x,denom) for x in data)
        words=permutations(a[:-1]) if exhaustive else (
            tuple(rng.sample(a[:-1],len(a)-1)) for _ in range({7:25,9:9,11:4}[len(a)]))
        times=set()
        for count, w in enumerate(words,1):
            try:
                times.add(check_word(w,a[-1]))
            except AssertionError as err:
                raise AssertionError((err.args, w, a[-1])) from None
        print(f"[PASS] n={len(a)} denominator={denom} exact words={count} latest times={sorted(times)}",
              flush=True)
    w=tuple(F(x,20) for x in (8,2,12,3))
    v=[accuracy(w[:t]+(F(4,5),)+w[t:]) for t in (2,3,4)]
    assert v==[F(289,400),F(32163,46000),F(32163,46000)] and v[0]-v[2]==F(67,2875)
    print("[PASS] reachable last-pair tie and strict improvement 67/2875")
    w=tuple(F(x,1000) for x in (400,201,600,150))
    r=sum(p for t,p,_ in outcomes(w,2) if t>2)
    assert r == F(9599,4020000) < F(1,129)
    M=F(4,5)
    assert accuracy(w[:2]+(M,)+w[2:]) > accuracy(w[:3]+(M,)+w[3:])
    print("[PASS] strict exclusion of a descending penultimate order")
    w=tuple(F(x,200) for x in (100,84,12,30,28,77,10))
    diff=accuracy(w)-accuracy((w[1],w[0])+w[2:])
    assert F(1631112,10**10) < diff < F(1631113,10**10)
    print("[PASS] seven-voter counterexample to unconditional opening swap")


if __name__=="__main__":
    try:
        if not __debug__:
            raise ValueError("Please enable assertions")
        check_identities()
        sample()
    except Exception as err:
        print("[FAIL]",type(err).__name__,str(err)[:350])
        sys.exit(1)
