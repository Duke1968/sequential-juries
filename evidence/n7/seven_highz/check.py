"""Exact rational seven-voter checks via joint state likelihoods."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"core"))
from exact import joint


def test(order):
    x, m, z, *tail = order
    h, j, l, o = sorted(tail, reverse=True)
    assert 6*z >= 5*m and 8*h <= 3*m
    a = tuple(sorted(order))
    score = lambda seq: joint(a, "".join(str(a.index(r)) for r in seq))
    alt = (*sorted((x, z, h)), m, j, l, o)
    assert score(alt) > score(order), order


def main():
    profiles = [
        ((101,192,160,72,71,64,56),193),
        ((173,192,160,60,52,43,41),500),
        ((4,192,182,6,5,3,1),216),
        ((3807,10000,9999,3750,3749,3748,3747),1000000),
    ]
    rng = Random(71042)
    for _ in range(4):
        x = rng.randrange(1,160)
        tail = rng.sample([i for i in range(1,73) if i != x],4)
        profiles.append(((x,192,rng.randrange(160,192),*tail),rng.randrange(193,500)))
    for order, den in profiles:
        for tail in permutations(order[3:]):
            test(tuple(F(n,den) for n in (*order[:3],*tail)))
    print(f"[PASS] {24*len(profiles)} exact seven-voter comparisons by joint likelihoods")


if __name__ == "__main__":
    main()
