"""Exact diagnostics for the five regions of the first–sixth promotion."""
from fractions import Fraction as Q
from random import Random

from n7.core.exact import joint, rho


def profiles():
    rng = Random(12456130)
    M = 20000
    for region, cutoff in enumerate((88, 85, 85, 83, 83)):
        accepted = 0
        for trial in range(10000):
            y = rng.randint(16000 if region == 4 else 10001, 19998)
            H = rng.randint(max(y + 1, 18000 if region == 4 else 12308), 19999)
            N = rng.choice(((40000, 90001, 500000), (40000, 50000, 800000),
                            (28285, 32001, 40000), (20001, 25171, 28284),
                            (28285, 40111, 200000))[region])
            if region == 0:
                if y >= 15000:
                    continue
                H = rng.randint(max(y + 1, 12308), 15000)
            if region == 1:
                H = max(H, 15000)
            c = 100 * rng.randint(26, 100)
            lower = c * cutoff // 100
            upper = (85 * c // 100 if region == 4 else c - 2)
            b = lower if accepted % 3 == 0 else rng.randint(lower, upper)
            x = c - 1 if accepted % 2 else rng.randint(b + 1, c - 1)
            a = b - 1 if accepted % 4 < 2 else rng.randint(1, b - 1)
            A = tuple(Q(v, N) for v in (a, b, x, c, y, H, M))

            def K(v, h):
                return (h + v) / (2 + v * (h - v))

            r = K(-K(K(-A[2] / 2, A[4]), A[5]), A[6])
            if r >= A[1]:
                continue
            yield region, A
            accepted += 1
            if accepted == 120:
                break
        assert accepted == 120


def check():
    counts = [0] * 5
    for region, A in profiles():
        old, new = rho(A, '2456130'), rho(A, '3456120')
        assert new > old
        if counts[region] % 10 == 0:
            assert old == joint(A, '2456130')
            assert new == joint(A, '3456120')
        counts[region] += 1
    assert counts == [120] * 5
    print('[PASS] 600 exact promotions, 120 independent joint-likelihood checks')


if __name__ == '__main__':
    check()
