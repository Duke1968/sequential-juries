"""Cross-check third-position comparators without using interval code."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores, joint

def check():
    if not __debug__: raise ArithmeticError('assertions disabled')
    R=lambda x: x*(2*(1-x)-F(27,64)*(1-x*x))
    assert F(33,40)*F(13,20)*(F(12,5)+F(13,20))/2>F(3,4)
    assert 2-4*F(33,40)+F(27,64)*(3*F(33,40)**2-1)<-F(4,5)
    for v,a in [(F(7,8),1),(F(17,20),F(13,16)),(F(33,40),F(7,9))]:
        assert a*R(v)<F(9,64)
        assert a*(F(3,5)-R(v)/8)>F(3,32)
    count=0
    for row in [(1,2,3,4,5,6,12),(1,4,17,18,22,44,88),
                (1,2,3,98,99,100,200),(1,2,97,98,99,100,200),
                (95,96,97,98,99,100,200),(95,96,97,98,99,100,201),
                (85,87,89,95,98,100,240),(15,87,89,95,98,100,250)]:
        for den in (row[-1]+1,10**5):
            a=[F(q,den) for q in row]
            vals=dict(scores(a))
            for order,v in vals.items():
                if order[2]!='6': continue
                b,*tail=sorted(order[3:],reverse=True)
                comparator=''.join(sorted(order[:2]+b)+['6']+tail)
                if vals[comparator]<=v+35:
                    assert joint(a,comparator)>joint(a,order),(a,order,comparator)
                count+=1
    assert count==11520
    print('[PASS] third-position hand bounds and 11,520 independent rational comparisons')
if __name__=='__main__':
    try: check()
    except Exception as exc: print('[FAIL]',type(exc).__name__,exc);sys.exit(1)
