"""Tests for the split-history threshold of the 3456 opening."""
from pathlib import Path
from fractions import Fraction as Q
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from select_order import k

def check():
    if not __debug__:raise RuntimeError('enable assertions')
    for i in range(1,33):
        p=Q(1,100*i)
        e=Q(1,1000*i)
        a,b,c,x,y,d=[p*(1-j*e) for j in reversed(range(6))]
        u=k(k(-x/2,y),d)
        for C,active in [(Q(21,8),False),(Q(21,8)-Q(1,8*i),True)]:
            assert (k(-u,C*p)<c)==active,(C,p)
    print('[PASS] 64 exact split-history tests at and approaching the 21/8 threshold')
if __name__=='__main__':
    try:check()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
