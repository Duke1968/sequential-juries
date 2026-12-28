"""Exact rational diagnostics, including an obstruction to universal ADO comparison."""
from fractions import Fraction as Q
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / 'core'))
from exact import joint, rho


def constants():
    H = Q(3,11)
    U = H/2
    z = (1-U)/2
    A = lambda n: (1-Q(3,4)**(n-1))/(2*H)
    assert 4*H*z*(1+z)/2>Q(1,3)
    assert Q(4,3)*(Q(4,3)+U)<2
    assert Q(1,11)-Q(7,10)*U<0
    assert A(5)<Q(4,3) and A(5)/11<Q(1,8)
    assert (1-3*U**2)/(4*H**2)>3
    assert A(4)*Q(25,44)*Q(5,22)<Q(9,64)
    assert A(4)*Q(25,44)*(Q(1,3)-Q(5,242))>Q(3,32)


def score(a,order):
    val = joint(a,order)
    assert val == rho(a,order), (a,order)
    return val


def check():
    if not __debug__:
        raise RuntimeError('enable assertions')
    constants()
    a = tuple(Q(i,10**6) for i in (570,575,810,950,985,1000,1001))
    x,y,z = (score(a,o) for o in ('3456210','2645301','2456310'))
    assert 917 < (y-x)*10**9 < 918 and 534 < (z-y)*10**9 < 535
    rng = Random(70133)
    exact = 0
    for i in range(48):
        C = (1+Q(1,10**6), Q(7,6), Q(4,3), 1+Q(rng.randrange(1,300),1000))[i%4]
        p = (Q(1,10**5), Q(3,7), Q(99999,100000))[(i//4)%3]/C
        H = min(Q(1,2),2*C/5,Q(2,7)+p*p/9+(C-1)/2)
        q = (H,Q(3,11),H*Q(9999,10000),H)[i//12]
        weak = (rng.sample(range(1,100),4) if i%3==0 else
                [1,2,3,4] if i%3==1 else [96,97,98,99])
        a = tuple(p*q*u/100 for u in sorted(weak))+(p*q,p,p*C)
        target = score(a,'3456210')
        for first in '6012345':
            ranks = [r for r in '012345' if r != first]
            rng.shuffle(ranks)
            order = first+('6' if first!='6' else '')+''.join(ranks)
            assert target > score(a,order), (a,order)
            exact += 1
    print('[PASS] hand constants,', exact, 'early-position comparisons, one exact ADO obstruction')


if __name__ == '__main__':
    try:
        check()
    except Exception as exc:
        sys.exit(f'[FAIL] {type(exc).__name__} {exc}')
