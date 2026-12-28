"""Independent rational identities for n7/moment/README.md. No code imports from the proof."""
from sympy import Rational as R, symbols, diff, cancel, together, Poly

v,b,t,B,k,d,h,q,u,y,X,T,s,c = symbols("v b t B k d h q u y X T s c")
count=0

def check(label,f):
    global count
    if cancel(together(f)) != 0:
        raise ArithmeticError(label)
    count+=1

def positive(label,condition):
    global count
    if not condition:
        raise ArithmeticError(label)
    count+=1

def vote(v,b):
    # Integrals of signal density under the two states.
    minus_v_over_b=-v/b
    m=(1-minus_v_over_b)/2
    delta=b*(1-minus_v_over_b**2)/4
    P=m+v*delta
    return cancel(P),cancel((v*m+delta)/P)

def moment(t,B):
    return t+(B-t)*(1-t)**2/((2-t)**2-t*B)

def single():
    p,r=vote(v,b)
    p2,r2=vote(-v,b)
    check('normalization',p+p2-1)
    check('expected magnitude',p*r+p2*r2-(b*b+v*v)/(2*b))
    check('posterior mean',p*r-p2*r2-v)
    check('moment',p*r*r+p2*r2*r2-moment(v*v,b*b))
    H=moment(t,B)-t
    W=4*diff(H,B)
    D=-4*diff(H,t)
    K=t+k*(1-t)
    check('W',W.subs(B,K)-(1-t)/(1-k*t/4)**2)
    check('initial slope',diff(moment(t,B),t).subs(t,0)-(3-B+B*B/4)/4)
    check('switch slope',diff(moment(t,B),t).subs(t,B)-(3+B)/4)
    check('curvature',diff(H,t,2).subs(B,K)-2*(k**3+16-8*k+4*t*(1-k))/(4-k*t)**3)
    check('D',D.subs(B,K)-(1-t+3*k*(1-t)/4)-k*(1-t)*(16*(1-k)+32*t+8*k*t-4*k*t*t-3*k*k*t*t)/(4*(4-k*t)**2))
    check('W slope',-diff(W,t).subs(B,K)-16*(2-k)*(t+2)/(4-k*t)**3)
    check('W curvature',-diff(W,t,2).subs(B,K)-32*(8-8*t-3*t*t+(4*t+2*t*t)*k-3*k*k)/((1-t)*(4-k*t)**4))
    # tau is the square of the physical unit, represented by c here.
    scaled=moment(c*s,c*B)/c
    Z=4-c*c*s*(B-s)/(1-c*s)
    check('gap',diff(scaled,s).subs(s,0)-(3-c*B+c*c*B**2/4)/4)
    check('boundary',scaled-B/4-3*s/4+c*s*(B-s-c*(B-s)**2/Z)/4)

def opening():
    T=y*y
    P,U=vote(X*y/2,y)
    Q,V=vote(y/2,X*y)
    m=vote(-X*y/2,y)[1]/y
    d=vote(-y/2,X*y)[1]/y
    E=8-T*(1+X*X)
    F=8-T*X*(2+X)
    D=8-T*(2*X+1)
    delta=(1-X*X)*E/(32*X)
    a=2*(X*X+X+1)/((1+X)*E)
    check('delta',Q-P-delta)
    check('barycenter',Q*V-P*U-y*delta*a)
    check('residual weight',(1-Q)*(1-X*X)*E-delta*(2*X-1)*D)
    check('m',m*F-2*(2-X))
    check('d',d*D-2*(2*X-1))
    check('rotated difference',(m-d)*F*D-2*(1-X)*(24-T*(2*X*X+7*X+2)))
    J=(a-m)*(1+X)*E*F/2
    check('J',J-(8-5*T)*(2*X*X-1)-T*(1-X)*(2*X**3+4*X*X-4*X-3))
    check('opening margin',(1+X)*(2*X-1)-2*(2-X)*(2*X*X-1)-(1-X)*(3+2*X-4*X*X))
    positive('insertion',max(1-R(25,36),R(8,27),R(5,18))<R(9,16)**2)
    positive('copying',R(4,5)**2<3*(6*R(5,64))**2 and R(11,24)**2<R(4,12))

