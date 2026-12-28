"""Audit the four-weak-voter rank table and all tied optimizers."""
from pathlib import Path
import sys
from fractions import Fraction as Q
sys.path[:0]=[str(Path(__file__).resolve().parents[2]),str(Path(__file__).resolve().parents[1]/'core')]
from exact import ORDERS,joint,rho,scores
from select_order import SEEDS,solve,_opening_allowed,_tail_allowed
from copy_slots import informative
from n7.nineteen.check import profiles,table

def cases():
    yield from profiles()
    for row,den in [
            ((1,100,141,142,501,998,999),1000),
            ((13,14,25,32,97,99,100),1000),
            ((2021,2125,2283,4980,9648,9657,10000),40985)]:
        yield tuple(Q(v,den) for v in row)
    for t in (Q(1,40),Q(999,1000)):
        for eps in (-1,0,1):
            h=Q(eps,10**9)
            for b,c in [(Q(2,3)+h,Q(7,8)),(Q(3,4),Q(13,16)+h),
                        (Q(3,5),Q(8,13)+h),(Q(7,8),Q(7,8)+Q(1,10**9))]:
                yield tuple(t*v for v in (Q(1,8),Q(9,64)+h,Q(3,16),Q(1,2),b,c,1))

def check():
    if not __debug__:raise RuntimeError('assertions required')
    pool=table()
    assert len(pool)==19
    weak={o for o in pool if o[:2] in ('01','02','12','03','13') and o[2:4] in ('46','56')}
    assert len(weak)==10
    pool-=weak|{'2465130','2465310','2346510'}
    assert pool==set(SEEDS)-{'3564210','4563210'} and len(pool)==6
    n=ties=active=0
    for a in cases():
        M=a[6]
        assert 2*a[3]<=M<2*a[4]
        third=16*a[5]>13*M and 3*a[4]>2*M
        words={o for o in pool if o[3]=='6' or third}
        assert len(words)==4+2*third
        raw=dict(scores(a,103))
        assert len(raw)==5040
        floor=max(raw.values())
        exact={o:rho(a,o) for o,v in raw.items() if v+35>floor}
        best=max(exact.values())
        win={o for o,v in exact.items() if v==best}
        assert win&words and all(joint(a,o)==best for o in win)
        info={informative(a,o) for o in win}
        assert info=={informative(a,o) for o in win&words}
        assert all(len(informative(a,o))<7 for o in win-words)
        for o in ORDERS:
            if o[5]<o[6] or '6' not in o[2:4]:continue
            if _opening_allowed(a,o[:4],''.join(sorted(o[4:]))) and _tail_allowed(a,o[:4],o[4:]):
                assert o in words,(a,o)
        got,value,stats=solve(a,32)
        assert set(got)==win and value==best and stats['scored']<=len(words)
        n+=1
        ties+=len(win)>1
        active+=all(len(o)==7 for o in info)
    print('[PASS]',n,'full scans,',len(pool),'ranks,',ties,'with ties,',active,'only seven-informative winners')

if __name__=='__main__':check()
