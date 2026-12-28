"""State likelihoods on every permutation of the five strongest."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'five'),str(root/'core')]
from verify import joint_five
from exact import joint
from select_five import solve

def examples():
    yield (1,3,6,8,13),'34562'
    yield (12,14,15,16,26),'24563'
    for c in (26,27,28,30,32):
        for trip in [(1,2,3),(1,8,15),(9,10,15),(11,14,15),(13,14,15)]:
            yield trip+(16,c),None

def tests():
    if not __debug__:raise RuntimeError('assertions disabled')
    orders=tuple(''.join(s) for s in permutations('23456'))
    n=direct=0
    for row,expected in examples():
        for den in ((100,) if expected else (row[-1]+1,10000)):
            a=(Q(1,10**60),Q(2,10**60))+tuple(Q(j,den) for j in row)
            scores={o:joint_five(tuple(a[int(j)] for j in o),True) for o in orders}
            best=max(scores.values())
            top={o for o in orders if scores[o]==best}
            assert solve(a[2:])==(tuple(sorted(top)),Q(1,2)+best),(a,top)
            assert top<={'34562','24563'},(a,top)
            if expected:assert top=={expected},(a,top)
            if a[3]*32>=15*a[5]:
                assert scores['24563']>scores['23564'],a
                direct+=1
            for o in top:
                assert joint(a,o+'10')==Q(1,2)+best,(a,o)
            n+=1
    print('[PASS]',n,'five-voter scans,',n*120,'state likelihoods,',direct,'exchanges')

if __name__=='__main__':
    try:tests()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)

