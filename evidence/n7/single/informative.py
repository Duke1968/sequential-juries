"""Check the stopped comparison and candidate sets independently of opening screening."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import abilities, advance, root, winners
from rule import constants

def pattern(a,o):
    pairs=abilities(a)
    tree=root(pairs[int(o[0])])
    active='1'
    for n,j in enumerate(o[1:],2):
        tree,gain=advance(tree,pairs[int(j)],n)
        active+=str(int(gain>0))
    return active

def examples():
    for c in (26,27,28,31,32,40):
        for row in [(1,2,3,4,5),(1,2,4,14,15),(1,6,11,13,15),(9,10,12,13,14)]:
            yield tuple(Q(i,c+1) for i in row+(16,c))
    for c in (26,27,28,31,32,40):
        yield tuple(Q(i,10000) for i in (1,1100,1200,1300,1400,1600,c*100))
    for row in [(78,80,82,90,93,100,175),(74,76,98,99,100,175,310)]:
        yield tuple(Q(i,10000) for i in row)

def test():
    if not __debug__:raise RuntimeError('enable assertions')
    short=full=count=0
    for a in examples():
        top,val=winners(a,bits=100)
        B=constants(a[1:],exhaustive=True)[1]
        data={o:pattern(a,o) for o in top}
        assert (val>B)==all('0' not in p for p in data.values()),(a,data)
        reps={o for o,p in data.items() if p.endswith('0') and '01' not in p
              and o[p.count('1'):]==''.join(sorted(o[p.count('1'):],reverse=True))}
        assert bool(reps)==(val==B),(a,data)
        allowed={'3456210','2456310'}|({'2356410'} if a[6]<2*a[5] else set())
        assert reps<=allowed,(a,reps)
        count+=len(reps)
        full+=val>B
        short+=val==B
    assert short and full
    print('[PASS]',short,'profiles with a copying optimum,',full,'all-informative profiles,',count,'canonical shorter winners')

if __name__=='__main__':
    try:test()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)
