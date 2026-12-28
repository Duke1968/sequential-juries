"""Exact regression tests of the active exchange, including the copying threshold."""
import sys
from fractions import Fraction as Q
from random import Random
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'core'))
from exact import advance, root


def value(row):
    v = Q(1, 2) + row[0]/4
    states = root(row[0].as_integer_ratio())
    for i, a in enumerate(row[1:], 2):
        states, gain = advance(states, a.as_integer_ratio(), i)
        v += gain
    return v


def profiles():
    rng = Random(432501)
    for i in range(128):
        y = (550,650,1000,rng.randrange(551,1000))[i % 4]
        x = (1,y-1,rng.randrange(1,y))[(i//4) % 3]
        C = 2000 if i % 3 else rng.randrange(2001,2901)
        c = 1000 if y < 1000 else rng.randrange(600,1000)
        d = c-1 if i % 5 else rng.randrange(1,c)
        den = (C+1,2*C,100000)[(i//12) % 3]
        a,b,B,f,g = [Q(u,den) for u in (x,y,C,c,d)]
        k = (a/2+b)/(2+(a/2)*(b-a/2))
        eps = Q(1,10**9)
        for q in (0,eps,Q(rng.randrange(1,1000),1000),1-eps):
            z = k+q*(b-k)
            row = (a,b,z,B,f,g)
            if len(set(row)) == 6:
                yield row, q == 0


def check():
    n = thresholds = 0
    for row, threshold in profiles():
        x,y,z,C,c,d = row
        assert value((x,z,y,C,c,d)) > value(row), row
        n += 1
        thresholds += threshold
    assert thresholds > 100
    print('[PASS]', n, 'rational exchanges including', thresholds, 'copying thresholds')


if __name__ == '__main__':
    try:
        if not __debug__: raise RuntimeError("enable assertions")
        check()
    except Exception as exc:
        print('[FAIL]', type(exc).__name__, exc)
        sys.exit(1)
