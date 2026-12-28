"""Exact stopped-tree checks for the conditional extension to x>b."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint


def tie(row):
    _,b,x,_,y,z,C=row
    K=lambda v,w:(w+v)/(2+v*(w-v))
    return K(-K(K(-x/2,y),z),C)


def check():
    rng=Random(718512)
    live=boundary=cross=0
    for _ in range(220):
        y=Q(rng.choice([9999,9998,9850,9450,8800]),10000)
        c=y*Q(rng.choice([9999,9980,9500,9000,8700]),10000)
        b=c*Q(rng.choice([8500,8500,8500,8501,8600,9000,9999]),10000)
        a=b*Q(rng.choice([9999,9900,9200,1500,5]),10000)
        x=c-(c-b)*Q(rng.choice([1,100,5000,9999]),10000)
        C=Q(rng.choice([2000,2000,2001,2050,2150,2200,2300,2500]),1000)
        p=Q(1,rng.choice([4,5,70,10000]))
        row=tuple(p*v for v in (a,b,x,c,y,1,C))
        if b*p<=tie(row):
            continue
        assert joint(row,'3456120')>joint(row,'2456130'),row
        live+=1
        boundary+=20*b==17*c
        cross+=b*p<=tie(tuple(p*v for v in (a,b,c,x,y,1,C)))
    assert live>80 and boundary>0 and cross>0,(live,boundary,cross)
    row=tuple(Q(v,10**7) for v in (688,689,850,860,999,1000,2000))
    assert row[1]>tie(row) and row[1]/row[3]>Q('.80')
    assert joint(row,'2456310')>joint(row,'2456130')>joint(row,'3456120')
    print('[PASS]',live,'exact comparisons,',boundary,'at b/c=.85,',cross,
          'tie crossings and one exact obstruction at b/c>.8')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('assertions disabled')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
