"""Exhaustive rational tests of four representatives on the half-scale region."""
from fractions import Fraction as Q
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores, rho, joint
from select_order import FOUR, four_orders, ten_openings, solve

UNIQUE={
    '3456210':(1405,1530,2922,4210,4710,7769,10000),
    '2456310':(3585,3658,4328,4933,4995,7654,10000),
    '2356410':(2722,2953,2998,3749,3925,8700,10000),
    '3456120':(2842,2962,3004,3225,4748,6790,10000),
}

def examples():
    for winner,s in UNIQUE.items():
        yield tuple(Q(x,100000) for x in s),winner
    for M in (Q(1,10**5),Q(1,2),Q(99999,100000)):
        for h in (Q(8,13),Q(8,13)+Q(1,10**6),Q(4,5),Q(999,1000)):
            H=M*h
            for digits in ((3,7,27,40,49),(1,2,3,4,5),(26,28,34,35,50),(46,47,48,49,50)):
                yield tuple(M*i/100 for i in digits)+(H,M),None
        # The promotion/sorting boundary, with x between b and c.
        for j in (-1,0,1):
            yield tuple(M*i/10**6 for i in (120000,320000+j,370000,400000,500000,970000,1000000)),None
        # Exact fifth-vote herding on +--+ and both sides of the threshold.
        k=lambda v,h:(v+h)/(2+v*(h-v))
        x,y,H=M*47/100,M/2,M*9/10
        r=k(-k(k(-x/2,y),H),M)
        for j in (-1,0,1):
            b=r+j*M/10**8
            assert 0<b<x
            yield (b/2,b,x,(x+y)/2,y,H,M),None

def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    n=ties=unique=0
    assert set(FOUR)==set(UNIQUE)
    for a,goal in examples():
        raw=dict(scores(a,bits=110))
        assert len(raw)==5040
        floor=max(raw.values())
        value={o:rho(a,o) for o,v in raw.items() if v+35>floor}
        best=max(value.values())
        winners=tuple(sorted(o for o,v in value.items() if v==best))
        if goal:
            assert winners==(goal,),(a,winners,goal)
            unique+=1
        n+=1
        ties+=int(len(winners)>1)
        assert all(joint(a,o)==best for o in winners)
        for fn,limit in ((four_orders,4),(ten_openings,20),(solve,4)):
            names,score,stats=fn(a)
            assert (names,score)==(winners,best) and stats['scored']<=limit,(fn,a,names,winners,stats)
            one,score,stats=fn(a,all_ties=False)
            assert len(one)==1 and one[0] in names and score==best and stats['scored']<=limit
    assert unique==4 and ties
    print('[PASS]',n,'full scans,',ties,'ties,',unique,'distinct unique representatives, three selectors')

if __name__=='__main__':
    check()
