"""Exact checks of the separated tail counterexample."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood

def K(v,h):
    return (h+v)/(2+v*(h-v))

def P(v,h):
    return (h+v)*(2+v*(h-v))/(4*h)

def check():
    x,y,M=Q(1,8),Q(3,16),Q(1,2)
    u,v=K(-x/2,y),K(x/2,y)
    l,s,m=K(u,M),K(-u,M),K(v,M)
    d=Q(1,64)
    assert d<min(x,l/2,(l-s)/2,6*(m-l))
    for j in (1,2,3,4,5,8,14,24):
        c=d/4**j
        w=l+c/2
        a=(c/2,c,d,x,y,w,M)
        r=K(-l,w)
        assert r<c and K(-r,d)>c
        gap=P(-x/2,y)*P(u,M)*P(-l,w)*(c*c-r*r)*(1-r*r)**2/(4*d*((2-r*r)**2-c*c*r*r))
        assert gap>0
        for tail in ('','0'):
            def score(s):
                return likelihood(s+tail,a)[0]
            assert gap==score('346512')-score('346521')
            assert score('345621')>score('346512')
    a=(0,)+tuple(Q(v,227) for v in (1,10,70,106,113,200))
    assert likelihood('345621',a)[0]>likelihood('346512',a)[0]>likelihood('346521',a)[0]
    print('[PASS] final reversal fails up to ratio 4^24, 16 exact identities and a ratio-10 witness')

if __name__=='__main__':
    try:
        check()
    except AssertionError as err:
        print('[FAIL] final-pair formula',err)
        sys.exit(1)
