"""Check the four quadratic scores and their exact copying boundaries."""
from pathlib import Path
import sys
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'three'))
from weakest import pieces,terms
from exact import joint
from select_order import FOUR,four_orders

def audit():
    strong=tuple(F(i,18000) for i in (9990,9993,9997,9998,10000,17500))
    tables=list(pieces(strong))
    assert len(tables)==37
    assert all(len(terms(strong,o)[1])==9 for o in FOUR)
    prev=None
    for lo,hi,orders in tables:
        assert lo<hi and set(orders)==set(FOUR)
        w=(lo+hi)/2
        values={}
        for o,(a,b,c) in orders.items():
            if prev:
                A,B,D=prev[o]
                assert (a*lo+b)*lo+c==(A*lo+B)*lo+D and 2*a*lo+b==2*A*lo+B
            value=((a*w+b)*w+c)/(4*w)
            assert value==joint((w,)+strong,o)
            values[o]=value
        assert max(values.values())==four_orders((w,)+strong)[1]
        prev=orders
    print('[PASS] 36 distinct interior copying thresholds, 148 exact values, continuous values and slopes')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    audit()
