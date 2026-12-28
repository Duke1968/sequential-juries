"""Exact six-observation diagnostics, independent of the inequality checks."""
import sys
from fractions import Fraction as Q
from itertools import permutations
from random import Random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import advance,root

def value(o):
    x=o[0].as_integer_ratio()
    u=Q(1,2)+o[0]/4
    states=root(x)
    for i,v in enumerate(o[1:],2):
        states,g=advance(states,v.as_integer_ratio(),i)
        u+=g
    return u

def profiles():
    rng=Random(7123536)
    for j in range(300):
        lo=rng.randrange(1,995) if j%3 else rng.randrange(650,995)
        mid,hi=sorted(rng.sample(range(max(lo+1,650),1001),2))
        d,c=sorted(rng.sample([i for i in range(560,1001) if i not in (lo,mid,hi)],2))
        B=2000 if j%2 else rng.randrange(2000,2590)
        for den in (B+1,200000):
            yield tuple(Q(k,den) for k in (lo,mid,hi,B,c,d))
    for den in (2001,2500,5000,100000):
        for n in (1,100,162,325,345,490,580,649):
            yield tuple(Q(k,den) for k in (n,650,1000,2000,999,998))
        a,b,C,c,d=[Q(k,den) for k in (650,1000,2000,999,998)]
        r=(b+a/2)/(2+(a/2)*(b-a/2))
        for step in (-1,0,1):
            yield tuple(sorted([a,b,r+step*Q(1,10**10)]))+(C,c,d)

def run():
    n=0
    for sample in profiles():
        x,y,z,B,c,d=sample
        best=value(sample)
        for row in permutations((x,y,z)):
            if row==(x,y,z):continue
            i,j,k=row
            seq=row+sample[3:]
            assert value(seq)<best,(sample,row)
            if i>j:
                assert value(seq)<value((j,i,k)+sample[3:]),(sample,row,'pair')
            n+=1
    print('[PASS]',n,'rational six-observation comparisons including copying thresholds')
if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
