"""Independent likelihood diagnostics for the tail exclusion."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

base = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(base.parent), str(base/'core')]
from n7.five_last.witnesses import likelihood
from n7.single.rule import _value, six_orders


def score(a):
    value = likelihood('012345', a)[0]
    direct = _value(tuple(h.as_integer_ratio() for h in a),4)[0]
    if value != direct:
        raise SystemExit(f'[FAIL] posterior recursion {a}')
    return value


def witness(nums, den, words, gaps):
    a = (0,) + tuple(Q(n,den) for n in nums)
    values = [score(tuple(a[int(j)] for j in o)) for o in words]
    if not all(l-r > g for l,r,g in zip(values,values[1:],gaps)):
        raise SystemExit(f'[FAIL] witness {a}')
    return a[1:]


def compare(a, chart):
    x,y,M,w,c,d = a
    if chart == 7:
        rival = (x,y,w,M,c,d)
    else:
        r = (0,) + tuple(sorted(a))
        rival = tuple(r[int(j)] for j in '345621')
    if score(a) >= score(rival):
        raise SystemExit(f'[FAIL] chart {chart} at {a}')


def main():
    a = witness((40,48,51,66,99,100),1000,
                ('345621','156342','156432'),(Q(7760,10**7),Q(13771,10**8)))
    if six_orders(a,exhaustive=True)[0] != ('245631',):
        raise SystemExit('[FAIL] swap obstruction')
    witness((80,81,97,98,99,100),500,
            ('243651','246351','345621'),(Q(190618,10**9),Q(79376,10**9)))
    print('[PASS] exact obstructions to both single comparisons')
    rng = Random(73501)
    cut = (240,300,390,420,480)
    count = 0
    for chart in range(8):
        k = chart%3 if chart < 6 else 3
        i = 0
        while i < 24:
            x = rng.randrange(1,480)
            y = 320 if i%6 == 0 else rng.randrange(320,480)
            w = cut[k] if i%3 == 0 else rng.randrange(cut[k],cut[k+1]+1)
            if x>=y or w==480:
                continue
            if chart < 3:
                c,d = rng.randrange(w+1,481),rng.randrange(1,480)
            elif chart < 7:
                c,d = rng.randrange(1,min(421,w)),rng.randrange(w+1,481)
            else:
                c,d = rng.randrange(420,480),rng.randrange(1,480)
            raw = (x,y,480,w,c,d)
            if len(set(raw)) != 6:
                continue
            den = (481,530,1000,48000)[i%4]
            compare(tuple(Q(v,den) for v in raw),chart)
            i += 1
            count += 1
    print(f'[PASS] {count} exact likelihood comparisons across all eight charts')


if __name__ == '__main__':
    main()
