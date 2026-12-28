"""Independent checks for the two possible locations of the last high voter."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
import json
from math import comb, factorial
from pathlib import Path
import re
import sys

import sympy as sy
from sympy.polys.rings import ring


def domains():
    down6=set()
    up6=set()
    down5=set()
    up5=set()
    groups=[set() for _ in range(4)]
    for x,W,e in permutations(range(3)):
        if e>W:
            continue
        for y,z,H in permutations(range(3,6)):
            key=lambda a,b:"".join(map(str,(x,y,z,6,a,b,e)))
            (down6 if y>z else up6).add(key(W,H))
            (down5 if y>z else up5).add(key(H,W))
            if y<z:
                groups[2*int(x>W)+int(z<H)].add(key(H,W))
    assert all(len(g)==9 for g in (down6,up6,down5,up5))
    assert len(down6|up6|down5|up5)==36
    assert groups==[
        {"0356421","0456321","1356420","1456320"},
        {"0346521","1346520"},
        {"2356410","2456310"},
        {"2346510"}]
    # One representative per face and each open stratum of the sorting/mode cuts.
    def faces(*a):
        return sorted(set(a)|{(x+y)/2 for x,y in zip(a,a[1:])})
    modes=set()
    for x,D,b,rank in product(faces(F(0),F(1,4),F(1,2)),
                              faces(F(0),F(1,16),F(1,8),F(1,2)),
                              faces(F(1,8),F(7,8),F(1)),(1,2,3)):
        tests=set()
        if D>=F(1,8):
            tests.add(0)
        if D<=F(1,8) and x<=F(1,4):
            tests.add(rank)
        if x>=F(1,4):
            if D<=F(1,16) or (D<=F(1,8) and b>=F(7,8)):
                tests.add("sort")
            if F(1,16)<=D<=F(1,8) and b<=F(7,8):
                tests.add(4)
        assert tests
        modes |= tests
    assert modes=={"sort",0,1,2,3,4}
    for depth in range(5):
        step=F(1,2**(7+depth))
        assert F(1,2**(4+depth))==8*step
        assert F(1,16)/step==2**(3+depth)
    assert (F(1,2)+F(3,8))/2<F(1,2)
    assert (1-F(13,16))/2==F(3,32)>F(1,16)
    assert (1-F(3,4))/2==F(1,8)
    assert {tuple(a) for a in [(0,2,1,3,5,4),(5,2,1,3,4,0),(2,5,1,3,4,0),(2,1,5,3,4,0)]
            if sorted(a)!=list(range(6))}==set()


def moment():
    """Fresh denominator clearing and integer-scaled tensor Bernstein coefficients."""
    R,j,r,t=ring("j,r,t",sy.ZZ)
    def expectation(a,b):
        branches=[]
        for sign in (-1,1):
            v=sign*j
            D=2+t*v*(a-v)
            W=(a+v)**2
            L=D*D
            Q=(2*L-t*W)**2-t*t*b*b*W*L
            # Prior squared W/L plus conditional variance at the next vote.
            A=(W*Q+(b*b*L-W)*(L-t*W)**2).exquo(L)
            branches.append(((a+v)*D*A,4*a*Q))
        (m,p),(n,q)=branches
        return (m*q+n*p).exquo(4*a), (p*q).exquo(4*a)
    m,p=expectation(r,R.one)
    n,q=expectation(R.one,r)
    residual=64*(m*q-n*p).exquo(1-r*r)-p*q*(4-t*(2-t+(10-4*t)*j*j))
    assert all(i%2==0 and k%2==1 for i,k,l in residual)
    coeff={(i//2,(k-1)//2,l):int(a) for (i,k,l),a in residual.items()}
    # j^2 = X/4, r^2 = (1+3Y)/4, t=Z. Convert power basis on the three
    # independent unit axes. Multiply every control by n! times scale^n.
    for axis,(a,b,scale) in enumerate(((0,1,4),(1,3,4),(0,1,1))):
        n=max(k[axis] for k in coeff)
        matrix=[[scale**(n-k)*sum(comb(k,i)*a**(k-i)*b**i*
                 comb(m,i)*factorial(i)*factorial(n-i) for i in range(min(k,m)+1))
                 for m in range(n+1)] for k in range(n+1)]
        nxt={}
        for key,value in coeff.items():
            for u,weight in enumerate(matrix[key[axis]]):
                idx=key[:axis]+(u,)+key[axis+1:]
                nxt[idx]=nxt.get(idx,0)+value*weight
        coeff=nxt
    assert min(coeff.values())>=0
    assert sum(c>0 for c in coeff.values())==2250


def algebra():
    w,b,t,v,k,u,s,j,r,T,B=sy.symbols("w b t v k u s j r T B")
    D=lambda a,h:2+t*a*(h-a)
    P=lambda a,h:(a+h)*D(a,h)/(4*h)
    K=lambda a,h:(a+h)/D(a,h)
    U=lambda a:2*(1-t*a*a)/(D(a,1)*D(a,b))
    S=lambda a,y:(2-t*(b*b-b*(a+y)-a*y))/(D(a,b)*D(y,b))
    M=lambda h:w*w+(h*h-w*w)*(1-t*w*w)**2/((2-t*w*w)**2-t*t*h*h*w*w)
    eqs=[]
    def eq(lhs,rhs):
        eqs.append(lhs-rhs)
    # Terminal loss and conditional second moment for sorting.
    eq(K(w,1)-K(w,b),(1-b)*U(w))
    eq(K(k,b)-K(v,b),(k-v)*S(v,k))
    eq(P(w,b)-P(w,1),(1-b)*w*(2-t*(b+w*w))/(4*b))
    eq(4*b*(P(k,b)-1),(k-b)*(2-t*k*(k+b)))
    eq((M(1)-M(b))*((2-t*w*w)**2-t*t*w*w)*((2-t*w*w)**2-t*t*b*b*w*w),
       4*(1-b*b)*(1-t*w*w)**3)
    eq((P(-v,1)-P(-k,b))*4*b,
       (k-v)*(2+t*(b*b-k*k-k*v-v*v))+(1-b)*v*(2-t*(b+v*v)))
    eq(4*P(k,b)*K(k,b)-4*k,(b-k)**2/b)
    # Gradients of the centered recursion.
    eq(sy.diff(K(w,b),w)*D(w,b),1-K(w,b)*t*(b-2*w))
    eq(sy.diff(K(w,b),b)*D(w,b),1-K(w,b)*t*w)
    eq(sy.diff(K(w,b),t)*D(w,b),-K(w,b)*w*(b-w))
    eq(sy.diff(P(w,b),w), (2+t*(b*b-3*w*w))/(4*b))
    eq(sy.diff(P(w,b),t),w*(b*b-w*w)/(4*b))
    # Reversal in units of y, delta=1-b. U,V are pre-third magnitudes.
    for i in (-1,1):
        eq(4*(P(u,1)-P(v,b)),(u-v)*(2+t*(1-v*v-v*u-u*u))
           -(1-b)*v*(2-t*(b+v*v))/b)
        dD=t*(i*((u+v)*(1-b)/2+(1+b)*(u-v)/2)-(u+v)*(u-v))
        eq(D(i*u,1)-D(i*v,b),dD)
        eq((K(i*u,1)-K(i*v,b))*(D(i*u,1)+D(i*v,b))/2,
           1-b+i*(u-v)-(K(i*u,1)+K(i*v,b))*dD/2)
        eq(P(i*v,b), K(i*v,b)*D(i*v,b)**2/(4*b))
    for index,expr in enumerate(eqs):
        assert sy.cancel(expr)==0,f"identity {index+1}"
    return len(eqs)


def replay(root):
    def digest(p):
        return sha256(p.read_bytes()).hexdigest()
    hashes=set()
    def checked(name):
        folder=root/(name+"--run")
        cert=json.loads((folder/"result.json").read_text())
        assert cert["result"]=="EXECUTED" and cert["exit_code"]==0
        assert cert["driver_sha256"]==digest(Path(__file__).resolve().parents[1]/name/"run.sh")
        assert cert["log_sha256"]==digest(folder/"replay.log")
        hashes.add(cert["source_sha256"])
        log=(folder/"replay.log").read_text()
        assert "[FAIL]" not in log
        return log
    reverse,high=map(checked,("v3reverse","v3high"))
    assert "[PASS] v3reverse sorting 2..15 histories 3871430 panels 859 cells 17549408 depth 43" in reverse
    rows=re.findall(r"^\[PASS\] v3reverse mode (\d) visits (\d+) accepted (\d+) depth (\d+)$",reverse,re.M)
    assert [tuple(map(int,r)) for r in rows]==[
        (0,963004,481506,25),(1,255219,127577,30),(2,41317,20635,25),
        (3,37597,18657,23),(4,1395771,697039,26)]
    for _,visits,accepted,depth in rows:
        assert 2*int(accepted)<=int(visits)+8 and int(depth)<=55
    assert "[PASS] ordered pair from a biased prior, 2250 positive coefficients" in high
    assert "[PASS] high suffix copy visits40963 leaves19861 depth20" in high
    active=re.findall(r"^\[PASS\] high suffix y(\d) visits(\d+) leaves(\d+) depth(\d+)$",high,re.M)
    indices,n,a,depth=zip(*(tuple(map(int,r)) for r in active))
    assert indices==(4,5,6,7)
    assert (sum(n),sum(a),max(depth))==(10548264,5274134,25)
    for name in ("v3six","q3down"):
        assert "[PASS] curvature 1553427 depth34" in checked(name)
    assert len(hashes)==1


if __name__=="__main__":
    if not __debug__:
        sys.exit("[FAIL] Run without -O")
    parser=ArgumentParser()
    parser.add_argument("--replay",type=Path)
    opt=parser.parse_args()
    try:
        domains()
        n=algebra()
        moment()
        if opt.replay:
            replay(opt.replay)
    except Exception as exc:
        tb=exc.__traceback__
        while tb.tb_next:
            tb=tb.tb_next
        sys.exit(f"[FAIL] {type(exc).__name__} at line {tb.tb_lineno} {str(exc)[:90]}")
    print(f"[PASS] {n} identities, 36 ranks, 2250 positive controls"+
          (", four fresh receipts" if opt.replay else ""))
