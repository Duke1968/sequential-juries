"""Optional exact checks for position.tex. Python 3 and SymPy."""
from fractions import Fraction as F
from math import comb
import sys
import sympy as sp


def require(ok,label):
    if not ok:
        raise ArithmeticError(label)


def algebra():
    h,x,z,a,b,c=sp.symbols("h x z a b c")
    def equal(u,v,label):
        require(sp.cancel(u-v)==0,label)
    def T(h,f):
        return sum((h+e*x)*f((h+e*x)/2)/(2*h) for e in (1,-1))
    t=sp.Rational(1,4)
    lam=sp.Rational(3,4)
    equal(T(h,lambda u:u)-x,(h-x)**2/(2*h),"absolute gain")
    equal(T(h,lambda u:u*u)-x*x,(h*h-x*x)/4,"square gain")
    equal(T(h,lambda u:u**4),(h**4+10*h*h*x*x+5*x**4)/16,"fourth moment")
    for e in (1,-1):
        y=(1+e*x)/2
        equal(y*(1-y*y)/(lam*(1-x*x)),(3+e*x)/6,"branch weight")
    def poly(y):
        return 1-b*(1-y*y)+c*(1-y**4)
    equal(T(1,poly),1-(lam*b-5*c/8)*(1-x*x)+5*c*(1-x**4)/16,"recursion")
    equal(1-lam*(1-x**2)/2+(1-x*x)*x*x/64,
          poly(x).subs({b:sp.Rational(25,64),c:sp.Rational(1,64)}),"F2")
    equal(sp.diff(T(h,poly),h).subs(h,1),b/2-c*(1+5*x*x)/4,"earlier marginal")
    plus=(h+x)/2
    extra=(1-plus)*(2*plus-1)**2/16
    one=T(h,lambda y:(1+y*y)/2)+(h+x)/(2*h)*extra
    equal(sp.diff(one,h).subs(h,1),
          sp.Rational(7,32)+(1-x)*(2+4*x+3*x*x-x**3)/64,"penultimate marginal")
    for e in (1,-1):
        D=2+a*a*x*(e*h-x)
        equal(h-(h+e*x)/D,(h-e*x)*(1+a*a*e*x*h)/D,"posterior")
    gain=sum((h+e*x)*(2+a*a*x*(e*h-x))/(4*h)*(h+e*x)/(2+a*a*x*(e*h-x))
             for e in (1,-1))-x
    equal(gain,(h-x)**2/(2*h),"physical gain")
    print("[PASS] transition, moments, recursions and marginal identities")


def constants():
    lam=F(3,4)
    require(F(165,448)+F(10,7*64)==F(25,64),"B2")
    require(F(3,4)*F(10,7)-F(5,8)==F(5,16)*F(10,7),"B coefficient")
    require(F(165,448)/lam**2>F(1,2),"lower B")
    require(F(1,2)/lam*(1-F(1,64))-F(165,448)/lam**2==F(1,672),"Z margin")
    require(F(3,7*64)/lam**2==F(1,84),"Z remainder")
    require((1-8*F(5,12)**978)/672-20*F(1,2**400)-2*F(1,2**200)>F(1,1024),"Z net")
    ratio=F(3,5)
    require(F(2,3)**10*32<ratio and 72*21*ratio**20<F(56,1000)
            and 22*ratio<21,"deletions")
    require(2**539*F(2,3)**980<F(1,4),"stop loss")
    p=2*sum(F(comb(20,i)*3**i*5**(20-i),8**20) for i in range(3))
    r=27*lam**20
    require(max(p,2*r*r/3)<F(1,64),"opening tail")
    require(max(F(75,512),F(11,64)+5*lam**977/256,F(1,16)+lam**979/2)
            <F(173,1000)<F(7,32)-F(1,25),"conditional margin")
    require((F(63,64)/25-2*F(1,64))>F(1,128),"averaged gap")
    print("[PASS] placement, stopping, opening tail and strict derivative margin")


if __name__=='__main__':
    try:
        algebra()
        constants()
    except Exception as err:
        print("[FAIL]",type(err).__name__,str(err)[:180])
        sys.exit(1)
