"""Exact seven-vote checks including herding thresholds and repeated-ability limits."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import root,advance,joint


def value(row):
    first=row[0]
    states=root(first.as_integer_ratio())
    val=Q(1,2)+first/4
    for i,v in enumerate(row[1:],2):
        states,gain=advance(states,v.as_integer_ratio(),i)
        val+=gain
    return val


def profiles():
    rng=Random(40207)
    for j in range(128):
        e,d,x,y,c=sorted(rng.sample(range(1,1000),5))
        if j%3==0:
            d=rng.randrange(730,780)
            e=d-1
            x=d+1
            c=rng.randrange(909,940)
            y=rng.randrange(x+1,c)
        if j%3==1:
            e,d,x,y=sorted(rng.sample(range(1,250),4))
            c=rng.randrange(560,1000)
        C=rng.choice((2000,2001,2025,2300,2500,2875,3100))
        denominator=rng.choice((C+1,5000,100000,10**9))
        seq=tuple(Q(i,denominator) for i in (x,y,1000,C,c,d,e))
        yield 'regular',seq
        if j%8==0:
            yield 'd=x',seq[:5]+(seq[0],seq[6])
    def K(v,w):
        return (w+v)/(2+v*(w-v))
    for den in (201,500,50000):
        for i in (-1,1):
            for j in (-1,1):
                x,y,p,C,c,d,e=(Q(v,den) for v in (36,45,100,200,99,33,16))
                k=K(-K(j*K(i*x/2,y),p),C)
                assert y<k<p
                yield 'fifth',(x,y,p,C,k,d,e)
                if k<c:
                    L=K(-k,c)
                    if 0<L<x:
                        yield 'sixth',(x,y,p,C,c,L,L/2)
                        if L<d:
                            yield 'seventh',(x,y,p,C,c,d,K(-L,d))


def check():
    counts={}
    for label,row in profiles():
        x,y,p,C,c,d,e=row
        assert 0<e<d<=x<y<c<p and 2*p<=C<1
        better=x,c,p,C,y,d,e
        before,after=value(row),value(better)
        assert after>before,(row,after-before)
        counts[label]=counts.get(label,0)+1
        if label=='regular' and counts[label]<=12:
            abilities=tuple(sorted(row))
            assert before==joint(abilities,'2356410') and after==joint(abilities,'2456310')
    assert all(counts[name]>0 for name in ('regular','d=x','fifth','sixth','seventh'))
    print('[PASS]',sum(counts.values()),'exact second-fifth comparisons',counts)


if __name__=='__main__':
    try:
        if not __debug__: raise RuntimeError('enable assertions')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
