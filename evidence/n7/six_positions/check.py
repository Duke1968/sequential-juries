"""Independent rational scans and threshold checks of the six-vote reduction."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base.parent),str(base/'core')]
from n7.five_last.witnesses import likelihood
from n7.single.rule import ORDERS, six_orders
from six_pool import REPRESENTATIVES, possible

def data():
    for nums,den in [
            ((12,42,47,86,91,100),1450), ((39,40,52,298,299,300),3000),
            ((100,140,150,160,170,180),200), ((1,2,3,4,5,6),1000),
            ((1,2,3,4,5,7),13), ((1,2,3,4,6,9),15),
            ((45,59,93,97,99,187),2000), ((50,59,93,97,99,187),2000),
            ((2,3,4,7,8,13),20), ((12,14,15,16,20,40),70)]:
        yield tuple(Q(n,den) for n in nums)
    rng=Random(5765)
    for n in range(12):
        yield tuple(sorted(Q(i,251) for i in rng.sample(range(1,251),6)))
    for x in [Q(1,4),Q(3,8),Q(1,2)]:
        M=Q(7,8)
        r=(M+x/2)/(2+x/2*(M-x/2))
        s=(M-x/2)/(2-x/2*(M+x/2))
        for z in (r,s):
            yield tuple(sorted((x,M,z,Q(4,5),Q(1,20),Q(1,10))))

def main():
    ties=total=0
    for a in data():
        orders,top=six_orders(a)
        assert (orders,top)==six_orders(a,exhaustive=True)
        if 8*a[-1]<13*a[-2]:
            pool=[o for o in ORDERS if possible(o,a)]
            assert set(pool)<=set(REPRESENTATIVES)
            assert len(pool) <= (3 if 2*a[-1]>=3*a[-2] else 6)
            assert all(o.index('6') in (2,3) for o in pool)
        assert all(o.index('6') in (2,3) and o[0]<o[1] for o in orders)
        assert all(3*a[int(o[1])-1]>2*a[-1] for o in orders if o[2]=='6')
        assert all(set(o[:4])==set('3456') for o in orders if o[2]=='6')
        assert all(o[1]<o[2]=='5' and min(o[4:])=='1' for o in orders if o[3]=='6')
        assert all(o in REPRESENTATIVES or o[:4]+o[5]+o[4] in REPRESENTATIVES for o in orders)
        total+=1
        ties+=len(orders)>1
        if total<=3 or total>22:
            vals={o:likelihood(o,(0,)+a)[0] for o in ORDERS}
            assert max(vals.values())==top
            assert tuple(o for o in ORDERS if vals[o]==top)==orders
    a=(0,)+next(data())
    def score(o):
        return likelihood(o,a)[0]
    loss=score('362415')-score('236415')
    assert Q(6943,10**9)<loss<Q(6944,10**9)
    assert score('345621')>score('362415')
    assert ties>0
    print(f'[PASS] {total} full 720-order checks, {ties} tied profiles, 9 direct likelihood scans, second-position obstruction')

if __name__=='__main__':
    main()
