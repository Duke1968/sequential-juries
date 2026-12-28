"""Exact diagnostics on the truncated five-voter problem. Not a proof over a grid."""
from fractions import Fraction as Q
from itertools import permutations, combinations
from pathlib import Path
from random import Random
import sys
base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base/'core'),str(base/'pair')]
from exact import advance, root, winners
from rule import tree, solve

orders=tuple(map(''.join,permutations('23456')))
candidates=('34562','24563')

def value(a,o):
    x,y,z,c,e=(a[int(j)-2] for j in o)
    v=Q(1,2)+x/4
    states=root(x.as_integer_ratio())
    for i,w in enumerate((y,z,c,e),2):
        states,gain=advance(states,w.as_integer_ratio(),i)
        v+=gain
    return v

def profiles():
    yield (995,996,997,1000,2000),20000,'24563'
    yield (8,9,10,11,22),300,'34562'
    for row in combinations(range(1,9),4):
        for den in (2*row[-1]+1,256):
            yield row+(2*row[-1],),den,''
    rng=Random(31871)
    for i in range(70):
        r=sorted(rng.sample(range(1,61),4))
        m=2*r[-1]+rng.randrange(2*r[-1])
        yield tuple(r+[m]),rng.choice([m+1,2*m,10000]),''
    # Cluster near the weak-vote limit and at the equality boundary.
    for j in (2,4,8,16,32):
        n=10**j
        for d in (2*n+1,10*n,10*n*n):
            yield (n-5,n-4,n-1,n,2*n),d,''

def check():
    seen=set()
    for i,(row,den,want) in enumerate(profiles()):
        a=tuple(Q(k,den) for k in row)
        scores={o:value(a,o) for o in orders}
        top=max(scores.values())
        names=tuple(o for o in orders if scores[o]==top)
        assert all(o in candidates for o in names),(a,names)
        if want:
            assert names==(want,),(a,names)
            assert any(len(h)==4 for h in tree([a[int(j)-2] for j in want])[3])
            profile=(Q(1,10**15),Q(2,10**15))+a
            answer=solve(profile)
            assert answer is not None and answer==winners(profile)
            assert answer[1]==top and want+'01' in answer[0] and want+'10' in answer[0]
        seen.update(names)
        for o in set(names)|set(orders[i%11::31]):
            assert tree([a[int(j)-2] for j in o])[1]==scores[o],(a,o)
        for o in orders:
            if o[3]!='6':continue
            x,y,z,c,e=o
            if x>y:
                alt=y+x+z+c+e
            elif y>z:
                w=a[int(x)-2]/2
                b=a[int(y)-2]
                if a[int(z)-2]>(b+w)/(2+w*(b-w)):
                    alt=x+z+y+c+e
                else:
                    alt=''.join(sorted(x+z))+y+c+e
            elif z<e:
                alt=x+y+e+c+z
            elif y<e:
                alt=x+e+z+c+y
            else:continue
            assert scores[alt]>scores[o],(a,o,alt)
    assert seen.issuperset(['34562','24563'])
    print('[PASS]',i+1,'exact scans of all 120 five-vote orders, conditional exchanges and posterior cross-checks')

if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
