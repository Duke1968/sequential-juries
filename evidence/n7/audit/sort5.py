"""Independent exact identities for the inherited sorting reductions. No original evaluator."""
from sympy import Rational as R, symbols, diff, cancel, together, Poly

x,y,z,w,t,u,v,p,q,a,b,s,h,i,j,l,c = symbols('x y z w t u v p q a b s h i j l c')
count = 0

def check(name, residual):
    global count
    if cancel(together(residual)) != 0:
        raise ArithmeticError(name)
    count += 1

def sign(name, truth):
    global count
    if not truth:
        raise ArithmeticError(name)
    count += 1

def vote(v,p,t=t):
    # Integrate 1/2 and s/2 between -v/p and 1, then mix the two hypotheses.
    m, d = (1+v/p)/2, (1-(v/p)**2)/4
    mass = m + t*v*p*d
    return cancel(mass), cancel((v*m + p*d)/mass)

def inner(s,z,w,t=t):
    P,k = vote(-s,z,t)
    return (z*z+s*s)/(4*z)+P*(w-k)**2/(4*w)

def common():
    P,k=vote(v,p)
    Q,r=vote(-v,p)
    D=2+t*v*(p-v)
    check('martingale',P*k-Q*r-v)
    check('gain',P*k+Q*r-v-(p-v)**2/(2*p))
    check('Pp',diff(P,p)+v*(2-t*(p*p+v*v))/(4*p*p))
    check('Pv',diff(P,v)-(2+t*(p*p-3*v*v))/(4*p))
    check('Kp',D**2*diff(k,p)-2*(1-t*v*v))
    check('Kv',D**2*diff(k,v)-2+t*(p*p-2*p*v-v*v))
    n=z-u
    K=2-u*(z+u)
    L=inner(u,z,w,1)
    F=2*n**2+7*n**2*z**2+18*n*z*(1-z*z)+12*(1-z*z)**2
    check('curvature',8*w*z*K**3*diff(L,u,2)-w*K**3*(2+3*u*w)-n*F)
    check('switch at z',diff(L,u).subs(u,z)-R(1,2)+w*(1-z*z)/(8*z))
    B=8*z*(L.subs({u:-a,w:z})-L.subs({u:a,w:z}))
    bracket=(3*z**2-2)*(1-7*a*a/4)-a*a*((1-z*z)*(R(5,2)-z*z)+z*z*(R(1,4)-a*a))
    check('tally',B*z*K.subs(u,a)*K.subs(u,-a)-a*(z*z-a*a)*bracket)
    check('tally reserve',R(1,8)-R(27,32*16)-R(37,512))

def last():
    H=lambda p:2-s*(p+s)
    K=lambda s:(a*a+b*b)*(2-s*s)+2*a*b*(1-s*s)+(a+b)*s*(2-s*s-a*b)-2*s*s
    check('active',16*a*b*H(a)*H(b)*(inner(s,a,b,1)-inner(s,b,a,1))-(a-b)*(1-s*s)**2*K(s))
    check('K(-u)',K(-u)-(a*(a-u)+b*(b-u))*(2-u*u)-2*(1-u*u)*(a*b-u*u)-u*(a*b*(a+b)-2*u**3))
    E=16*v*b*H(b)*((v*v+s*s)/(4*v)-inner(s,b,v,1))/(b+s)
    check('inactive',diff(E,v)-2*H(b)*(v*(2-s*s+b*s)-b-s))

def mixed(v,p,q,reverse):
    # Third vote in direction v, fourth in opposite direction (or same on agreement).
    A,k=vote(v,p)
    P,s=vote(-k if reverse else k,q)
    return cancel(16*p*q*A*P), cancel(16*p*q*A*P*s)

