"""Independent complete scans on both sides of the second-ability cutoff."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,rho,joint
from select_order import solve,ten_openings


def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    scans=ties=0
    for M in (Q(1,10**5),Q(1,2),Q(999999,1000000)):
        for n,h in enumerate((500001,615384,615385,666666,666667,750000,999998,999999,875000)):
            row=((1,10,15000,100000,500000),
                 (495000,496000,497000,498000,499999),
                 (80000,140000,315000,362000,500000))[n%3]
            a=tuple(M*i/10**6 for i in row+(h,1000000))
            values=dict(scores(a,bits=110))
            assert len(values)==5040
            floor=max(values.values())
            exact={o:rho(a,o) for o,v in values.items() if v+35>floor}
            best=max(exact.values())
            winners=tuple(sorted(o for o,v in exact.items() if v==best))
            assert all(o[2:4]=='56' and o[0]<o[1] for o in winners)
            assert all(joint(a,o)==best for o in winners)
            for fn in (ten_openings,solve):
                names,value,stats=fn(a)
                assert (names,value)==(winners,best) and stats['scored']<=20
                one,value,stats=fn(a,all_ties=False)
                assert len(one)==1 and one[0] in names and value==best
            scans+=1
            ties+=len(winners)>1
    assert 0<ties<scans
    # A weak fifth-ranked voter does not force ADO on its own.
    from exact import winners as full
    a=tuple(Q(i,10000) for i in (305,306,307,499,500,894,1000))
    assert joint(a,'0356421')>joint(a,'3456210')+Q(1,10000)
    assert full(a)[0]==('2456310',) and ten_openings(a)[:2]==full(a)
    print('[PASS]',scans,'complete scans,',ties,'tied profiles, two selectors and joint likelihoods')


if __name__=='__main__':
    check()
