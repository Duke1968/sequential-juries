"""Check the two fixed completions against the exchange by state likelihoods."""
from random import Random
from check import Q, score


def check_swaps():
    rng = Random(82341)
    count = 0
    for _ in range(150):
        M = rng.choice((Q(1, 10000), Q(1, 2), Q(9999, 10000)))
        x, a, b, c = (Q(i, 4800) for i in rng.sample(range(1, 2401), 4))
        a, b, c = sorted((a, b, c))
        y = rng.choice((Q(2, 3), Q(5, 8), Q(2401, 4800)))
        w = rng.choice((Q(13, 16), Q(7, 8), Q(4799, 4800)))
        for tail in ((c, b, a), (b, c, a)):
            old = tuple(M*v for v in (x, y, 1, w, *tail))
            new = tuple(M*v for v in (x, y, w, 1, *tail))
            if score(new) <= score(old):
                raise SystemExit(f"[FAIL] exchange {old}")
            count += 1
    print(f"[PASS] exact extension comparisons {count}")


if __name__ == "__main__":
    check_swaps()
