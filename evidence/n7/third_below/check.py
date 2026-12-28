"""Diagnostic exact comparisons for the third-position exclusion below two."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint, scores, winners

ADO='3456210'


def cases():
    for row in [
            (1,2,3,4,5,8,14), (1,2,3,4,5,8,16),
            (1,2,3,4,5,100,175), (1,2,3,98,99,100,175),
            (1,2,97,98,99,100,175), (95,96,97,98,99,100,175),
            (4200,4300,4400,9998,9999,10000,17500),
            (5753,5754,5755,9998,9999,10000,17500),
            (1,2,9997,9998,9999,10000,17500),
            (1,2,9997,9998,9999,10000,18750),
            (1,2,9997,9998,9999,10000,19999)]:
        for den in (row[-1]+1,10**7):
            yield tuple(Q(v,den) for v in row)
    rng=Random(175999)
    for _ in range(14):
        m=10000
        C=rng.randrange(17500,20001)
        den=rng.choice([C+1,4*m,10**8])
        row=sorted(rng.sample(range(rng.choice([1,4000,9000]),m),5))
        yield tuple(Q(v,den) for v in row+[m,C])


def check():
    if not __debug__:raise ArithmeticError('assertions disabled')
    count=dual=0
    for row in cases():
        assert 7*row[5]<=4*row[6]<=8*row[5]
        vals=dict(scores(row))
        for order,v in vals.items():
            if order[2]!='6': continue
            b,*tail=sorted(order[3:],reverse=True)
            comparator=''.join(sorted(order[:2]+b)+['6']+tail)
            best=max((comparator,ADO),key=vals.get)
            count+=1
            if vals[best]<=v+35 or count%169==0:
                assert joint(row,best)>joint(row,order),(row,order,best)
                dual+=1
    # Below the theorem the sorted-triple comparator and ADO can both lose.
    a=tuple(Q(w,10**8) for w in (96,4238,4370,9998,9999,10000,16000))
    assert joint(a,'3465120')-joint(a,ADO)>Q(5,10**9)
    assert winners(a)[0]==('2456310',)
    print('[PASS]',count,'third-position comparisons,',dual,
          'direct likelihood checks, exact obstruction to extending both comparisons')


if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
