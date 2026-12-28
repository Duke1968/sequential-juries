"""Direct likelihood checks in all three rank regions, including clipping."""
from fractions import Fraction as F
from random import Random
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.six_front.check import reliability


def K(v,h):
    return (h+v)/(2+v*(h-v))


def alternatives(seq):
    x,y,z,M,c,d = seq
    yield x,y,c,M,z,d
    yield x,z,c,M,y,d
    a = sorted(seq)
    for word in ('345621','245631','235641'):
        yield tuple(a[int(i)-1] for i in word)


def run():
    g = Random(735)
    totals = [0,0,0]
    rescues = cuts = 0
    for i in range(360):
        a,b = (F(v,1000) for v in g.sample(range(1,998),2))
        M = F(g.randrange(1,500),500)
        c = M*F(g.randrange(616,1000),1000)
        z = c*(F(999999,1000000) if i%2 else F(g.randrange(1,999),1000))
        x,y = sorted((a*z,b*z))
        lo,hi = (0,x,y)[i%3],(x,y,z)[i%3]
        d = (lo+hi)/2
        seq = (x,y,z,M,c,d)
        old = reliability(seq)
        assert any(reliability(r)>old for r in alternatives(seq)), seq
        rescues += reliability((x,y,c,M,z,d)) <= old
        totals[i%3] += 1
        h = K(-K(-K(-x/2,y),z),M)
        if h<c:
            d = K(-h,c)
            if 0<d<z and d not in (x,y):
                seq = (x,y,z,M,c,d)
                assert max(map(reliability,alternatives(seq)))>reliability(seq), seq
                cuts += 1
    assert rescues and cuts
    print("[PASS] 120 trials per rank region,",cuts,"copying equalities,",rescues,"local swap failures")


if __name__ == "__main__":
    try:
        run()
    except AssertionError as err:
        print("[FAIL] third and fifth",err)
        sys.exit(1)
