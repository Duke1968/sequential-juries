"""Exact adversarial diagnostics, separate from the interval proof."""
from fractions import Fraction as F
from itertools import product
from random import Random


def value(abilities, stop):
    # Signed bias and physical abilities, unnormalized.
    def step(v, yes, i):
        if i == 5 or (stop and max(yes, i - yes) == 4):
            return abs(v)
        b = abilities[i]
        if abs(v) >= b:
            return step(v, yes + int(v > 0), i + 1)
        total = F()
        for direction in (1, -1):
            a = direction * v
            d = 2 + a * (b - a)
            mass = (b + a) * d / (4 * b)
            total += mass * step(direction * (b + a) / d, yes + int(direction > 0), i + 1)
        return total
    return step(F(), 0, 0)


def profiles():
    j = F(1, 100003)
    for m, X, w, q in product((j, 1-j), (j, 1-j),
                             (j, F(2, 9), F(1, 2), F(7, 8), 1-2*j),
                             (j, F(1, 16), 1-j)):
        x, y = w*X, w + q*(1-w)
        for e in ((x+w)/2, (w+y)/2, (y+1)/2):
            yield tuple(m*a for a in (x, y, 1, w, e))
    rng = Random(317)
    for _ in range(96):
        x, a, b, c, m = sorted(F(i, 401) for i in rng.sample(range(1, 401), 5))
        yield x, b, m, a, c
        yield x, c, m, a, b
        yield x, c, m, b, a


def main():
    count = 0
    for old in profiles():
        x, y, m, w, e = old
        new = x, w, y, m, e
        for stop in (False, True):
            if value(new, stop) <= value(old, stop):
                print("[FAIL] rotation", old, "stop", stop)
                return 1
            count += 1
    print("[PASS] five inner", count, "exact comparisons")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
