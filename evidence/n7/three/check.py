"""Full-scan audit of the three-order rule, with strict witnesses and tie tests."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import permutations
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,rho,joint
import select_order as selector

THREE={'3456210','2456310','3456120'}
WITNESSES=[
 ('3456210',(100,768,769,895,896,1000,2000),100000),
 ('2456310',(742,747,827,897,986,1000,2000),10000),
 ('3456120',(9800,9996,9997,9998,9999,10000,23000),23923),
]


def cases():
    for want,row,den in WITNESSES:
        yield want,tuple(Q(i,den) for i in row)
    for row,den in [((688,689,938,978,999,1000,2000),10**7),
                    ((688,689,850,860,999,1000,2000),10**7),
                    ((119,932,935,936,939,1000,2000),10**6),
                    ((1,2,995,996,997,1000,2000),20000),
                    ((1,2,8,9,10,11,22),300),
                    ((1,2,120,121,122,170,340),341),
                    ((1,2,119,120,121,170,340),341)]:
        yield None,tuple(Q(i,den) for i in row)
    # Exact equality of b with the least live tied magnitude, and both sides.
    def K(v,h):return (v+h)/(2+v*(h-v))
    for p in (Q(1,10**4),Q(2,5)):
        x,c,y,C=9*p/10,95*p/100,99*p/100,2*p
        r=K(-K(K(-x/2,y),p),C)
        assert r<x
        for j in (-1,0,1):
            b=r+j*p/10**9
            yield None,(b/3,b,x,c,y,p,C)
    # Shared ratio boundary, then scales approaching a collapsed upper cluster.
    for p in (Q(1,10**4),Q(1,4),Q(49,100)):
        c=96*p/100
        for j in (-1,0,1):
            b=c*(Q(17,20)+Q(j,10**8))
            yield None,(b*(1-Q(1,10**7)),b,9*p/10,c,99*p/100,p,2*p)
    rng=Random(771452)
    for i in range(12):
        m=10**6
        C=rng.choice([2*m,2*m+1,2203210,2459999,2460000,2500000,4000000])
        den=rng.choice([C+1,5*m,10**10])
        row=sorted(rng.sample(range(m-rng.choice([100,200000,400000,999999]),m),5))
        yield None,tuple(Q(v,den) for v in row+[m,C])


def run():
    if not __debug__:raise RuntimeError('enable assertions')
    count=dual=0
    sizes=set()
    for want,row in cases():
        assert row[6]>=2*row[5] and all(x<y for x,y in zip(row,row[1:]))
        seen=[]
        def tap(a,o):
            seen.append(o)
            return rho(a,o)
        try:
            selector.rho=tap
            got,score,stats=selector.three_orders(row)
        finally:
            selector.rho=rho
        assert set(seen)==THREE and len(seen)==stats['scored']==3
        assert selector.solve(row)[:2]==(got,score)
        H=dict(scores(row,100))
        assert len(H)==5040
        high=max(H.values())
        finalists={o for o,v in H.items() if v+35>high}
        all_tails={p+''.join(s) for p,t in [('2456','013'),('3456','012')] for s in permutations(t)}
        table={}
        for o in finalists|all_tails:
            z=joint(row,o)
            assert z==rho(row,o) and H[o]<=z*(1<<100)<H[o]+35,(row,o)
            table[o]=z
        exact=tuple(sorted(o for o,v in table.items() if v==max(table.values())))
        assert exact==got and max(table.values())==score,(row,exact,got)
        assert not want or got==(want,), (row,want,got)
        sizes.add(len(got))
        dual+=len(table)
        count+=1
    assert min(sizes)==1 and max(sizes)>=4
    print('[PASS]',count,'unrestricted 5040-order scans,',dual,'dual exact scores, 3 strict witnesses and 3 calls including all ties')


if __name__=='__main__':
    try:run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
