"""Exact low and high square-root slope bounds, including u=0 and t=1."""
from fractions import Fraction as Q
from sympy import Rational as F, symbols, cancel, diff, expand, Poly

def verify():
    u,t,x,z=symbols('u t x z')
    D=2-t*u*(1+u)
    v=(1-u)/D
    q=(1-u)*D/4
    A=-q.diff(u)
    h=-v.diff(u)
    def check(expr):
        if cancel(expr)!=0:raise ArithmeticError('identity')
    a=1+2*u-u**2
    b=u+u**2
    check(21*a-31*b-(3-4*u)*(7+13*u))
    check(h*D**2-(2-t*a))
    check(3*(2-x)**2-5*(2-31*x/21)-(3*x*x-F(97,21)*x+2))
    assert 97**2<4*3*2*21**2
    K=(2+3*u)/(1+u)
    Z=(1-u)*t*(1+u)/(2-t*(1+u))
    shape=u*(1+K*z)**2/(32*(1-u+z)*(1+z)**2)
    check(A**2*(F(1,2)-v)/(8*q)-shape.subs(z,Z))
    check(diff(K,u)-1/(1+u)**2)
    check(4*(F(1,4)+z)*(1+z)**2-(1+F(17,7)*z)**2
          -F(8,7)*z-F(152,49)*z**2-4*z**3)
    low=Q(9,100)+Q(3,32)
    assert low<Q(1,5)
    B=2*u+t*(1-3*u**2)
    H=(1-u)*D*F(9,200)+B**2/(32*(1-u**2)*(1-t*u))
    check((A-q*h/(1-v))**2*(1-v)/(8*q)-B**2/(32*(1-u**2)*(1-t*u)))
    check(diff(H,t,2)-(1-u**2)/(16*(1-t*u)**3))
    E=F(9,100)*(1-u)+u**2/(8*(1-u**2))
    G=F(9,200)*(1-u)**2*(2+u)+(1+3*u)**2/(32*(1+u))
    check(H.subs(t,0)-E)
    check(H.subs(t,1)-G)
    check(diff(E,u,2)-(1+3*u**2)/(4*(1-u**2)**3))
    check(diff(G,u,2)-F(27,100)*u-1/(4*(1+u)**3))
    upper=max(g.subs(u,r) for g in (E,G) for r in (0,F(3,4)))
    assert upper<F(1,5)
    return low,upper

if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('assertions disabled')
        low,high=verify()
        print('[PASS] analytic square-root bounds, low',low,'high',high,'both strictly below 1/5')
    except Exception as e:
        print('[FAIL]',type(e).__name__,str(e)[:98])
        raise SystemExit(1)
