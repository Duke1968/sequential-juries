"""Exact likelihood diagnostics for both opening orders at the rank thresholds."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood


def test():
    rand = Random(7031)
    counts = [0] * 10
    active = half = threshold = 0
    for panel in range(10):
        for rep in range(90):
            m = rand.randrange(651, 800)
            n = rand.randrange(651, 800)
            H = 800 if rep % 4 == 0 else rand.randrange(801, 1300)
            u, v = rand.sample(range(651, H), 2)
            w, l = rand.sample(range(1, 650), 2)
            y = 650 if rep % 3 == 0 else rand.randrange(345, 650)
            z = 650 if rep % 3 == 1 else rand.randrange(332, 650)
            x, c, d, e = ((H, u, v, l), (m, H, v, l), (m, n, H, l),
                          (H, w, max(u, v), min(u, v)), (m, w, H, v))[panel % 5]
            if panel >= 5:
                x, y = y, x
            raw = (x, y, z, 1300, c, d, e)
            if len(set(raw)) < 7 or 2*y <= x or 15*e > 7*c+8*d:
                continue
            M = (Q(1, 1000), Q(4, 5), Q(999, 1000))[rep % 3]
            a = tuple(M*i/1300 for i in raw)
            if a[2] <= (a[1]-a[0]/2)/(2-(a[0]/2)*(a[1]+a[0]/2)):
                continue
            old, seen = likelihood('0123456', a)
            b = sorted(a)
            best = max(likelihood(order, b)[0] for order in ('345621', '245631', '235641'))
            assert old < best, (panel, raw, M, old, best)
            counts[panel] += 1
            active += len(seen) == 7
            half += 650 in raw
            threshold += H == 800
    assert min(counts) and active and half and threshold
    print('[PASS] u7x', sum(counts), 'exact comparisons,', active, 'fully informative,',
          half, 'at half,', threshold, 'at 8/13')


if __name__ == '__main__':
    test()
