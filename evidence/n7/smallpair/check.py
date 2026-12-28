"""Exact adversarial diagnostics for the small-pair comparison."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint, rho

Y = Q(12,17)


def cases():
    # Near the limiting equality of the first five abilities. Exercise
    # both ways of selecting y, several scales and exact rational changes.
    for n in (10**3,10**6):
        e = Q(1,n)
        for y in (Y, Q(27,40), Q(2,3)):
            for h in (Y+e, Q(3,4), Q(3,4)+e, 1-e):
                for y_rank in (2,3):
                    prefix = (1,y_rank)
                    others = (y,y+e/2) if y_rank==2 else (y-e/2,y)
                    row = (y-2*e,y-e)+others+(h,Q(1),Q(2))
                    yield row, prefix, Q(1,16)
    # Exact endpoints of the analytical region and both neighbors.
    for i in (-1,0,1):
        for j in (-1,0,1):
            for k in (-1,0,1):
                x = Q(61,100)+Q(i,10**5)
                y = Q(27,40)+Q(j,10**5)
                h = Q(3,4)+Q(k,10**5)
                yield (x/4,x,y,Q(7,10),h,Q(1),Q(2)), (1,2), Q(1,500)
    rng = Random(501722)
    for _ in range(160):
        x,y = sorted(Q(r,17000) for r in rng.sample(range(1,12001),2))
        while True:
            a,b = (Q(r,17000) for r in rng.sample(range(1,16999),2))
            h = Q(rng.randrange(12001,17000),17000)
            if len({x,y,a,b,h})==5 and max(x,y,a,b)<h and max(a,b,y)>=Q(10,17):
                break
        C = rng.choice((Q(2),Q(2001,1000),Q(12,5),Q(5,2)))
        row = tuple(sorted((x,y,a,b,h,Q(1),C)))
        scale = rng.choice((Q(1,10**4),Q(1,6),Q(999,1000)/C))
        yield row, (row.index(x),row.index(y)), scale


def run():
    if not __debug__:
        raise RuntimeError('enable assertions')
    count = hand = dual = 0
    for row,(i,j),p in cases():
        x,y = row[i], row[j]
        assert 0<x<y<=Y<row[4] and row[3]>=Q(10,17) and row[6]>=2*row[5]==2
        a = tuple(p*v for v in row)
        prefix = str(i)+str(j)+'56'
        tails = [''.join(t) for t in permutations(s for s in '01234' if s not in prefix)]
        assert len(tails)==6
        ado = rho(a,'3456210')
        values = {prefix+w:rho(a,prefix+w) for w in tails}
        best = max(values,key=values.get)
        assert values[best]<ado, (row,p,prefix,best)
        if count%9==0:
            assert joint(a,'3456210')==ado
            assert all(joint(a,o)==v for o,v in values.items())
            dual += 7
        count += 1
        hand += x>=Q(61,100) and y>=Q(27,40) and row[4]<=Q(3,4)
    assert 0<hand<count
    print('[PASS]',count,'small-pair comparisons x six suffixes,',hand,
          'analytical-region profiles,',dual,'independent likelihood scores')


if __name__=='__main__':
    try:
        run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
