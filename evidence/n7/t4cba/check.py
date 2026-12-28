"""Rational consistency tests of the descending-tail comparison."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
from subprocess import run
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'core'))
from exact import rho, joint

S = 1 << 24


def cases():
    yield tuple(Q(v, 1000) for v in (140, 150, 370, 380, 742, 980)), Q(1, 10)
    rng = Random(463214)
    for i in range(96):
        a, b, x, c = sorted(Q(v, 1024) for v in rng.sample(range(1, 512), 4))
        if i % 4 == 1:
            c = Q(1, 2)
        if i % 4 == 2:
            c = x + Q(1, 10**7)
        w = (Q(13, 16), Q(7, 8), Q(15, 16), 1 - Q(1, 10**8))[i % 4]
        y = Q(2, 3) + (w - Q(2, 3))*Q(rng.randrange(1, 1000), 1000)
        M = rng.choice((Q(1, 1000), Q(1, 2), Q(9, 10), Q(999, 1000)))
        yield (a, b, x, c, y, w), M
    a, b, x, y, w = Q(1, 128), Q(1, 64), Q(1, 32), Q(3, 4), Q(7, 8)
    for M in (Q(1, 4), Q(1, 2), Q(3, 4)):
        def K(v, h):
            return (h + v)/(2 + M*M*v*(h - v))
        threshold = K(-K(K(-x/2, y), 1), w)
        for step in (-1, 0, 1):
            yield (a, b, x, threshold + Q(step, 100000), y, w), M


def main():
    if not __debug__:
        raise RuntimeError('enable assertions')
    points = list(cases())
    query = []
    for (a, b, x, c, y, w), M in points:
        inputs = (x, y, w, b, c, a, M*M)
        query.append(' '.join(str(int(v*S)) for v in inputs))
    out = run([sys.argv[1]], text=True, check=True, input='\n'.join(query)+'\n',
              capture_output=True).stdout.splitlines()
    assert len(points) == len(out)
    for (ranks, M), lo in zip(points, out):
        abilities = tuple(v*M for v in ranks) + (M,)
        def value(order):
            v = joint(abilities, order)
            assert v == rho(abilities, order), (abilities, order)
            return v
        gap = value('2456310') - value('2465310')
        assert gap > 0 and Q(int(lo), S) <= 2*gap/(M*(1-ranks[-1])), abilities
    print(f'[PASS] descending swap, {len(points)} rational bounds, 3 fifth-ballot threshold equalities')


if __name__ == '__main__':
    main()
