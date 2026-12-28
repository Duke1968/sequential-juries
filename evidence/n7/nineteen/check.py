"""Independent nineteen-order table and full tie scans."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import sys
sys.path[:0]=[str(Path(__file__).resolve().parents[2]),str(Path(__file__).resolve().parents[1]/'core')]
from exact import scores,rho,joint,ORDERS
from select_order import solve,SEEDS,_opening_allowed,_tail_allowed
from copy_slots import informative
from n7.r4small.check import cases

def table():
    pool={'2456310','3456210','3456120','3465210','3465120','2465310','2465130'}
    for i,j in combinations('0123',2):
        for z in '45':
            first=i+j+z+'6'
            pool.add(first+''.join(sorted(set('0123456')-set(first),reverse=True)))
    return pool

def profiles():
    yield from cases()
    for M in (Q(1,200),Q(999,1000)):
        for h in (Q(13,16),Q(27,32),Q(9,10)):
            for u in (-1,0,1):
                z=h+Q(u,10**7)
                w=(z+1)/2
                yield tuple(M*x for x in (Q(1,8),Q(1,4),Q(3,8),Q(1,2),z,w,1))
    yield tuple(Q(v,10**8) for v in (85953,85968,85975,499996,812501,812521,1000000))
    for a,d in [((290,291,400,402,626,627,1000),10**5),
                ((3190,3192,3984,3990,6154,6155,10000),10**6),
                ((2667,2735,2798,2801,7244,7247,10000),23000)]:
        yield tuple(Q(v,d) for v in a)

def check():
    if not __debug__:raise RuntimeError("assertions required")
    n=ties=zero=0
    pool=table()
    assert len(pool)==19 and pool&set(SEEDS)==set(SEEDS)-{'3564210','4563210'}
    for a in profiles():
        M=a[-1]
        assert 2*a[3]<=M<2*a[4]
        third=16*a[5]>13*M and 3*a[4]>2*M
        words={o for o in pool if o[3]=='6' or third}
        assert len(words)==15+4*third
        raw=dict(scores(a,94))
        assert len(raw)==5040
        floor=max(raw.values())
        exact={o:rho(a,o) for o,v in raw.items() if v+35>floor}
        best=max(exact.values())
        win={o for o,r in exact.items() if r==best}
        assert win&words and all(joint(a,o)==best for o in win)
        lists={informative(a,o) for o in win}
        assert lists=={informative(a,o) for o in win&words}
        for o in ORDERS:
            if o[5]<o[6] or o[2]!='6' and o[3]!='6':continue
            if _opening_allowed(a,o[:4],''.join(sorted(o[4:]))) and _tail_allowed(a,o[:4],o[4:]):
                assert o in words,(o,a)
        got,value,stats=solve(a,28)
        assert set(got)==win and value==best and stats['scored']<=len(words),(a,win,got)
        n+=1
        ties+=len(win)>1
        zero+=all(len(o)==7 for o in lists)
    print('[PASS]',n,'unrestricted scans, 19 ranks,',ties,'tied,',zero,'only seven-informative winners')

if __name__=='__main__':check()
