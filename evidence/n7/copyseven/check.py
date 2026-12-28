"""Exact pointwise comparisons at thresholds and near the critical box corners."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint, rho


def threshold(v,b):
    return (b+v)/(2+v*(b-v))


def compare(x,y,z,C,suffix):
    row=tuple(sorted((x,y,z,C)+suffix))
    assert len(set(row))==7 and 0<row[0]<row[-1]<1
    b=max(suffix)
    if z>=threshold(-x/2,y):
        i,j,l,u=sorted([x,y,z,b])
    else:
        i=z
        j,l,u=sorted([x,y,b])
    alt=(j,l,u,C,i)+tuple(r for r in suffix if r!=b)
    old=(x,y,z,C)+suffix
    def order(seq):
        return ''.join(str(row.index(v)) for v in seq)
    initial=order(old)
    better=order(alt)
    assert rho(row,initial)<rho(row,better),(row,initial,better)


def check():
    # Sorting the triple alone can fail even when z is active after a split.
    row=tuple(Q(n,10**6) for n in (80,81,200,140000,198000,200000,400000))
    x,z,y,e,c,d,C=row
    assert threshold(-x/2,y)<z<threshold(x/2,y)
    loss=joint(row,'0216453')-joint(row,'0126453')
    assert 123667 < loss*10**12 < 123668
    compare(x,y,z,C,(c,d,e))
    rng=Random(739154)
    n=eq=0
    for j in range(36):
        Cnum=2000 if j%3 else rng.randrange(2001,2751)
        den=(Cnum+1,4000,10**5,10**9)[j%4]
        C=Q(Cnum,den)
        a=rng.choice([1,2,405,575,735,950,995,999])
        if j%2:
            x,y=Q(a,den),Q(1000,den)
            tail=[v for v in (1,525,625,760,965,990,998,999) if v!=a]
            suffix=tuple(Q(v,den) for v in rng.sample(tail,3))
        else:
            x,y=Q(a,den),Q(999,den)
            if x==y:x=Q(998,den)
            tail=[v for v in (1,2,650,750,900,996,997) if Q(v,den)!=x]
            suffix=tuple(Q(v,den) for v in rng.sample(tail,2)+[1000])
        low=threshold(-x/2,y)
        high=threshold(x/2,y)
        for z in [low/2,low,low+(high-low)/10**7,(low+high)/2,high]:
            if z in suffix or z==x:continue
            for s in permutations(suffix):
                compare(x,y,z,C,s)
                n+=1
                eq+=z==low or z==high
    assert n>=1000 and eq>=400
    print('[PASS]',n,'exact copying comparisons,',eq,'at thresholds, and one fixed-suffix counterexample')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