def swap():
    P,r=vote(v,b)
    Q,s=vote(-v,b)
    U,V=r**2,s**2
    lam=diff(moment(t,B),B).subs({t:v**2,B:b**2})
    lag=(1-b*b)/(1-v*v)
    J=1/(1-v*v*(1-lag)/4)
    check('sum',r+s-b*J)
    check('product',r*s-(1-lag)*J/4)
    check('mean magnitude ratio',(r-s)/(r+s)-v*(1+lag)/(2*b))
    check('confirmation',P*diff(U,b)/(2*b)-(1-v*v)*U/(2*b*b))
    check('dissent',Q*diff(V,b)/(2*b)-(1-v*v)*V/(2*b*b))
    check('weight',-diff(P,b)*(U-V)/(2*b)-lam*((r-s)/(r+s))**2)
    K=1-d
    Y=t+K*(1-t)
    J=1/(1-K*t/4)
    W=(1-t)*J**2
    m=t+K*(1-t)**2*J/4
    omega=Y*J*J-K*J/2
    ell=4*(W-1+(1-Y/2)*m+(omega*m-(K*J/4)**2)/2)/W
    bound=12*t*t-13*t+4+d*(24+43*t+21*t*t-6*t**3)+d*d*(36-63*t+21*t*t+6*t**3)+d**3*t*(33-57*t+6*t*t)+3*d**4*t*t*(1-2*t)
    check('left derivative',24*(4-K*t)*(R(2,3)-ell)-bound)
    check('sum square',((1-d)*(1-d*q**2)/(1-h*h)**2).subs({q:v/b,h:(r-s)/(r+s),d:lag})-(r+s)**2)
    A=(1-d)*(1-d*q*q)/(1-h*h)**2
    U=A*(1+h)**2/4
    V=A*(1-h)**2/4
    for theta in [0,R(1,2)]:
        P=(1+theta)*(1+h)**2-7*h*(1-h)**2/2+22*h**3/5
        L=1-U+(U-V)*(7*(1+h*h)*V/(4*(U+V))-11*h*h/10)+theta*(9*(1-d)*q*q/(4*(1-d*q*q))-U)
        check('right derivative',L-1+(1-d)*((1-d*q*q)*P/(1-h*h)**2-9*theta*q*q/(1-d*q*q))/4)
    F=(1-d)*((1-d*q*q)*P/(1-h*h)**2-9*q*q*(1+d*q*q)/2)
    B1,B2=P/(1-h*h),P/(1-h*h)**2
    repl=q*(1+d)/2
    check('convexity',diff(F.subs(h,repl),q,2)/(1-d)-(d*diff(B1,h,2)+(1-d)**2*diff(B2,h,2)/4-9-54*d*q*q).subs(h,repl))
    # Positive coefficients after translating h=1/4 are unnecessary. Use power-series remainders.
    check('B1',B1-R(3,2)+h/2-(10*h*h+2*h**3/5)/(1-h*h))
    slope=(1+d)**2*(120*d+75*(1-d)**2)-216*d
    low=(1+d)**2*(20*d+R(11,2)*(1-d)**2-9)+slope/16
    check('slope',slope-75*d**4-120*d**3-90*d*d+96*d-75)
    check('minimum',16*low-(163*d**4+440*d**3+410*d*d-64*d+19))
    slack=R(4,3)-F.subs(h,repl)
    lower=36000*(1+d)**4*slack.subs(q,1/(2*(1+d)))
    positive('lower endpoint',min(Poly(cancel(lower),d).all_coeffs())>0)
    upper=90*(d-2)**2*(d+4)**2*slack.subs(q,R(2,3))
    check('upper endpoint',upper.subs(d,u+R(1,2))-(-80*u**6-768*u**5-3793*u**4+3945*u**3+9288*u**2-1161*u/4+R(9477,16)))
    positive('upper slack',9288-R(3945,2)-R(3793,4)-R(768,8)-R(80,16)>6200 and R(9477,16)>R(1161,8))

if __name__=='__main__':
    try:
        for section in (single,opening,swap):
            section()
        print(f'[PASS] {count} one-vote, ordering, derivative and endpoint checks')
    except Exception as exc:
        print(f'[FAIL] {section.__name__} {str(exc)[:110]}')
        raise SystemExit(1)

