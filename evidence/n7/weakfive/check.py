"""Rational witnesses for all suffix tie counts, and tests of the closed domain."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import winners,joint
from select_order import solve


def check():
    h=Q(2,3)
    a=1-7*h/16
    s=(1-a)/2
    r=4*a*(s*s+s*((h-s)**2/(4*h)+(h*h-s*s)/(16*h)))
    assert r==Q(280007,2359296)<(1-(3*h/4)**2/4)*(1-h*h)/4==Q(25,192)
    b=1-3*h/8
    assert b*(1-b)*(1-b+2*h*(Q(1,2)-Q(9,64)))==Q(35,256)<(1-(3*h/4)**2)*(1-(3*h/4)**2/4)**2/4==Q(675,4096)
    assert Q('.754')**2/4+Q('.020')*Q('.30')<Q('.15')
    assert Q('.734')*(1-Q(1,144))/4-Q('.020')*Q('2.25')/4>Q('.17')
    examples=[((1,2,3,4),6),((1,194,195,198),3),((190,193,195,198),2),((196,197,198,199),1)]
    cases=[(row+(200,300,600),100000,n) for row,n in examples]
    rng=Random(210632)
    for i in range(20):
        top=rng.choice([600,600,601,650,739,750,800])
        q=rng.choice([top+1,10000,10**8])
        cases.append((tuple(sorted(rng.sample(range(1 if i%2 else 180,200),4)))+
                      (200,300,top),q,None))
    for nums,q,n in cases:
        profile=tuple(Q(v,q) for v in nums)
        names,value,stats=solve(profile)
        assert (names,value)==winners(profile),(nums,q,names)
        assert n is None or len(names)==n,(nums,q,n)
        assert all(o[:4]=='3456' and joint(profile,o)==value for o in names)
        assert stats.get('weakfive') and stats['scored']==1
        assert solve(profile,all_ties=False)[:2]==(('3456210',),value)
    print('[PASS] analytical constants, 24 full-order scans at 3a5=2a6, all four tie counts')


if __name__=='__main__':
    try:check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
