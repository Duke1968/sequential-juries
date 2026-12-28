"""Independent likelihood tests of the three-ratio boundary."""
from pathlib import Path
from itertools import permutations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import Q,scores,joint
from select_order import solve

def tests():
    names=tuple('3456'+''.join(s) for s in permutations('012'))
    n=m=0
    for C in (Q(13,8),Q(27,16),Q(7,4),Q(19,10),Q(2),Q(11,5),Q(5,2),Q(11,4)):
        h=(8*C-4)/19
        for s in (Q(1,1000),Q(1,2),Q(19,20)):
            H=h+(1-h)*s
            x=(8*C-4-2*H)/17
            for p in (Q(1,1000),Q(999,1000)/C):
                a=tuple(p*v for v in (x/4,x/2,999*x/1000,x,H,1,C))
                values=dict(scores(a,100))
                assert len(values)==5040
                f=max(values.values())
                exact={o:joint(a,o) for o,v in values.items() if v+35>f}
                best=max(exact.values())
                assert tuple(sorted(o for o in exact if exact[o]==best))==names,(a,'ties')
                got,r,stats=solve(a)
                assert got==names and r==best and stats['scored']==1,(a,'selection')
                n+=1
            gap=(H-x)/100
            p=gap/20
            y=x+gap
            a=tuple(p*v for v in (y-3*p,y-2*p,y-p,y,H,1,C))
            assert joint(a,'3456021')>joint(a,'3456012'),(a,'sharpness')
            m+=1
    print('[PASS] three fixed ratios,',n,'full equality scans,',m,'strict comparisons')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions disabled')
    tests()
