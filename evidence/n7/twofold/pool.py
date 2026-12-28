"""Exact diagnostics for twofold/two.md and the one-score thresholds."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
base = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(base/'single'), str(base/'core')]
from six_pool import pool, survives
from rule import ORDERS, _value
from check import likelihood
from exact import winners as full_winners


def verify():
    if not __debug__:
        raise RuntimeError('enable assertions')
    rng = Random(45125)
    count = 0

    def test(nums, den, expected_pool=None, winners=None, gap=None, seven=None):
        nonlocal count
        strong = tuple(Q(n, den) for n in nums)
        assert all(x < y for x,y in zip((0,)+strong, strong+(1,)))
        pairs = tuple(x.as_integer_ratio() for x in strong)
        small = pool(strong)
        assert small in (('345621',), ('345621','245631'))
        if expected_pool is not None:
            assert len(small) == expected_pool, (nums, small)
        assert {o for o in ORDERS if survives(o,strong)} == set(small)
        values = {}
        for o in ORDERS:
            seq = tuple(int(i)-1 for i in o)
            values[o] = _value(tuple(pairs[i] for i in seq), 4)[0]
            if winners is not None:
                # Independent integration of signal likelihoods on every path.
                assert values[o] == likelihood(tuple(strong[i] for i in seq), 4)[0], (nums,o)
        best = max(values.values())
        want = {o for o,v in values.items() if v == best}
        if winners is not None:
            assert want == winners, (nums, sorted(want))
        if gap is not None:
            assert best-max(v for v in values.values() if v < best) > gap
        if seven is not None:
            # Verify that all six positions have positive expected gains.
            order, = want
            seq = tuple(pairs[int(i)-1] for i in order)
            scores = [Q(1,2)] + [_value(seq[:i],4)[0] for i in range(1,7)]
            assert all(x < y for x,y in zip(scores,scores[1:]))
            full, value = full_winners((Q(1,10**8),)+strong)
            assert (full,value) == (seven,best), (nums,full)
        score = max(values[o] for o in small)
        top = {o for o in small if values[o] == score}
        reversals = {o[:4]+o[5]+o[4] for o in top}
        got = top | {o for o in reversals if values[o] == score}
        assert want == got, (nums, den, sorted(want), sorted(got))
        count += 1

    test((7,8,9,10,11,22), 300, 2, {'345621'}, Q(89,10**7), ('3456021','3456210'))
    test((994,995,996,997,1000,2000), 20000, 2, {'245631'}, Q(17,10**8), ('2456310',))
    test((1,2,3,4,6,12), 100, 1, {'345621','345612'})
    for delta in (-1,0,1):
        test((50,200,750,800,1000,2200+delta), 3000, 1 if delta >= 0 else 2)
        test((50,200,920,980,1000,2460+delta), 3000, 1 if delta >= 0 else 2)
        test((50,200,1000+delta,1590,1700,3400), 3500, 1 if delta <= 0 else 2)
    for nums in [(491,641,672,673,1000,2000),(640,641,642,673,1000,2000),
                 (499,500,650,790,1000,2000),(500,501,649,790,1000,2000),
                 (2,8,24,32,48,96),(22,26,27,28,40,80),(1,2,5,8,12,30)]:
        test(nums,10**5)
    for m in range(5):
        for _ in range(20):
            low = sorted(rng.sample(range(1,650),m))
            high = sorted(rng.sample(range(650,1000),4-m))
            test(low+high+[1000,rng.choice([2000,2001,2050,2459,2460])],rng.choice([2471,10**6]))
    try:
        pool(tuple(Q(n,100) for n in (1,2,3,4,6,11)))
    except ValueError:
        pass
    else:
        raise AssertionError('C < 2 accepted')
    print('[PASS]',count,'profiles x 720 permutations, all ties, threshold neighbors, 3 likelihood audits, 2 full seven-voter scans')


if __name__ == '__main__':
    try:
        verify()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
