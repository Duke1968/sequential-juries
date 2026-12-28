"""Endpoint and small-gap tests of the second-place exchange by joint masses."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'five'))
from verify import joint_five

def run():
    if not __debug__:raise RuntimeError('enable assertions')
    count=eq=0
    for M in (Q(1,10**4),Q(1,4),Q(2,3),1-Q(1,10**4)):
        for x in (Q(1,1000),Q(2,5),Q(7,10),Q(3,4),Q(4,5),1-Q(1,10**5)):
            v=x/2
            U=(1+v)/(2+M*M*v*(1-v))
            for z in (U,U+Q(1,10**6),(1+U)/2,1-Q(1,10**8)):
                if z==x:continue
                for w,e in ((Q(1,5),Q(1,6)),(Q(3,5),Q(9,10)),
                            (Q(5,6),Q(7,8)),(Q(99,100),Q(51,100))):
                    if len({x,z,w,e})<4:continue
                    left=tuple(M*i for i in (x,1,z,w,e))
                    right=tuple(M*i for i in (min(x,z),max(x,z),1,w,e))
                    for stop in (False,True):
                        assert joint_five(left,stop)<joint_five(right,stop),(M,x,z,w,e,stop)
                    count+=1
                    eq+=z==U
    assert eq>0
    print('[PASS]',count,'strict second-place comparisons with and without stopping including',eq,'copying equalities')
if __name__=='__main__':
    try:run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:120])
        raise SystemExit(1)
