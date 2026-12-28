"""Exact scalar and clipping checks for sorting a six-observation opening."""
from pathlib import Path
from fractions import Fraction as Q
import sys
base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base/'topfive'),str(base/'regimes')]
import coefficients as cf
from sympy import symbols, Poly, cancel, ZZ
from cluster import I,S

def box(p,x,lo,hi,dx,y,low,high,dy,zero_corner=False):
    """Clear denominators under x=(lo+hi*X)/(dx*(1+X)) and similarly for y."""
    X,Y=symbols("X Y")
    n,d=cancel(p).as_numer_denom()
    assert d.subs({x:Q(lo,dx),y:Q(low,dy)})>0
    q=Poly(n,x,y,domain=ZZ)
    i,j=q.degree_list()
    u=Poly(X,X,Y,domain=ZZ)
    w=Poly(Y,X,Y,domain=ZZ)
    r=sum(int(a)*(lo+hi*u)**k*(1+u)**(i-k)*dx**(i-k)
          *(low+high*w)**l*(1+w)**(j-l)*dy**(j-l) for (k,l),a in q.terms())
    assert len(r.coeffs())==(i+1)*(j+1)-int(zero_corner) and min(r.coeffs())>0
    if zero_corner:assert r.nth(i,j)==0
    return len(r.coeffs())

def signs():
    v,z,t,Y=cf.v,cf.z,cf.t,cf.one
    gains=[cf.combine(cf.moment(z,Y,u),cf.moment(Y,z,u),-1) for u in (v,-v)]
    n,d=cf.combine(*gains,1)
    counts=[cf.positive(p) for p in list(cf.margins())[:2]]
    counts.append(cf.positive((100*n-(1-z*z)*(2-3*t)*d*3).exquo(1-z)))
    x,T=symbols("x T")
    D=2-T*x*(1+x)
    R=2*(1-x)/D
    M=T*(1-x)*(1+2*x)/D
    counts.append(box(7*R*(1-M)-4*(1-R)*(1+M),x,0,7,16,T,0,1,1))
    F=(1-x*x)*(1-T*x*x)**2/((2-T*x*x)**2-T*T*x*x)
    J=((1-x)**2+F)/4
    G=2*(-x*J.diff(x)-J)
    counts.append(box(27-100*G,x,5,8,8,T,0,1,4))
    for e in (0,1):
        A=(2+T+x)/4
        B=Q(1,2)+Q(8,29)*(T-x)
        cost=Q(5,128)*A*A*(1-Q(13,40)*A/T)/T + Q(125,2496)*(B+e*(4*x/(1+T)-1)/2)
        counts.append(box(Q(3,50)-cost,x,0,1,2,T,13,20,20))
    print('[PASS] exact signs, coefficient counts',*counts,flush=True)

def weak_signs():
    l,h=symbols('l h')
    E=8-h*(1+l*l)
    F=8-h*l*(2+l)
    D=8-h*(2*l+1)
    m=2*(2-l)/F
    d=2*(2*l-1)/D
    a=2*(l*l+l+1)/((1+l)*E)
    Y=Q('.65')
    low=Q('.71375')-Q('.0725')/(Y*(m+d))
    high=Q('.76')+Q('.10125')/Y+Q('.0675')/(Y*(m+a))
    G=E/(32*l)*(2*(2*l-1)*(24-11*h)*(m+d)/((1+l)*E*F)*low-(a*a-m*m)*high)
    f=Q('.0013')+Q('.022')*(1-l)+Q('.05')*(1-l)**2
    counts=[box(a-m,l,8,11,11,h,0,1,4),box(G-f,l,8,11,11,h,0,1,4)]
    X=h
    A=(2+X*(l+Q('.5')))/4
    for i in (0,1):
        T=Q(5,128)*A*A/(l*X)*(1-Q(13,40)*A/X)
        T+=Q(125,2496)/l*(Q('.5')+Q(8,29)*X*(l-Q('.5'))+i*(2*X/(1+l*X)-1)/2)
        gap=f*X**2*(1-l*l)-(1-l*l*X*X)*(T-Q('.06'))
        counts.append(box(gap,l,8,11,11,h,17,20,20,True))
        counts.append(box(gap,l,4,5,5,h,13,17,20))
    print('[PASS] weak third-voter coefficient counts',*counts,flush=True)

def point(q):
    return I.cover(q,q)
one=point(1)
def K(v,b,t):return (v+b)/(2+t*v*(b-v))
def P(v,b,t):return (v+b)*(2+t*v*(b-v))/(4*b)
def lohi(x,w):
    return I(min(x.l,w.l),min(x.h,w.h)),I(max(x.l,w.l),max(x.h,w.h))

def clip(x,w,t):
    r=K(x/2,one,t)
    if r.h<w.l:return True
    def branches(X,Y,Z,copied):
        p=P(X/2,Y,t)
        u,m=K(X/2,Y,t),K(-X/2,Y,t)
        q=P(m,Z,t)
        if not copied:
            h=P(u,Z,t)
            u=K(u,Z,t)
        return [u,K(m,Z,t),K(-m,Z,t)],[p if copied else p*h,(1-p)*q,(1-p)*(1-q)]
    V,p=branches(x,one,w,True)
    U,q=branches(*lohi(x,w),one,False)
    if any(a.l<=b.h for a,b in zip(U,V)):return False
    A,B,E=V
    H=[5*A*A*(1-13*A/(40*w))/16,125*w*B/312,125*w*E/312]
    cost=sum((I(0,max(0,(a-b).h))*h for a,b,h in zip(p,q,H)),point(0))
    return cost.h<(5*w*w/64).l

def clipping():
    def check(x,w,t):
        if clip(x,w,t):return 1
        widths=[x.h-x.l,2*(w.h-w.l),(t.h-t.l)//2]
        j=widths.index(max(widths))
        rows=[x,w,t]
        a,b=rows[j].l,rows[j].h
        assert b-a>1<<42,(x,w,t)
        m=(a+b)//2
        rows[j]=I(a,m)
        n=check(*rows)
        rows[j]=I(m,b)
        return n+check(*rows)
    n=check(I.cover(Q('.6'),1),I.cover(Q('.65'),Q('.75')),I.cover(0,Q('.25')))
    print('[PASS]',n,'dyadic boxes for copying on agreement')

if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        signs()
        weak_signs()
        clipping()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
