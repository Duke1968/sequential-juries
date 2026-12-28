"""Check copier representatives, mixed active lengths and all placements."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys

root=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(root),str(root/'n7'/'core')]
from n7.five_last.witnesses import likelihood
from n7.single.rule import six_orders
from exact import winners
from copy_slots import expand, informative
from select_order import solve, SEEDS
from six_pool import REPRESENTATIVES

def run():
    if not __debug__: raise RuntimeError("enable assertions")
    strict=(
        ((8,9,13,14,15,16),25,'235641'),
        ((6,87,90,92,96,97),1100,'245631'),
        ((6,7,10,11,12,13),19,'345621'),
        ((12,24,83,91,94,100),1000,'346521'),
        ((13,14,104,105,106,118),1237,'356421'),
        ((5,6,1076,1077,1088,1367),4222,'456321'))
    profiles=[((Q(1,10**10),)+tuple(Q(x,d) for x in row),word)
              for row,d,word in strict]
    profiles += [(tuple(Q(x,d) for x in row),None) for row,d in (
        ((1,2,12,85,86,87,100),270),
        ((1,2,3,4,5,6,7),13),
        ((1,2,3,4,5,6,32),100),
        ((56,57,58,137,177,178,192),1127),
        ((18,19,20,30,49,52,53),57),
        ((1,47,59,93,97,99,187),2000))]
    assert {o+'0' for o in REPRESENTATIVES}<=set(SEEDS)
    lengths=set()
    for a,word in profiles:
        six,B=six_orders(a[1:])
        all6={''.join(o):likelihood(o,a)[0] for o in permutations('123456')}
        assert max(all6.values())==B
        assert tuple(o for o in all6 if all6[o]==B)==six
        orders,top=winners(a,64)
        got,v,_=solve(a,1)
        assert v==top and set(got)==set(orders)
        if word:
            assert six==(word,) and top==B
            assert all(o.replace('0','')==word for o in orders)
        recovered=set()
        for o in orders:
            value,active=likelihood(o,a)
            s=''.join(i for i in o if i in active)
            assert value==top and s==informative(a,o)
            lengths.add(len(s))
            if len(s)==7 or o in SEEDS:
                recovered.update(expand(a,s))
        assert recovered==set(orders)
        assert (B==top)==any(len(informative(a,o))<7 for o in orders)
    assert lengths=={4,5,6,7}
    print('[PASS]',len(profiles),'paired 720 and 5040 scans, six forced orders, all four lengths and tie recovery')

if __name__=='__main__':
    run()
