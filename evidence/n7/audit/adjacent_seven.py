"""Independent exact algebra and chart checks for the adjacent exchange."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
import json
from math import comb
from pathlib import Path
import re
import sys

import sympy as sy
from sympy.polys.rings import ring


def secants():
    v, h, u, r, z, t, j, k, B, y, X = sy.symbols("v h u r z t j k B y X")

    def D(a, b):
        return 2+t*a*(b-a)

    def K(a, b):
        return (a+b)/D(a,b)

    def p(a, b):
        return (a+b)*D(a,b)/(4*b)

    def M(h):
        return X+(h**2-X)*(1-t*X)**2/((2-t*X)**2-t*t*h*h*X)

    equations = []
    for i in (-1,1):
        equations.append((K(i*v,z)-K(i*v,1))*D(i*v,z)*D(i*v,1)
                         + 2*(1-z)*(1-t*v*v))
        equations.append(4*(p(i*v,z)-p(i*v,1))-(1-z)*i*v*((2-t*v*v)/z-t))
        G = (K(i*r,1)+K(i*u,z))/2
        H = (1+z)/2
        Z = i*(u+r)/2
        equations.append((K(i*r,1)-K(i*u,z))*(D(i*u,z)+D(i*r,1))/2
                         -(1-z)*(1-t*G*Z)-i*(1-t*G*(H-2*Z))*(r-u))
        equations.append(4*(p(i*r,1)-p(i*u,z))
                         -i*H*(t+(2-t*(u*u+u*r+r*r))/z)*(r-u)
                         -i*(1-z)*(t*(r+u)-(u*(2-t*u*u)+r*(2-t*r*r))/z)/2)
        equations.append(p(i*u,z)-K(i*u,z)*D(i*u,z)**2/(4*z))
    L = 4*(1-t*X)**3/(((2-t*X)**2-t*t*X)*((2-t*X)**2-t*t*X*z*z))
    equations.append(M(1)-M(z)-(1-z*z)*L)
    equations.append(1+M(z)-z-M(1)/z-(1-z)*(1-M(1)/z-(1+z)*L))
    d = (2-y)**2-y*B
    equations.extend([3*d-4*(1-y)*(2-y+B)-(4-y*y-B*(4-y)),
                      3*d-2*(1-y)*(4-2*y+B)-(4-y*y-B*(2+y)),
                      sy.diff(M(h),t)*((2-t*X)**2-t*t*X*h*h)**2
                      +2*X*(h*h-X)*(1-t*X)*(2-t*X-t*h*h),
                      sy.diff(M(h),X).subs({h:h,X:y/t}).subs(h**2,(y+k*(1-y))/t)
                      -(1-(1-y)*(1+k)/(4-k*y)+k*(1-y)*(k-y)/(4-k*y)**2)])
    for i, e in enumerate(equations):
        assert sy.cancel(e) == 0, f"secant identity {i+1}"
    for i,j in product((-1,1), repeat=2):
        assert (1+i+i*j)*i*j == (1 if i < 0 else 3 if j > 0 else -1)
    return len(equations)


def positive_orthant(p, degrees):
    """Homogenize with X=a/(1+a), Z=(1+4b)/(4+4b), t=c/(1+c)."""
    values = {e: int(c) for e,c in p.items()}
    for axis, n in enumerate(degrees):
        # Numerator (A+B*u)^k times (C+C*u)^(n-k).
        A,B,C = (1,4,4) if axis==1 else (0,1,1)
        matrix = [[C**(n-k)*sum(comb(k,j)*A**(k-j)*B**j*comb(n-k,i-j)
                   for j in range(max(0,i-n+k),min(k,i)+1)) for i in range(n+1)]
                  for k in range(n+1)]
        nxt = {}
        for key,v in values.items():
            assert 0 <= key[axis] <= n
            for i,w in enumerate(matrix[key[axis]]):
                if w:
                    loc = key[:axis]+(i,)+key[axis+1:]
                    nxt[loc] = nxt.get(loc,0)+v*w
        values = {e:c for e,c in nxt.items() if c}
    return values


def polynomial():
    """Construct the two-step rational moment by conditional variance."""
    R,x,z,t = ring("x,z,t", sy.ZZ)

    def order(a,b):
        # Condition on the second ballot, then add the conditional variance
        # of the third to the squared current posterior.
        parts = []
        for i in (1,-1):
            d = 8+t*x*(2*i*a-x)
            bnum = 2*(2*a+i*x)
            s, w = d**2, bnum**2
            denom = (2*s-t*w)**2-t*t*b*b*w*s
            num = (w*denom+(b*b*s-w)*(s-t*w)**2).exquo(s)
            parts.append(((2*a+i*x)*d*num, denom))
        (p,q),(l,m) = parts
        return (p*m+q*l).exquo(a), 32*q*m

    def square(p):
        assert all(not (i%2 or j%2) for i,j,k in p)
        return R.from_dict({(i//2,j//2,k):c for (i,j,k),c in p.items()})

    p,q = order(z,R.one)
    l,m = order(R.one,z)
    den = square(q*m)
    num = square((p*m-l*q).exquo(1-z*z))
    # Now x,z mean X,Z. Quadratic in t assembled from endpoint/central controls.
    bracket = 64*(1-t)**2+(112-16*z-40*x)*t*(1-t)+(47-26*x+(6+11*x)*z)*t*t
    err = 1024*num-bracket*den
    total = 0
    for o,(c,d) in enumerate(((5,3),(2,1),(10,1))):
        degree = (17,7,18-o)
        lower = positive_orthant(err.exquo(t**o),degree)
        base = positive_orthant(den,degree)
        for idx in product(*(range(n+1) for n in degree)):
            assert base[idx] > 0 and 0 <= d*lower.get(idx,0) <= c*base[idx]
            total += 1
    assert total == 7776
    return total


def ranges():
    S = 2**24
    assert (72*S)**2+184*S < 2**63
    assert F(5*S//6,S) < F(5,6) < F((5*S+5)//6,S)
    assert F(1,2)+F(1,16)+F(1,6) <= F(3,4)
    assert F(3,2)*(-26+F(99,16))+(47+17*F(51,16))/6 < 0
    y = F(2,3)+F(1,16)
    assert (1+y)*(21+17*y*y)/1024 == F(5744347,113246208) > F(1,20)
    for X,W in product((0,1),(0,5)):
        a,b = 16+16*W+40*X,-1+22*W+14*X+11*X*W
        r = F(a,2*b) if b > 0 and a < 2*b else 1
        assert 64-a*r+b*r*r > 0
    for x,z,w in permutations(range(6),3):
        assert len([1 for _,d,e in permutations(set(range(6))-{x,z,w}) if d>e]) == 3
    for k, (n,m) in enumerate([(0,0),(40,40),(72,64),(90,78),(88,76),(60,52),(0,0)]):
        kept = [x for x,z,w in permutations(range(6),3)
                if min(x,z,w)<6-k and max(z,w)>=6-k]
        assert len(kept) == n and sum(x!=5 for x in kept) == m


def coverage(root):
    def digest(p):
        h = sha256()
        with p.open("rb") as f:
            for section in iter(lambda:f.read(65536),b""):
                h.update(section)
        return h.hexdigest()

    def checked(name):
        p = root/(name+"--run")
        log = p/"replay.log"
        info = json.loads((p/"result.json").read_text())
        assert info["result"] == "EXECUTED" and info["exit_code"] == 0
        assert digest(log)==info["log_sha256"]
        assert digest(Path(__file__).resolve().parents[1]/name/"run.sh")==info["driver_sha256"]
        assert "[FAIL]" not in log.read_text()
        return log.read_text(), info["source_sha256"]

    (a,ha),(b,hb) = (checked(k) for k in ("seven_adjacent","seven_middlez"))
    assert ha==hb
    rows = re.findall(r"^\[PASS\] (small opening w|three high c)(\d) tail(\d) nodes(\d+) depth(\d+) direct(\d+) swapped(\d+)$", a, re.M)
    assert len(rows)==24
    data = {(s,int(j),int(r)):(int(n),int(d),int(f),int(g)) for s,j,r,n,d,f,g in rows}
    charts = [("small opening w", (26638106,36,8458302,4834820),
               ((914891,372298,143172), (3308214,2007940,1008091),
                (904573,613213,336519), (6853671,6222685,3952839))),
              ("three high c",(39196716,36,2637507,16960857),
               ((233,1687945,6953887), (8899,1017897,1133543),
                (1103601,4892695,1785697), (13236043,6319803,1056473)))]
    for s,targets,nums in charts:
        values = []
        for j,r in product(range(4),range(3)):
            n,d,f,g = data[s,j,r]
            assert nums[j][r] == n and 2*(f+g) <= n+1
            values.append((n,d,f,g))
        assert tuple(op(col) for op,col in zip((sum,max,sum,sum),zip(*values)))==targets
    rows = re.findall(r"^\[PASS\] chart(\d+) visits(\d+) exchange(\d+) direct(\d+) depth(\d+)$", b, re.M)
    assert [int(j) for j,*_ in rows] == list(range(48))
    expected = [
        (3307984,1112322,541672,25),(4877434,2198673,240046,25),
        (1889462,892515,52218,25),(3828054,1656825,252716,26),
        (3144182,820011,752082,26),(4892660,1784433,661899,26),
        (1953496,794256,182494,25),(3543251,1336652,424329,25),
        (2337974,540344,628645,28),(3634886,1040338,777107,28),
        (1392576,428336,267954,27),(2367873,664721,513351,27)]
    for block,(s,i) in enumerate(product(range(3),range(4))):
        values = []
        for j in range(4):
            n = 16*s+4*i+j
            assert (n//16,n//4%4,n%4)==(s,i,j)
            v,f,g,d = map(int,rows[n][1:])
            assert 2*(f+g) <= v+1
            values.append((v,f,g,d))
        assert tuple(op(col) for op,col in zip((sum,sum,sum,max),zip(*values)))==expected[block]
    assert tuple(op(col) for op,col in zip((sum,sum,sum,max),zip(*expected)))==(37169832,13269426,5294513,28)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--replay", type=Path)
    args = parser.parse_args()
    if not __debug__:
        sys.exit("[FAIL] run without -O")
    try:
        count = secants()
        ranges()
        total = polynomial()
        if args.replay:
            coverage(args.replay)
    except Exception as exc:
        tb = exc.__traceback__
        while tb.tb_next:
            tb = tb.tb_next
        sys.exit(f"[FAIL] {type(exc).__name__} at line {tb.tb_lineno} {str(exc)[:80]}")
    print(f"[PASS] {count} opening identities, ranks, {total} coefficient checks"+
          (", 72 fresh chart records" if args.replay else ""))
