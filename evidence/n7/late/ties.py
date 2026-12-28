"""Exact positive-mass and equality tests for the suffix classification."""
import sys
from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho
from select_order import k,solve

def check():
    if not __debug__: raise RuntimeError('enable assertions')
    for i in (1,2,4,8,16,32):
        ratio=Q(23,8)-Q(1,4*i)
        p=Q(1,32*i)
        x=p*(1-Q(1,100*i))
        y=(p+x)/2
        h=k(-k(k(x/2,y),p),ratio*p)
        assert 0<h<x
        c=(h+x)/2
        m=k(h,c)
        assert h<m<c
        for n,a,b in [(6,h/2,h),(3,h,(m+c)/2),(2,m,(m+c)/2),
                      (1,(3*m+c)/4,(m+c)/2)]:
            profile=(a,b,c,x,y,p,ratio*p)
            candidates={'3456'+''.join(s) for s in permutations('012')}
            scores={o:rho(profile,o) for o in candidates}
            want=tuple(sorted(o for o,v in scores.items() if v==max(scores.values())))
            assert len(want)==n and solve(profile)[0]==want,(i,profile,want)
    print('[PASS] 24 rational threshold tests of the 6, 3, 2 and 1 optimal suffixes')
if __name__=='__main__':
    try:check()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
