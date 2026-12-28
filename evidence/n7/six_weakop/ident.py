"""Optional exact identities for the third/fourth comparison."""
from sympy import cancel, symbols, diff

def check():
    a,z,v,u,b,t,x,j=symbols('a z v u b t x j')
    def D(v,h):return 2+t*v*(h-v)
    def K(v,h):return (h+v)/D(v,h)
    def P(v,h):return (h+v)*D(v,h)/(4*h)
    def J(h):return (2-t*x)**2-t*t*x*h*h
    def M(h):return x+(h*h-x)*(1-t*x)**2/J(h)
    assert cancel(M(1)-M(z)-(1-z*z)*4*(1-t*x)**3/(J(1)*J(z)))==0
    assert cancel((K(a,z)-K(a,1))/(1-z)+2*(1-t*a*a)/(D(a,z)*D(a,1)))==0
    assert cancel((P(a,z)-P(a,1))/(1-z)-a*(2-t*a*a-t*z)/(4*z))==0
    E=(u+v)/2
    V=(z+1)/2
    R=(K(u,z)+K(v,1))/2
    d=(v-u)/(1-z)
    dr=(1-t*R*E+(1-t*R*(V-2*E))*d)/((D(u,z)+D(v,1))/2)
    dp=((t*V+(2-t*(u*u+u*v+v*v))*V/z)*d+t*E-
        (u*(2-t*u*u)+v*(2-t*v*v))/(2*z))/4
    assert cancel((K(v,1)-K(u,z))/(1-z)-dr)==0
    assert cancel((P(v,1)-P(u,z))/(1-z)-dp)==0
    assert cancel(diff(P(a,b),a)-(2+t*(b*b-3*a*a))/(4*b))==0
    assert cancel(diff(K(a,b),a)-(1-t*K(a,b)*(b-2*a))/D(a,b))==0
    print('[PASS] 7 moment, secant and derivative identities')

if __name__=='__main__':
    try:check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        raise SystemExit(1)
