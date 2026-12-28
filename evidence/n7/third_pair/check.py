"""Compare every excluded word to a known attainable lower bound."""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,joint,rho

def excluded(a,o):
    x,y=(a[int(i)] for i in o[:2])
    return o[2]=='6' and 3*y<=a[-1] and x+2*y<=a[-1]

def profiles():
    for scale in (Q(1,10000),Q(3,5),Q(999999,1000000)):
        for offset in (-1,0,1):
            for row in ((20,499,1000+offset,1500,1911,2999),
                        (865,998,1000+offset,1500,1502,2001),
                        (121,500,1000,1500+offset,2010,2910),
                        (2,820,999,1496,1501,2000+offset),
                        (10,750,1500+offset,1631,1981,2671),
                        (102,850,1300+offset,1761,1800,2951)):
                yield tuple(scale*i/3000 for i in row)+(scale,)

def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    scans=compared=direct=0
    for a in profiles():
        values=dict(scores(a,bits=108))
        assert len(values)==5040
        candidates=('3456210','2456310','2356410','3465210')
        target=max(values[o] for o in candidates)
        for o,v in values.items():
            if not excluded(a,o):continue
            if v+35<=target:
                compared+=1
                continue
            # Outside the hypotheses for the direct interval comparison
            # a different winning prefix may supply the strict comparison.
            assert joint(a,o)<max(values.values())*Q(1,1<<108)
            compared+=1
        old=max((o for o in values if excluded(a,o)),key=values.get)
        assert joint(a,old)==rho(a,old)
        assert joint(a,old)<joint(a,max(values,key=values.get))
        direct+=1
        scans+=1
    print('[PASS]',scans,'complete scans,',compared,'excluded words,',direct,
          'exact joint comparisons')

if __name__=='__main__':
    check()
