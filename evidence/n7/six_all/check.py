"""Cross-check ranks, capacities and all ties with a complete score scan."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from math import prod
import sys
here=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(here/'core'),str(here/'single')]
from exact import RANKS, winners, joint
from copy_slots import informative, placements, expand
from select_order import solve
from verify import examples
from rule import _value
from check import likelihood

def cases():
    for name,row,den in examples:
        yield tuple(Q(j,den) for j in row)
    for row in [(1,2,4,8,16,32,64),(1,2,3,4,11,31,32),
                (2,5,9,10,11,12,14),(2,7,9,10,13,16,26),
                (1,11,12,13,14,15,18),(1,2,3,40,43,44,55),
                (1,4,5,14,35,49,50),(1,2,3,4,5,6,7)]:
        yield tuple(Q(j,row[-1]+7) for j in row)
    for top in [(1,2,3,4,5,6),(2,7,12,13,16,26),(75,76,77,78,79,80),
                (1,5,10,12,14,15),(1,8,9,13,14,15),(1,2,3,4,5,10)]:
        for n in (1,2):
            yield tuple(map(Q,([Q(j,10**7) for j in range(1,n+1)]+
                         [Q(j,top[-1]+9) for j in top[n-1:]])))
    for s in (100,10000):
        yield tuple(Q(j,10**9) for j in (1,2,3))+tuple(
            Q(i,s+1) for i in (s//2,s//2+1,s//2+2,3*s//5))

def witness():
    a=tuple(Q(x,10**6) for x in (3370,3371,10000,10001,10002,14666))
    def score(o):return likelihood(tuple(a[int(j)] for j in o),4)[0]
    v=score('034512')
    assert score('23451')+Q(1,10**6)<v<score('13452')-Q(2,10**5)

def run():
    if not __debug__:raise RuntimeError("enable assertions")
    witness()
    seen=set()
    scanned=ties=placed=0
    for a in cases():
        result,opt=winners(a,80)
        assert solve(a,1)[:2]==(result,opt)
        groups={}
        for o in result:
            assert joint(a,o)==opt
            word=informative(a,o)
            k=len(word)
            seen.add(k)
            assert ''.join(sorted(word))==RANKS[-k:]
            if k < 7:
                assert word[0] < word[1] and word.index('6') in (2, 3)
                assert o.index('6') in (2, 3)
                if word[2] == '6':
                    assert 3*a[int(word[1])] > 2*a[-1]
                    assert 2*a[int(word[3])] > a[-1]
                if 2*a[-1] >= 3*a[-2]:
                    assert o[3] == '6'
            groups.setdefault(word,set()).add(o)
        for word,group in groups.items():
            assert set(expand(a,word))==group
            count=0
            for m,bounds in placements(a,word):
                ways=prod(sum(v<=u for v in a[:len(bounds)])-j
                          for j,u in enumerate(sorted(bounds)))
                count+=ways
                if sum(m[:-1]):placed+=ways
            assert count==len(group)
        pairs=[v.as_integer_ratio() for v in a]
        def maximum(k):
            return max(_value(tuple(pairs[i] for i in order),4)[0]
                for order in permutations(range(7-k,7)))
        vals=[maximum(k) for k in (4,5,6)]+[opt]
        assert vals==sorted(vals) and vals.index(opt)+4==min(map(len,groups))
        scanned+=1
        ties+=len(result)
    assert seen=={4,5,6,7} and placed>0,(seen,placed)
    print('[PASS]',scanned,'full rank and truncation scans,',ties,'global maximizers,',
          placed,'interleavings with an interior copier, all four lengths')
if __name__=='__main__':
    try:run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:130])
        raise SystemExit(1)
