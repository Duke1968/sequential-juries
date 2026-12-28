"""Diagnostics for excluding a strongest voter after position four."""
from fractions import Fraction as Q
from pathlib import Path
import sys,numpy as np,itertools
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'search'))
from probe import batch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores
def verify():
    if not __debug__: raise ArithmeticError('assertions disabled')
    beta=Q(11,16)
    r=Q(3,4)
    d4=r*(1-r**3)-(beta+beta**2)/4
    d6=r*(1-r**5)-(beta+beta**2)/4
    assert d6<Q(3,8) and d4<Q(37,256)
    assert Q(15,16)*r**4>(beta+beta**2)/4
    assert d4+Q(25,128)*Q(7,8)<Q(23,20)*Q(9,32)
    assert Q(3,20)**2+(1-beta)/4+Q(25,128)*Q(7,8)<Q(9,32)
    assert Q(33,20)*Q(47,40)**2>Q(9,4)
    rng=np.random.default_rng(780)
    orders=[o for o in map(''.join,itertools.permutations('0123456')) if o.index('6')>=4 and o[5]>o[6]]
    assert len(orders)==1080
    for j,e in enumerate([1,.03,4,.3]):
        a=np.sort(rng.random((600,7))**e,axis=1)
        a[:,:6]/=a[:,5:6]*2
        a[:,6]=1
        a*=rng.random((600,1))
        mat=batch(a,['3456210']+orders)
        if np.min(mat[:,0]-mat[:,1:].max(1))<=0: raise AssertionError('numerical reversal')
    for row in [(1,2,3,4,5,6,12),(38,39,40,41,42,43,86),(1,4,17,18,22,44,90)]:
        a=[Q(i,row[-1]+1) for i in row]
        data=dict(scores(a))
        assert max(v for o,v in data.items() if o.index('6')>=4)+35<data['3456210'],row
    print('[PASS] scalar margins, 2,400 profiles × 1,080 late orders, 3 exact complete scans')
if __name__=='__main__':
    try:verify()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc);sys.exit(1)
