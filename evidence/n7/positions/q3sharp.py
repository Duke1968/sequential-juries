"""Sharpness on 2a3 < a7 < 2a4. Optionally integrate every joint likelihood."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'core'))
from exact import Q, joint, rho, scores
from verify import examples
from select_order import SEEDS


def check(full=False):
    if not __debug__:
        raise RuntimeError('assertions disabled')
    seen = set()
    for order,row,den in examples:
        if order=='3456210':
            row,den = (1,2,3,4,5,6,7),10
        if order=='2356410':
            row,den = (1,4,5,10,11,12,13),52
        a = tuple(Q(x,den) for x in row)
        assert 2*a[2]<a[6]<2*a[3] and order not in seen
        seen.add(order)
        fixed = dict(scores(a,bits=100))
        assert len(fixed)==5040
        other = max(v for o,v in fixed.items() if o!=order)
        assert fixed[order] > other+35
        p = joint(a,order)
        assert p == rho(a,order)
        for o,v in fixed.items():
            if full or o in SEEDS or v==other:
                score = joint(a,o)
                assert v <= score*(1<<100) < v+35 and (score<p or o==order)
        if order=='2356410':
            assert Q(fixed[order]-other-35,1<<100)>Q(58,10**7)
    assert seen==set(SEEDS) and len(seen)==8
    print(f'[PASS] q=3, eight distinct unique winners, 40320 scores, all joint likelihoods={full}')


if __name__ == '__main__':
    check('--all' in sys.argv)
