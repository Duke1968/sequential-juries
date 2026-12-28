"""Exact cross-checks of seven_first, seven_deep and seven_highz.

Run with -B and optionally --replay PATH, the directory of the batch
containing seven_{first,deep,highz}--run. Never launches interval drivers.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path
import re
import sys

import sympy as sy


def algebra():
    x, h, t, v, a, u, k, s, B = sy.symbols("x h t v a u k s B")
    m, signal = sy.symbols("m signal")
    eqs = []

    def eq(lhs, rhs):
        eqs.append((lhs, rhs))

    def D(v, h):
        return 2 + t*v*(h-v)

    def K(v, h):
        return (h+v)/D(v, h)

    def p(v, h):
        return (h+v)*D(v, h)/(4*h)

    def H(B, s):
        return s + (B-s)*(1-t*s)**2 / ((2-t*s)**2-t*t*B*s)

    # Integrate physical signal densities on the confirming half-line.
    masses = [sy.integrate((1+i*m*v)*(1+i*m*h*signal)/4, (signal, -v/h, 1))
              for i in (1, -1)]
    eq(sum(masses), p(v, h).subs(t, m**2))
    eq(masses[0]-masses[1], m*(p(v, h)*K(v, h)).subs(t, m**2))
    eq(p(v, h)+p(-v, h), 1)
    eq(sum(p(i*v, h)*K(i*v, h) for i in (1, -1)), v+(h-v)**2/(2*h))
    eq(sum(p(i*v, h)*K(i*v, h)**2 for i in (1, -1)), H(h*h, v*v))
    for i in (1, -1):
        meanK = (K(i*v, h)+K(i*a, h))/2
        eq((K(i*v, h)-K(i*a, h))*(D(i*v, h)+D(i*a, h)),
           2*i*(v-a)*(1-t*meanK*(h-i*(v+a))))
    eq(4*h*(p(v, h)-p(a, h)), (v-a)*(2+t*(h*h-a*a-v*a-v*v)))

    half = sy.Rational(1, 2)
    eq(p(half, x)-p(x/2, 1), (1-x)*(1+1/x)*(8-t*(1+x*x))/32)
    for i, n in ((1, 8-t*(2*x*x+x+2)), (-1, 24-t*(2*x*x+7*x+2))):
        eq((K(i*x/2, 1)-K(i*half, x))*D(i*x/2, 1)*D(i*half, x), (1-x)*n/8)
    N = 64-32*t*(1+B)+4*t*t+(27-4*t)*t*t*B+4*(1-t)*t*t*B*B
    den = (64-16*t+(1-4*B)*t*t)*(64-16*t*B+(B*B-4*B)*t*t)
    eq(H(1, B/4)-H(B, half/2), 4*(1-B)*N/den)
    eq(N.subs({B: 1, t: 1}), 27)
    eq(sy.diff(N, t).subs(t, 1), -24+10*B-4*B**2)
    eq(sy.diff(N, B).subs(B, 1), t*(-32+35*t-12*t**2))
    eq(sy.diff(N, t, 2).subs(t, 1), 8+30*B-16*B**2)

    def physical(expr):
        return expr.subs({s: u/t, B: (u+k*(1-u))/t})

    eq(sy.diff(H(B, s), s).subs(s, 0), (3-t*B)/4+(t*B)**2/16)
    eq(physical(sy.diff(H(B, s), s, 2)), 2*t*(k**3+16-8*k+4*u*(1-k))/(4-k*u)**3)
    eq((4-k)**3-3*(k**3+20-12*k), 4*(1-k)**3)
    eq(((3+u)/4-physical(sy.diff(H(B, s), s)))*4*(4-k*u)**2,
       (1-u)*k*(u+2)*(8-k*(u+2)))
    eq((H(1, s)-H(B, s))*((2-t*s)**2-t*t*s)*((2-t*s)**2-t*t*B*s),
       4*(1-B)*(1-t*s)**3)
    for j, (lhs, rhs) in enumerate(eqs):
        assert sy.cancel(lhs-rhs) == 0, f"identity {j+1}"
    return len(eqs)


def domains():
    # Independent rank and inequality boundary tests.
    for bit in (24, 26):
        S = 2**bit
        for r in range(15):
            y = 7*(S//4) + 8*(S//2+r)
            assert F(y, 15) <= (y+14)//15 < F(y, 15)+1
        for a, b in ((8, 9), (5, 6)):
            assert (a*S//b) < F(a*S, b) < (a*S+b-1)//b
    for c, d, e in permutations(range(3)):
        assert (d > e) == (sum((e < d < c, e < c < d, c < e < d)) == 1)
    # Every order with a uniquely high runner-up in the middle theorem.
    for r in (2, 3):
        eligible = [(x, z, w, c, d, e) for x, z, w, c, d, e in permutations(range(6))
                    if 5 in (z, w) and d > e and (r == 2 or z == 5)]
        assert len(eligible) == (120 if r == 2 else 60)
    # Enumerate path signs for the candidate after a fourth dissent.
    for i, j, b in product((1, -1), repeat=3):
        ballots = [1, i, i*j, -i*j]
        margin = sum(ballots)*ballots[-1]
        assert margin == (0 if i < 0 else -2*j)
        ballots.append(b*ballots[-1])
        m = sum(ballots)*ballots[-1]
        assert m == 1+b*margin
        if abs(m) == 1:
            assert sum(ballots)+(-m)*ballots[-1] == 0
    assert (4+3*F(15, 16)**2)/(16*F(5, 6)) < F(1, 2)
    assert F(29, 64)+F(21, 40) < 1
    assert (F(5, 6)-F(3, 4))/2 == F(1, 24) > F(1, 32)


def batch(root):
    def digest(path):
        with path.open("rb") as f:
            d = sha256()
            for chunk in iter(lambda: f.read(65536), b""):
                d.update(chunk)
            return d.hexdigest()

    def checked(name):
        p = root/(name+"--run")
        log = p/"replay.log"
        info = json.loads((p/"result.json").read_text())
        assert info["result"] == "EXECUTED" and info["exit_code"] == 0
        assert digest(log) == info["log_sha256"]
        assert digest(Path(__file__).resolve().parents[1]/name/"run.sh") == info["driver_sha256"]
        assert "[FAIL]" not in log.read_text()
        return log.read_text(), info["source_sha256"]

    (first, a), (deep, b), (high, c) = (checked("seven_"+s) for s in ("first", "deep", "highz"))
    assert a == b == c
    cases = [
        [(4597805,35), (1896348,36), (2247334,36)],
        [(41387977,40), (17934812,41), (18591530,41)],
        [(21194469,37), (8350882,36), (5511450,35)],
        [(3445273,32), (1998635,33), (1084317,34)],
        [(3972335,32), (1807441,29), (723066,28)],
        [(7587751,34), (2927833,31), (1232730,30)],
        [(11541711,31), (14564709,30), (6001203,31)]]
    expected = [("third" if i < 3 else "fourth", i if i < 3 else i-3, j, n, d)
                for i, row in enumerate(cases) for j,(n,d) in enumerate(row)]
    rows = re.findall(r"^\[PASS\] (third|fourth) quarter (\d+) tail (\d+) nodes (\d+) depth (\d+)(?: direct (\d+) swap (\d+))?$", first, re.M)
    assert [(u,int(v),int(w),int(n),int(d)) for u,v,w,n,d,_,_ in rows] == expected
    for u,_,_,n,_,direct,swap in rows:
        if u == "fourth":
            assert 0 < 2*(int(direct)+int(swap)) <= int(n)+1
    deep_rows = re.findall(r"^\[PASS\] n7 strongest second (.+), (\d+) nodes, depth (\d+)$", deep, re.M)
    assert deep_rows == [("agreement copying","345087625","43"), ("extension","101174449","41")]
    leaves = re.findall(r"^\[PASS\] leaves (.+) strict, 0 discarded$", deep, re.M)
    assert len(leaves) == 2
    for (_, n, _), f in zip(deep_rows, leaves):
        assert 2*sum(map(int,f.split(" + "))) == int(n)+1
    assert re.findall(r"^\[PASS\] (.+), (\d+) visits depth (\d+)$", deep, re.M) == [
        ("middle chart 0","16015531","41"), ("middle chart 4","8087097","39"),
        ("middle chart 3","20207268","40"), ("large opening chart","61392824","44")]
    assert re.findall(r"^\[PASS\] seven chart (\d), (\d+) nodes, depth (\d+), (\d+) by splitting the last ability$", high, re.M) == [
        ("0","13180295","45","0"), ("1","16888911","51","5368822")]


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--replay", type=Path)
    args = parser.parse_args()
    if not __debug__:
        sys.exit("[FAIL] run without -O")
    try:
        count = algebra()
        domains()
        if args.replay:
            batch(args.replay)
    except Exception as exc:
        tb = exc.__traceback__
        while tb.tb_next:
            tb = tb.tb_next
        sys.exit(f"[FAIL] {type(exc).__name__} at line {tb.tb_lineno} {str(exc)[:80]}")
    print(f"[PASS] {count} exact identities, rank and seam checks"+
          (", 29 fresh chart records" if args.replay else ""))
