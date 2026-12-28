"""A sign reversal of the third–fifth exchange inside the open regime."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
sys.path[:0]=[str(Path(__file__).resolve().parents[2]),str(Path(__file__).resolve().parents[1]/'core')]
from exact import rho,joint,winners
from n7.five_last.witnesses import likelihood

def audit():
    if not __debug__:raise RuntimeError('assertions disabled')
    for D in (200,40):
        a=tuple(Q(k,D) for k in (6,8,9,10,15,17,20))
        names,b7=winners(a,128)
        assert names==('2456310',)
        assert rho(a,names[0])==joint(a,names[0])==likelihood(names[0],a)[0]==b7
        six={o:likelihood(o,a)[0] for o in permutations('123456')}
        assert len(six)==720
        assert b7-max(six.values())>Q(27,10**6)
        old,alt='0146532','0156432'
        for o in (old,alt):
            v,seen=likelihood(o,a)
            assert len(seen)==7 and v==joint(a,o)==rho(a,o)
        diff=rho(a,old)-rho(a,alt)
        assert (diff>Q(38,10**6) if D==200 else diff<-Q(8,10**6))
        assert b7-rho(a,old)>Q(6,10**4)
    a=tuple(Q(k,1000) for k in (13,14,25,32,97,99,100))
    names,b7=winners(a,128)
    assert names==('3456210',)
    b6=max(likelihood(o,a)[0] for o in permutations('123456'))
    assert b7-b6>Q(38,10**7)
    for o in ('3456210','2346510','2356410'):
        v,seen=likelihood(o,a)
        assert len(seen)==7 and v==rho(a,o)==joint(a,o)
    assert b7-rho(a,'2346510')>Q(32,100000)
    assert rho(a,'2346510')-rho(a,'2356410')>Q(34,10**7)
    print('[PASS] 3 profiles, 2160 six-vote likelihoods, 15120 seven-vote scores')

if __name__=='__main__':
    audit()
