"""Exact stopped-tree diagnostics independent of the interval certificate."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint


def check():
    rng=Random(6135207)
    counts=[0]*4
    def test(x,y,C,b,c,a,p):
        old=(x,y,1,C,b,c,a)
        new=(c,y,1,C,b,x,a)
        row=tuple(sorted(p*z for z in old))
        assert len(set(row))==7 and 0<x<b<c<y<1 and 0<a<b
        def val(order):
            return joint(row,''.join(str(row.index(p*z)) for z in order))
        assert val(new)>val(old),(old,p)
        counts[(x<a)+2*(b<Q(9,16))]+=1
    for j in range(160):
        C=rng.choice([Q(2),Q(5,2),Q(rng.randrange(2000,2500),1000)])
        p=1/(C+Q(1,10000)) if j%3==0 else Q(1,rng.choice([4,10,10000]))
        y=Q(rng.choice([9999,9995,9500,7000,5000,1000]),10000)
        step=lambda:Q(rng.choice([4000,7000,8200,9000,9990,9999]),10000)
        c=y*step()
        b=c*step()
        x=b*step()
        a=b*Q(rng.choice([100,5000,8800,9998,99999]),100000)
        test(x,y,C,b,c,a,p)
    # Exact copying thresholds on the unanimous and tied branches.
    for sign in (1,-1):
        x,y,C,c,p=map(Q,('.55','.97','2','.93','.1'))
        K=lambda v,w:(w+v)/(2+p*p*v*(w-v))
        k=K(-K(K(sign*x/2,y),1),C)
        for shift in (-1,0,1):
            b=k+Q(shift,10**9)
            test(x,y,C,b,c,b*Q(99,100),p)
    # The analogous exchange of x,b fails. The first-sixth exchange succeeds.
    row=tuple(Q(i,10**6) for i in (119,932,935,936,939,1000,2000))
    assert joint(row,'2456130')<joint(row,'1456230')<joint(row,'3456210')
    # Removing x<b from the theorem fails.
    row=tuple(Q(i,10**6) for i in (570,575,995,998,999,1000,2000))
    assert joint(row,'2456130')>joint(row,'3456120')
    assert min(counts)>0
    print('[PASS]',sum(counts),'exact first-sixth comparisons, including',counts[1]+counts[3],
          'with x<a, and two exact obstructions')


if __name__=='__main__':
    try:
        if not __debug__: raise RuntimeError('assertions disabled')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