def middle():
    P,k=vote(u,p)
    Rm,r=vote(-u,p)
    M=P*k*k+Rm*r*r
    D=(2-t*u*u)**2-t*t*u*u*p*p
    check('variance',M-u*u-(p*p-u*u)*(1-t*u*u)**2/D)
    J=(12-8*i-4*j-i*j+j*j)/(4*((2-i)**2-i*j))
    check('moment',M-p*p/4-u*u*J.subs({i:t*u*u,j:t*p*p}))
    check('J lower',16*((2-i)**2-i*j)*(J-R(9,16))-4*(1-j)*(3-j)-i*(5*j+4-9*i))
    check('J slope',4*((2-i)**2-i*j)**2*(diff(J,j)+R(1,4))-(j-i)*(1-i)*(8*(1-i)-i*(j-i)))
    for reverse in (False,True):
        P1,Q1=mixed(v,p,q,reverse)
        check('mixed derivative',diff(Q1,t)-v*(p*p-v*v)*(q*q-vote(v,p)[1]**2))
        Pnew,Qnew=mixed(v,1,x,reverse)
        Pold,Qold=mixed(v,x,1,reverse)
        sig=1 if reverse else -1
        m=sig*(Pold-Pnew)/(1-x)
        S=sig*(Qold-Qnew)/(1-x)
        F=(p+v)**2*vote(v,p)[1]**2
        G=(p-v)*(p+v)**2*vote(v,p)[1]
        sec=lambda f:(f.subs(p,1)-f.subs(p,x))/(1-x)
        if reverse:
            m0=2*(1+x)+8*v
            S0=(-7*v*v+(1+x)*v-x*x+7*x-1)/2
            check('mixed mass',m-m0+t*(v*(4*x+(1+x)*v+2*v*v)+sec(F)))
            check('mixed moment',S-S0-t*v*(sec(G)-2*v*v*(1+x))/2)
            a0=(2-x-v)/4
            check('slope',2*S0-2*a0*m0-3*(2*x-1-2*(1-x)*v-v*v))
            J0=(1-a0**2)*m0+2*(1+a0)*S0
            slack=16*(x-u*u)+2*(1+x+x*x)-J0.subs(v,u)-J0.subs(v,-u)
            check('zero scale',slack-(-x**3+31*x*x-30*x+8+(7-3*x)*u*u)/4)
            cost=-R(3,4)*((1+x)*(1+x*x)/2+2*(1+x)*u*u)+3*u*u*(1+x+x*x)+(2*x-1)*(5*x+R(1,2))/4+R(1,5)
            check('endpoint',(slack-cost).subs(u,R(1,2))-(2*x**3+78*x*x-107*x+41)/16+R(1,5))
            sign('positive endpoint',107**2<4*78*(41-R(16,5)))
        else:
            check('agreement mass',m-2*(1+x)+t*v*v*(1+x-2*v)+t*sec(F))
            check('agreement moment',2*S.subs(t,0)-(1+x+x*x-v*(1+x+v)))
    k=vote(u,p)[1]
    K=vote(-u,p)[1]
    check('sum after vote',k+K-4*p*(1-t*u*u)/D)
    check('difference after vote',k-K-2*u*(2-t*u*u-t*p*p)/D)
    check('mass secant',diff((p+u)**2*k*k,p)-2*k**3*(4+t*u*(p-3*u)))
    A=vote(-vote(v,x)[1],1)[1]
    check('slope perturbation',A-(2-x-v)/4-t*vote(v,x)[1]*(v*(x-v)/2+A*(1+vote(v,x)[1]))/2)
    H=4*u*(8*u*u-2)**2-7*(8*u*u+2*u-4)
    sign('herd polynomial',all(a>0 for a in Poly(H.subs(u,u+R(27,40)),u).all_coeffs()))

