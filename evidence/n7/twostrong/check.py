"""Two-strongest tests including scale extremes and both sides of the cutoff."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,joint,rho
from select_order import solve

def samples():
    for c in (Q(1000001,1000000),Q(7,6)-Q(1,10**6),Q(7,6),
              Q(7,6)+Q(1,10**6),Q(5,4),Q(3,2),Q(1999999,10**6),Q(2)):
        for p in (Q(1,1000), Q(999,1000)/c):
            for small in ((1,2,3,4,5),(996,997,998,999,1000)):
                for h in (Q(1,6),Q(4,19)):
                    yield tuple(p*h*Q(v,small[-1]) for v in small)+(p,p*c)

def endpoints():
    h=Q(4,19)
    assert (1-3*h*h)/4>h
    assert (1-h)**2/8>5*h*h/4
    assert (1-h)**2/32-h*h/8>75*h*h/256
    assert (1-3*h*h)/16-5*h*h/8>75*h*h/256
    assert (1-3*h*h)/4-Q(1,16)-h*h/8-5*h/8>0
    e=Q(1,10**12)
    p=Q(1,100000)
    for b in (h+Q(1,10**8),Q(1,4),Q(1,2),Q(99,100)):
        a=tuple(p*(b-i*e) for i in range(4,-1,-1))+(p,p*(1+e))
        assert joint(a,'3456210')>joint(a,'3456201')

def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    endpoints()
    expected=tuple('3456'+''.join(t) for t in permutations('012'))
    n=0
    for a in samples():
        n+=1
        d=dict(scores(a,140))
        assert len(d)==5040
        v=rho(a,expected[0])
        assert all(rho(a,o)==v for o in expected)
        rest=max((o for o in d if o not in expected),key=d.get)
        assert d[rest]+35<v*2**140
        assert joint(a,rest)<v==joint(a,expected[0])
        names,value,stats=solve(a)
        assert names==expected and v==value and stats['scored']==1
    print('[PASS]',n,'two-strongest full scans, six tied suffixes and independent likelihood checks')

if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
