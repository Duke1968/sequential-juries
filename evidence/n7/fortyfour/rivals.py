"""Competing comparisons for the remaining i=2 middle-first suffix."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
sys.path[:0]=[str(Path(__file__).resolve().parents[2]),str(Path(__file__).resolve().parents[1]/'core')]
from exact import rho,joint,winners
from select_order import k
from copy_slots import informative
from n7.five_last.witnesses import likelihood

def run():
    if not __debug__:raise RuntimeError('assertions required')
    old,promotion,sorting,ado='2456130','3456120','2456310','3456210'
    rows=[
        ((290,291,400,402,626,627,1000),100000,sorting,Q(26,10**9)),
        ((3190,3192,3984,3990,6154,6155,10000),1000000,sorting,Q(5,10**10)),
        ((2667,2735,2798,2801,7244,7247,10000),23000,promotion,Q(18,10**7))]
    for i,(row,D,top,gap) in enumerate(rows):
        a=tuple(Q(k0,D) for k0 in row)
        u,b,x,c,y,H,M=a
        assert 2*c<=M<2*y and 13*H>8*M and b>k(-k(k(-x/2,y),H),M)
        if i==1:assert 5*b==4*c
        r={o:rho(a,o) for o in (old,promotion,sorting,ado)}
        assert all(joint(a,o)==v==likelihood(o,a)[0] for o,v in r.items())
        assert informative(a,old)==old
        assert r[old]>gap+(r[promotion] if i<2 else max(r[sorting],r[ado]))
        names,v=winners(a,106)
        assert tuple(names)==(top,) and v==r[top]
        assert v>max(likelihood(o,a)[0] for o in permutations('123456'))
        print('[PASS] 2456130 comparison',i+1,'unique winner',top,'B7>B6',flush=True)

if __name__=='__main__':run()
