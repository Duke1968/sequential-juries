"""Exact scalar comparison after eliminating the remaining three voters."""
from fractions import Fraction as Q
import sys
t0=Q(16,49)
lam=Q(21,50)


def prove(row,last):
    (x,X),(t,T),(l,h)=row
    y,Y,z,Z=(l,h,Q(1),Q(1)) if last else (Q(1),Q(1),l,h)
    t*=y*y
    T*=Y*Y
    # All magnitudes on the opening pair in units of Y.
    def prior(a,r):return 2*(a*a+a+1)/((1+a)*(8-r*(1+a*a)))
    a,A=prior(x,t),prior(X,T)
    U=2*(2+x)/(8+T*x*(2-x))
    V=2*(2*x+1)/(8+T*(2*x-1))
    z=max(z,V*y)
    if z>Z:return True
    b=2*(2-X)/(8-t*X*(2+X))
    f=2*(2*x-1)/(8-t*(2*x+1))
    split=2*(2*x-1)*(24-T*(2+7*X+2*X*X))*(b+f)/((1+X)*(8-t*(1+x*x))*(8-t*x*(2+x)))
    curve=Q('.28')*max(0,V-A)*max(0,U-A)
    mixed=A*A-b*b
    mixed*=lam if mixed<=0 else Q('1.092')+(Q('.083')-Q('.052')*a*y)/z
    # Extra gain after confirmation by the strongest.
    u=A*Y
    s=(z-u)/(2-t0*u*(z+u))
    extra=Q('.266')*(1-a*y/Z)*max(0,Q('.25')-s+t0*s*(Q(7,4)-s))
    if extra:
        if not y:return False
        extra/=y*y
    return lam*split+curve>mixed+extra


def solve(last):
    init=((Q(1,2),Q(1)),(Q(0),t0),(Q(0) if last else Q(1,2),Q(1)))
    todo=[(init,0)]
    depth=leaves=0
    while todo:
        row,n=todo.pop()
        if prove(row,last):
            depth=max(depth,n)
            leaves+=1
            continue
        if n>90 or leaves>200000:raise AssertionError((row,n,leaves))
        i=max(range(3),key=lambda j:(row[j][1]-row[j][0])*(5,1,1)[j])
        a,b=row[i]
        m=(a+b)/2
        todo.extend((row[:i]+(p,)+row[i+1:],n+1) for p in ((a,m),(m,b)))
    print('[PASS]',('z=1' if last else 'Y=1'),'net gap',leaves,'boxes depth',depth)


if __name__=='__main__':
    try:
        solve(True)
        solve(False)
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
