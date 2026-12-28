"""Independent equality and necessity checks at fixed fourth-ability ratio."""
from pathlib import Path
from itertools import permutations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import Q,scores,joint
from select_order import solve

def tests():
    names=tuple('3456'+''.join(s) for s in permutations('012'))
    n=m=0
    for C in (Q(7,4),Q(9,5),Q(15,8),Q(31,16),2-Q(1,10**5)):
        q=(8*C-6)/17
        for p in (Q(1,1000),Q(999,1000)/C):
            for x in (q,q/2):
                for h in ((1+x)/2,Q(999,1000)):
                    a=tuple(p*v for v in (x/4,x/2,999*x/1000,x,h,1,C))
                    values=dict(scores(a,100))
                    assert len(values)==5040
                    f=max(values.values())
                    exact={o:joint(a,o) for o,v in values.items() if v+35>f}
                    best=max(exact.values())
                    assert tuple(sorted(o for o in exact if exact[o]==best))==names,(a,'ties')
                    got,r,stats=solve(a)
                    assert got==names and r==best and stats['fourth_limit']==1
                    assert solve(a,all_ties=False)[:2]==(('3456210',),best)
                    n+=1
        for gap in (Q(1,100),Q(1,10000),Q(1,10**7)):
            x=q+gap
            p=gap/20
            a=tuple(p*v for v in (x-3*p,x-2*p,x-p,x,1-p,1,C))
            assert joint(a,'3456021')>joint(a,'3456012'),(a,'sharpness')
            m+=1
    print('[PASS] fourth-ability rule below two,',n,'complete scans,',m,'sharpness comparisons')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions disabled')
    tests()
