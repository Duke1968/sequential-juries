"""Optional algebra diagnostics. Independent of the interval tree."""
def audit():
    from sympy import Rational, symbols, diff, cancel
    if not __debug__:
        raise RuntimeError('assertions disabled')
    checks=0
    def same(a,b):
        nonlocal checks
        assert cancel(a-b)==0
        checks+=1
    r,t,u,v,w,x=symbols('r t u v w x')
    def D(a,h):
        return 2+t*a*(h-a)
    def K(a,h):
        return (h+a)/D(a,h)
    def P(a,h):
        return (h+a)*D(a,h)/(4*h)
    m=Rational(1,2)
    L=(1+1/r)*(8-t*(1+r**2))/32
    same(P(m,r)-P(r/2,1),(1-r)*L)
    same(K(r/2,1)-K(m,r),
         (1-r)*2*(8-t*(2*r**2+r+2))/((8+t*(1-(1-r)**2))*(8+t*(2*r-1))))
    same(K(-r/2,1)-K(-m,r),
         (1-r)*2*(24-t*(2*r**2+7*r+2))/((8-t*r*(2+r))*(8-t*(2*r+1))))
    A,B=symbols('A B')
    for j in (1,-1):
        a,b=K(j*u,1),K(j*v,1)
        p,q=P(j*u,1),P(j*v,1)
        slope=j*(1-t*(a+b)/2*(1-j*(u+v)))/((D(j*u,1)+D(j*v,1))/2)
        same(b-a,(v-u)*slope)
        dp=j*(v-u)*(2+t*(1-u*u-u*v-v*v))/4
        same(q-p,dp)
        same(B*q-A*p,B*dp+(B-A)*p)
        same(B*q-A*p,A*dp+(B-A)*q)
        same(A*p,a*A*D(j*u,1)**2/4)
    H=x+(1-x)*(1-t*x)**2/((2-t*x)**2-t**2*x)
    T=t*x
    k=t*(1-x)/(1-T)
    slope=1-(1-T)*(1+k)/(4-k*T)+k*(1-T)*(k-T)/(4-k*T)**2
    same(diff(H,x),slope)
    same(sum(P(j*u,1)*K(j*u,1)**2 for j in (1,-1)),H.subs(x,u**2))
    same(sum(P(j*u,w)*K(j*u,w) for j in (1,-1)),(w*w+u*u)/(2*w))
    print(f"[PASS] {checks} symbolic opening, mass, moment and branch identities")

if __name__=='__main__':
    audit()
