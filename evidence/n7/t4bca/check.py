"""Exact checks of the fixed 2465130 to 2456130 comparison."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
import sys

from n7.core.exact import joint, rho


def profiles():
    rng = Random(2465130)
    for j in range(26, 32):
        for i in range(60):
            M = Q((1, 120, 510, 700, 891, 1023)[i % 6], 1024)
            w0 = (32 * j + 1, 32 * j + 31, rng.randrange(32 * j + 1, 32 * j + 32))[i % 3]
            y0 = (683, w0 - 1, rng.randrange(683, w0))[(i // 3) % 3]
            a0, b0, x0, c0 = sorted(rng.sample(range(1, 512), 4))
            if i % 5 == 0:
                c0 = 512
            if i % 7 == 0:
                x0 = c0 - 1
                b0 = x0 - 1
                a0 = b0 - 1
            yield M, tuple(Q(v, 1024) for v in (a0, b0, x0, c0, y0, w0, 1024))


def value(A, word):
    result = rho(A, word)
    assert result == joint(A, word)
    return result


def check(path):
    if not __debug__:
        raise ValueError('enable assertions')
    scale = 1 << 24
    rows, exact = [], []
    for M, normalized in profiles():
        a, b, x, c, y, w, _ = normalized
        A = tuple(v * M for v in normalized)
        improvement = value(A, '2456130') - value(A, '2465130')
        assert improvement > 0
        exact.append(2 * improvement / (M * (1 - w)))
        args = (x, y, w, b, c, a, M*M)
        assert all((z * scale).denominator == 1 for z in args)
        rows.append(' '.join(str(int(z * scale)) for z in args))
    output = check_output([path], input='\n'.join(rows) + '\n', text=True)
    lower = [Q(int(z), scale) for z in output.split()]
    assert len(lower) == len(exact) == 360
    assert all(0 < lo <= hi for lo, hi in zip(lower, exact))
    print('[PASS] 360 exact swaps, 720 independent likelihood checks and 360 secant bounds')
    A = tuple(Q(v, 40985) for v in (2021, 2125, 2283, 4980, 9648, 9657, 10000))
    assert value(A, '3465120') > value(A, '3456120') + Q(6, 10**7)
    print('[PASS] reversed comparison outside x<c')


if __name__ == '__main__':
    check(sys.argv[1])
