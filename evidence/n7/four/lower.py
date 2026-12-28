"""Exact lower bound on any uniform cutoff for dropping 2356410."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,joint,rho

def verify():
    C=Q(1501,800)
    p=Q(1184057,10**7)
    a=tuple(p*Q(j,10**8) for j in (76309073,77225582,99985011,99999378,99999483,100000000))+(p*C,)
    assert 0<a[0] and a[-1]<1 and all(x<y for x,y in zip(a,a[1:]))
    s=dict(scores(a,90))
    assert len(s)==5040
    top,runner=sorted(s,key=s.get,reverse=True)[:2]
    assert (top,runner)==('2356410','2456310')
    assert 10**14*(s[top]-s[runner]-35)>237*2**90
    for o in (top,runner):
        y=joint(a,o)
        assert rho(a,o)==y and s[o]<=y*2**90<s[o]+35
    print('[PASS] unique 2356410 at C=1501/800, margin > 237/10^14, all 5040 compared')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions disabled')
    verify()
