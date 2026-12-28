"""Audit the partition, compare optimized and direct likelihood scores, test equality."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys

base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base/'core'),str(base.parent)]
from select_order import FIVE_ORDERS,five_orders
from n7.five.verify import joint_five
from n7.five_last.witnesses import CASES

def survivors():
    pool={''.join(o) for o in permutations('23456')}
    pool={o for o in pool if '6' in o[2:4] and o[0]<max(o[1],o[3])}
    assert len(pool)==40
    fourth={o for o in pool if o[3]=='6'}
    third=pool-fourth
    assert len(third)==16
    inc={o for o in fourth if o[0]<o[1]<o[2]}
    assert len(inc)==4 and '23465' in inc
    inc.remove('23465')
    for o in tuple(third):
        x,y,_,w,e=o
        if (w>max(x,y) and e>min(x,y) or
            y<x<w and e<y or
            w<min(x,e) and x<y or
            x<w<y and x<e):
            third.remove(o)
    assert len(inc)==len(third)==3
    assert tuple(sorted(inc|third))==FIVE_ORDERS

def global_check(a):
    def value(o):
        return Q(1,2)+joint_five(tuple(a[int(i)-2] for i in o),True)
    scores={''.join(o):value(o) for o in permutations('23456')}
    top=max(scores.values())
    expected=tuple(o for o in scores if scores[o]==top)
    assert five_orders(a)==(expected,top),a
    return expected

def main():
    survivors()
    profiles=[]
    for o,row,d,*_ in CASES:
        a=tuple(Q(v,d) for v in row)
        assert global_check(a)==(o,)
    rng=Random(5621)
    thresholds=0
    for n in range(16):
        a=tuple(Q(v,101) for v in sorted(rng.sample(range(1,101),5)))
        profiles.append(a)
        b,c,d,h=a[1:]
        u=b/2
        for v in (c,d):
            u=(v+u)/(2+u*(v-u))
        e=(h-u)/(2-u*(h+u))
        if 0<e<b:
            profiles.append((e,b,c,d,h))
            thresholds+=1
    for row in [(1,3,6,8,13),(12,14,15,16,26)]:
        profiles.append(tuple(Q(v,100) for v in row))
    assert thresholds>0
    for a in profiles:
        global_check(a)
    print(f'[PASS] all 120 ranks covered, {len(profiles)+len(CASES)} exact five-vote scans, {thresholds} final copying equalities')

if __name__=='__main__':
    main()
