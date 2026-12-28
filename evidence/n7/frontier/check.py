"""Endpoint arithmetic, three quartics and exact tests of the six-tie frontier."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,rho,joint
from select_order import solve

def algebra():
    a=Q(3,4)
    b=Q(59,100)
    t=Q(20,23)**2
    assert (3-t)/4+t*t/16>b
    assert 2*a**4*(1-a)>Q(10,256)
    assert a**3*(1-a*a)/5>Q(1,32)>Q(15,16)*Q(1,16)*Q(33,16)**2/8
    assert a*(1-a**5)-Q(9,64)<Q(225,512)
    assert a*(1-a**5)-Q(9,64)+Q(32,135)<Q(12,5)**2/8
    for k in range(4):
        L=a**(4-k)
        J=1-a**k-(b/4 if k else 0)-(b*b/4 if k>=2 else 0)
        assert J+Q(73,100)*(a-L)<Q(11,32)
        if k<3:
            d=Q(3,20)
            H=(4+8*d)/19
            m=1-Q(1,2)**k
            assert (1-3*m*m*H*H)/4-2*(1+d)*H*(1-L)*(a-(a-m)*H/(4*d))>Q(1,250)
    D=sp.Symbol('D')
    H=(4+8*D)/19
    P=(1-7*H/8-D)**2/32+D*(1-3*(7*H/8)**2)/4-sp.Rational(25,48)*(1+D)*H*(H/32+3*D/4)-75*H**2/256
    assert max(sp.Poly(sp.diff(P,D,2),D).all_coeffs())<0
    assert min(P.subs(D,j) for j in (0,sp.Rational(3,20)))>sp.Rational(9,10000)
    C,z=sp.symbols('C z')
    H=(8*C-4)/19
    V=7*H/8
    u=1-C/2
    b=3/(32*H)
    def f(x):return 5*H*x/8+x*x/2+b*x**3
    A=C/8-(5*H/8+u)/2+3*b*u*(C-2*u)/4
    assert sp.cancel((C-z)*f(u+z/2)/2+(C+z)*f(u-z/2)/2-C*f(u)-A*z*z+b*z**4/8)==0
    M=sp.Rational(1,4)-11*H**2/32
    for loss,row in zip((C*f(u),C*f(u)+A*V**2,(C-V)*f(u+V/2)/2),
                        ((179,3250,9799,13100,7129),(369,4264,11240,12931,6114),(256,11712,16635,7337,256))):
        poly=sp.cancel(H*(M-loss))
        g=sp.Poly(sp.cancel((1+z)**4*poly.subs(C,(sp.Rational(23,20)+2*z)/(1+z))),z)
        assert g.degree()==4 and all(10**5*g.nth(j)>=row[j] for j in range(5))
    print('[PASS] sharp frontier, scalar bounds and three quartic expansions')

def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    algebra()
    n=0
    expected=tuple('3456'+''.join(t) for t in permutations('012'))
    for c in (Q(10001,10000),Q(23,20),Q(5,4),Q(4,3),Q(3,2),Q(8,5),
              Q(27,16),Q(7,4),Q(19999,10000)):
        H=(8*c-4)/19
        for p in (Q(1,10000),Q(999,1000)/c):
            for u in ((1,2,3,4,5),(996,997,998,999,1000)):
                a=tuple(p*H*Q(v,u[-1]) for v in u)+(p,p*c)
                d=dict(scores(a,135))
                v=rho(a,'3456210')
                best=max((o for o in d if o not in expected),key=d.get)
                assert len(d)==5040 and d[best]+35<v*2**135
                assert joint(a,best)<v and all(rho(a,o)==v for o in expected)
                n+=1
                names,value,stats=solve(a)
                assert names==expected and v==value and stats['scored']==1
        e=Q(1,10**12)
        p=Q(1,100000)
        a=tuple(p*(H+10000*e-i*e) for i in range(4,-1,-1))+(p,p*c)
        assert joint(a,'3456210')>joint(a,'3456201')
    print('[PASS]',n,'full frontier scans at equality and nine strict suffix comparisons just beyond')

if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
