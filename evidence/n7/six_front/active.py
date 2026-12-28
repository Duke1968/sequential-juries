"""Rational obstruction to sorting a triple when the strongest acts second."""
from fractions import Fraction as F
from random import Random
from check import reliability


def main():
    rng = Random(731515)
    counts = [0, 0]
    while min(counts) < 96:
        M = F(rng.randrange(1, 401), 401)
        x, z = F(rng.randrange(1, 400), 400), F(rng.randrange(250, 351), 400)
        if x == z or max(x, z) < F(5, 6) or z < (1+x/2)/(2+M**2*x/2*(1-x/2)):
            continue
        i = int(x > z)
        if counts[i] >= 96:
            continue
        w, c, d = (F(v, 400) for v in rng.sample(range(1, 151), 3))
        if x in (w, c, d):
            continue
        old = tuple(M*a for a in (x, 1, z, w, c, d))
        new = tuple(M*a for a in (min(x,z), max(x,z), 1, w, c, d))
        if reliability(new) <= reliability(old):
            print("[FAIL] active second-position exchange", old)
            return 1
        counts[i] += 1
    original = tuple(F(i, 3000) for i in (298, 300, 299, 39, 40, 52))
    x, h, z, w, c, d = original
    v = x/2
    if not x < z < h or not z > (v+h)/(2+v*(h-v)):
        print("[FAIL] second position witness outside the active regime")
        return 1
    a = reliability(original)
    b = reliability((x, z, h, w, c, d))
    r = reliability((x, z, h, w, d, c))
    if not (F(564, 10**10) < a-b < F(565, 10**10) and r-a > F(242, 10**7)):
        print("[FAIL] second position local comparison")
        return 1
    print("[PASS] 192 active second position checks, local obstruction and joint reversal")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
