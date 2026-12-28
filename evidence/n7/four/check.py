"""Independent checks for ordered first four and the two middle permutations."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
import select_order as selector
from exact import scores,joint,rho

FOUR={'3456210','2456310','2356410','3456120'}

def profiles():
    # Strict winners at the lowest ratio, plus another strict 2356410 profile.
    for mult,nums in ((57,(74,80,91,98,99,100,175)),(23,(57,60,69,85,98,100,175)),
                      (57,(78,80,82,90,93,100,175)),(1,(70,74,76,98,99,100,175)),
                      (1,(700,740,760,990,995,1000,1820))):
        yield tuple(Q(mult*x,10000 if nums[-1]==175 else 100000) for x in nums)
    rng=Random(3936)
    for C in (Q(13,8),Q(27,16),Q(174999,100000),Q(7,4),Q(9,5),Q(15,8),Q(19999,10000)):
        for j in range(8):
            p=rng.choice((Q(1,10**4),Q(99999,100000)/C,Q(1,3)))
            low=rng.choice((1,480,610,900))
            yield tuple(p*n/1000 for n in sorted(rng.sample(range(low,1000),5)))+(p,C*p)
        p=Q(1,10)
        k=lambda v,d:(v+d)/(2+p*p*v*(d-v))
        # Force tied-history equality at b in the 2456 prefix.
        x,c,y=Q(84,100),Q(90,100),Q(98,100)
        r=k(-k(k(-x/2,y),1),C)
        assert r<x
        for shift in (-1,0,1):
            b=r+Q(shift,10**8)
            yield tuple(z*p for z in (b/2,b,x,c,y,1,C))
        # Unanimous dissent with fifth-position copying at equality.
        k0=k(-k(k(c/2,y),1),C)
        yield tuple(z*p for z in (k0/3,2*k0/3,k0,c,y,1,C))

def audit():
    seen=set()
    count=ties=0
    for row in profiles():
        ranges=dict(scores(row,100))
        assert len(ranges)==5040
        f=max(ranges.values())
        finalists={o:joint(row,o) for o,g in ranges.items() if g+35>f}
        best=max(finalists.values())
        winners=tuple(sorted(o for o,r in finalists.items() if r==best))
        calls=[]
        def counted(a,o):
            calls.append(o)
            return rho(a,o)
        try:
            selector.rho=counted
            names,v,stats=selector.four_orders(row)
        finally:selector.rho=rho
        assert len(calls)==4 and set(calls)==FOUR and stats['scored']==4
        assert (names,v)==(winners,best)==selector.solve(row)[:2],(row,names,winners)
        assert all(o[:4] in ('3456','2456','2356') for o in names)
        assert selector.four_orders(row,False)[0][0] in winners
        if count<4:seen.update(names)
        ties+=len(names)>1
        count+=1
    assert seen==FOUR
    print('[PASS]',count,'complete scans,',ties,'with ties, four exact scores each, all four strict winners')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions disabled')
    audit()
