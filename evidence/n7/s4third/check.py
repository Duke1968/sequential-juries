"""Exact tests of the two alternative dominations and the r0=b boundary."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'core'))
from exact import joint, rho


def threshold(x, y, w, M):
    def K(v, d):
        return (d + v) / (2 + M*M*v*(d - v))
    return K(-K(K(-x/2, y), 1), w)


def profiles():
    rng = Random(716134)
    for j in range(72):
        x, a, b, c = sorted(Q(k, 1000) for k in rng.sample(range(1, 501), 4))
        if j % 2:
            a, x = x, a
        y = Q(rng.randrange(667, 1000), 1000)
        w = Q(rng.randrange(813, 1000), 1000)
        if y != w:
            yield x, y, w, a, b, c, Q(rng.choice((1, 400, 750, 999)), 1000)
    for M in (Q(1, 10), Q(2, 3), Q(19, 20)):
        for y, w in ((Q(3, 4), Q(7, 8)), (Q(15, 16), Q(27, 32))):
            x = Q(1, 64)
            r = threshold(x, y, w, M)
            for d in (-1, 0, 1):
                yield x, y, w, Q(1, 48), r + Q(d, 10000), Q(1, 2), M


def check():
    lt = eq = gt = 0
    for x, y, w, a, b, c, M in profiles():
        assert max(x, a) < b < c <= Q(1, 2)
        ranked = sorted(M * z for z in (x, y, 1, w, c, b, a))

        def score(*zs):
            order = ''.join(str(ranked.index(M*z)) for z in zs)
            value = rho(ranked, order)
            assert value == joint(ranked, order), (ranked, order)
            return value

        old = score(x, y, 1, w, c, b, a)
        other = score(x, y, 1, w, b, c, a)
        fourth = score(x, min(y, w), max(y, w), 1, c, b, a)
        assert old < max(fourth, score(b, y, 1, w, c, x, a)), ranked
        r = threshold(x, y, w, M)
        if b <= r:
            assert old >= other, ranked
            lt += b < r
            eq += b == r
        else:
            assert other < max(fourth, score(c, y, 1, w, b, x, a)), ranked
            gt += 1
    assert min(lt, eq, gt) > 0
    print(f'[PASS] exact strongest-third checks b<r0 {lt}, b=r0 {eq}, b>r0 {gt}')


if __name__ == '__main__':
    check()
