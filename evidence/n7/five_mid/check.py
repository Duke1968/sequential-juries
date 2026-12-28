"""Exact checks of the local continuation estimate and opening exchanges."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'five'))
from verify import joint_five, terms
slope = run_path(str(ROOT/'five_slope'/'check.py'))['slope']


def K(v, h):
    return (h+v)/(2+v*(h-v))


def ratios():
    n = 0
    for w in (Q(1,100), Q(2,3), Q(99999,100000)):
        for b in (w/10000, w/8, w/3, w/2, w*Q(9999,10000)):
            for a in (b/10000, b/2, b*Q(9999,10000)):
                for e in (w/2, w/4, K(a,w), K(-a,w), K(b,w), K(-b,w),
                          (w/2+K(a,w))/2, w, (1+w)/2):
                    beta = (12-4*b*b+b**4)/16
                    assert slope(w*w,a/w,e/w) >= beta*slope(w*w,b/w,e/w)
                    n += 1
    return n


def compare(seq,alt):
    old,loss = terms(seq)
    new,cost = terms(alt)
    assert old < new and cost <= loss
    assert (old,new)==(joint_five(seq),joint_five(alt))
    assert (old-loss,new-cost)==(joint_five(seq,True),joint_five(alt,True))


def exchanges():
    n = m = 0
    for w in (Q(1,40), Q(999,1000)):
        for y in (w/8, w/2, w*Q(999,1000)):
            for x in (y/100, y*Q(999,1000)):
                A,S = K(x/2,y),K(-x/2,y)
                for z in (S/2,S,(A+S)/2,A,(A+y)/2,(999*y+A)/1000):
                    for e in (w/7, K(A,w), (1+w)/2):
                        seq = (x,y,z,w,e)
                        assert len(set(seq))==5
                        compare(seq,tuple(sorted(seq[:3]))+seq[3:])
                        n += 1
                        m += z in (A,S)
    assert m == 72
    return n


if __name__ == '__main__':
    try:
        if not __debug__:
            raise RuntimeError('enable assertions')
        print('[PASS] local slope',ratios(),'and second-third',exchanges())
    except Exception as exc:
        print('[FAIL]',type(exc).__name__)
        raise SystemExit(1) from None
