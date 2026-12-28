"""Independent finite tests of the high-ability shortlist against all 5040 orders."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'core'))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.v3quarter.choose import choose, shortlist
from exact import scores, joint
from select_order import solve
from last_high import four, three, audit
from one_weak import profiles as weak
from copy_slots import informative

def profiles():
    rng = Random(914552)
    for M in (Q(1,1000),Q(1,4),Q(5,6),Q(1023,1024)):
        for u in (640,672,688,740,882,1018):
            for v in ((513,514,515,516,517,u),
                      (513,544,571,593,610,u),
                      (u-5,u-4,u-3,u-2,u-1,u)):
                yield tuple(M*k/1024 for k in (*v,1024))
        for j in range(10):
            v = sorted(rng.sample(range(513,1024),6))
            yield tuple(M*k/1024 for k in (*v,1024))
        for j in (-1,0,1):
            yield tuple(M*k/1536 for k in (769,790,812,933,1000,1024+j,1536))

def check():
    if not __debug__:
        raise RuntimeError('assertions disabled')
    for q,seq in enumerate((profiles(),weak())):
        audit(q)
        n=ties=short=0
        for a in seq:
            assert sum(2*x<=a[-1] for x in a)==q
            pool = four if 2*a[6]>=3*a[5] else four|three
            tab = dict(scores(a,112))
            assert len(tab)==5040
            floor = max(tab.values())
            opt = {o:joint(a,o) for o,v in tab.items() if v+35>floor}
            best = max(opt.values())
            winners = {o for o,v in opt.items() if v==best}
            assert winners & pool,(a,winners)
            assert all(len(informative(a,o))<7 for o in winners-pool)
            names,value,stats = solve(a)
            assert set(names)==winners and value==best,(a,winners,names)
            assert stats['scored']<=len(pool) and set(shortlist(a))==pool
            winner, val = choose(a)
            assert val==best and winner in winners
            n+=1
            ties+=len(winners)>1
            short+=len(pool)==3
        print(f'[PASS] q={q}, {n} complete scans, {short} with 3 scores, {ties} tied',flush=True)

if __name__=='__main__':
    check()
