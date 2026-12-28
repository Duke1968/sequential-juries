"""One weak voter. Test the rank bound and all ties against 5,040 orders."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores, joint
from select_order import SEEDS, solve, _opening_allowed, _tail_allowed
from copy_slots import informative


def profiles():
    rng = Random(124992)
    for scale in (Q(1,1000), Q(1,4), Q(5,6), Q(1023,1024)):
        for weak in (1,511,512):
            for high in ((513,514,515,516,517), (513,514,515,516,1023),
                         (513,515,620,681,682), (513,620,683,895,896),
                         (514,759,894,896,999), (900,994,1014,1022,1023)):
                yield tuple(scale*v/1024 for v in (weak,*high,1024))
        for _ in range(10):
            row = (rng.randrange(1,513),*sorted(rng.sample(range(513,1024),5)),1024)
            yield tuple(scale*v/1024 for v in row)


def pool():
    for x,y,z,c,d in permutations('12345'):
        if x<y and z=='5' and d=='1':
            yield x+y+z+'6'+c+d+'0'
        if x<y and (c+d=='21' or (c+d=='12' and z=='5')):
            yield x+y+'6'+z+c+d+'0'


def check():
    assert __debug__
    possible=set(pool())
    assert possible==set(SEEDS)-{'3456120'} and len(possible)==7
    assert sum(o[3]=='6' for o in possible)==3
    n=ties=outside=0
    for a in profiles():
        assert 2*a[0]<=a[6]<2*a[1]
        table=dict(scores(a,112))
        assert len(table)==5040
        for o in table:
            if '6' not in o[2:4] or o[5]<o[6]:continue
            if (_opening_allowed(a,o[:4],''.join(sorted(o[4:]))) and
                    _tail_allowed(a,o[:4],o[4:])):
                assert o in possible,(a,o)
        floor=max(table.values())
        exact={o:joint(a,o) for o,v in table.items() if v+35>floor}
        best=max(exact.values())
        winners={o for o,v in exact.items() if v==best}
        assert winners & possible
        assert all(len(informative(a,o))<7 for o in winners-possible)
        found,v,stats=solve(a)
        assert set(found)==winners and v==best and stats['scored']<=len(possible)
        n+=1
        ties+=len(winners)>1
        outside+=len(winners-possible)
    print(f'[PASS] q=1, {len(possible)} words, {n} full scans, {ties} tied, {outside} tied outsiders')


if __name__=='__main__':
    check()