def opening():
    L=inner(v,z,w)
    check("origin slope",diff(L,v).subs({v:0,w:z/(2*i)})-(1-i)*(3*i-1-t*z*z*(1+i)/2)/(16*i))
    K=2-t*y*(1+y)
    J=(1-y)*(K-1+y)**2/K
    n=(1-y)/K
    check('J secant',diff(J,y)+2*y-(1-y)*(2-3*n)-t*(3*y*y-1+(1+2*y)*(1-y)*n*n))
    check('J positivity',4*(3*y**4+10*y**3+6*y*y-1)-4*(2+y)**2*(y*y-(1-y)/4)-y*y*(8*y*y+23*y+5))
    P,U=vote(x/2,1)
    m=vote(-x/2,1)[1]
    Pd,V=vote(R(1,2),x)
    d=vote(-R(1,2),x)[1]
    delta=cancel(Pd-P)
    A=cancel((Pd*V-P*U)/delta)
    E=8-t*(1+x*x)
    F=8-t*x*(2+x)
    G=8-t*(2*x+1)
    B=8+t*(2*x-1)
    check('delta',32*x*delta-(1-x*x)*E)
    check('A',(1+x)*E*A-2*(x*x+x+1))
    check('remaining',(1-x*x)*E*(1-Pd)/delta-(2*x-1)*G)
    check('disagreement gap',(m-d)*F*G-2*(1-x)*(24-t*(2*x*x+7*x+2)))
    check('agreement gap',(V-A)*(1+x)*B*E-2*x*(x+2)*(8-t*(2*x*x+x+2)))
    J=(8-5*t)*(2*x*x-1)+t*(1-x)*(2*x**3+4*x*x-4*x-3)
    check('ratio',(A-m)*(1+x)*E*F-2*J)
    check('ratio slack',(1+x)*(2*x-1)-2*(2-x)*(2*x*x-1)-(1-x)*(3+2*x-4*x*x))
    check('distance slack',2*x*x*(x+2)**2-9*(1+x)*(2-x)*(2*x*x-1)-(1-x)*(18+27*x-10*x*x-20*x**3))
    first=8*(8-2*t)*(24-11*t)-(4+3*t)*(8-5*t)*(40-13*t)
    second=54*(8-5*t)*(8-3*t)**2-(9-8*t)*(8+t)**2*(40-13*t)
    check('ratio k',first.subs(t,w+R(1,2))-R(181,8)+R(601,4)*w-w*w*(R(1071,2)-195*w))
    check('ratio j',second.subs(t,w+R(1,2))-R(3571,8)+R(7115,4)*w-w*w*(R(22365,2)-3865*w-104*w*w))
    sign('k,j positive',R(601,4)**2<4*438*R(181,8) and R(7115,4)**2<4*9200*R(3571,8))
    check('reserve',R(7,60)*(R(3,2)-4*t/3)-R(1,4)+(2+3*t/2)/12-(9-3*t)/100-(3-t)/1800)
    sign('strength',R(3,16)*R(5,54)**2/120>R(1,100000))
    check('copying',(R(1,4)-m*m)**2-(1-4*a*a)*(a*a-m*m)-(R(1,4)+m*m-2*a*a)**2)
    for p in [R(1,4),R(4,5)]:
        for B,K in [(R(1,10),R(1,6)),(R(7,30),R(7,24))]:
            for h in [R(4,7),1]:
                sign('last reserve',K-B*(1+p)/2-3*h*(1-p)**2/20-7*B**2/(16*h*h)>0)

def baseline():
    P,U=vote(x/2,y)
    M=vote(-x/2,y)[1]
    B=cancel((P*U*U+(1-P)*M*M)/4)
    i,j=t*x*x,t*y*y
    L=64-(16+4*j)*i+i*i
    check('baseline',(64*B-4*y*y)*L-4*x*x*(48-16*j+4*j*j-(8+j)*i))
    check('B_y',L**2*diff(B,y)-8*y*(4-i)**3)
    check('B_x',L**2*diff(B,x)-2*x*(192-64*(i+j)+4*(i-j)**2+i*i+12*j*j+4*i*i*j))
    check('lower',4*(48-16*j+4*j*j-(8+j)*i)-(3-j)*L-16*j*j-i*(16-8*j-4*j*j-(3-j)*i))

if __name__=='__main__':
    try:
        for section in (common,last,middle,opening,baseline):
            section()
        print(f'[PASS] {count} exact checks for A, B, C, D and F')
    except Exception as e:
        print(f'[FAIL] {section.__name__} {str(e)[:120]}')
        raise SystemExit(1)

