"""Independent exact checks of the stopped insertion and six-strongest reductions."""
from fractions import Fraction as Q
from sympy import symbols, diff, cancel, factor
from random import Random

def require(condition,label):
    if not condition:
        raise ValueError(label)

def D(v,t): return 2+v*(t-v)
def K(v,t): return (v+t)/D(v,t)
def p(v,t): return (v+t)*D(v,t)/(4*t)

def algebra():
    v,u,t,z,c,d,b,a,g,h,j,y=symbols('v u t z c d b a g h j y')
    r,s=K(v,t),K(-v,t)
    P,H=p(v,t),p(-v,t)
    k=t*(t*t-u*u)/(t*t+u*u)
    def star(X): return X-k*diff(X,t)
    def at0(X): return X-v*diff(X,v)
    R=(v+t)**2/(4*t)
    S=(v-t)**2/(4*t)
    poly=(a*R+g*P+h*S+j*H)
    def at(X,w): return X.subs(v,w)
    B=(d-K(v,c))**2*p(v,c)/(4*d)
    A=(v+c)*D(v,c)
    L0=p(0,b)*at(B,b/2)
    logJ=1/(v+c)+(c-2*v)/D(v,c)-2*diff(K(v,c),v)/(d-K(v,c))
    L=p(v,b)*at(B,K(v,b))
    scale=t*(t*t-v*v)/(t*t+v*v)
    # Polynomial/rational identities, denominators positive in the stated interiors.
    terms=[
        P+H-1,P*r-R,H*s-S,R-S-v, P*(r-v)-(1-v*v)*(t*t-v*v)/(4*t),
        H*(s+v)-P*(r-v), diff(P,t)+v*(2-v*v-t*t)/(4*t*t),
        R-t*diff(R,t)-v*(t+v)/(2*t),
        R-v*P-scale*(diff(R,t)-v*diff(P,t)),
        S-t*(t-v)/(t+v)*diff(S,t),
        star(R)-star(S)-v,
        (r+s-t)*D(v,t)*D(-v,t)-t*v*v*(t*t-v*v),
        diff(poly,v,2)*2*t-(a+h+3*v*(j-g)),
        poly+(u-v)*diff(poly,v)-at(poly,u)+(u-v)**2*(a+h+(2*v+u)*(j-g))/(4*t),
        at0(P)-(t+v**3)/(2*t),at0(H)-(t-v**3)/(2*t),
        at0(R)-(t*t-v*v)/(4*t),at0(S)-at0(R),
        diff(r,t)*(t-v)**2/(r-v)**2-2/(1-v*v),
        diff(s,t)*(t+v)**2/(s+v)**2-2/(1-v*v),
        diff(K(v,c),v,2)*D(v,c)**3/2-(c**3+(6-3*c*c)*v+3*c*v*v+v**3),
        2*D(-v,z)**2*(Q(1,2)-(1-v*v)*at(diff(K(v,z),v),-v))
           -(z-v)*((2-v*v)*z+2*v-3*v**3),
        diff(B,v)/B-logJ,
        at(diff(B,v),0)-(d-c/2)*((2+c*c)*(d-c/2)/c-(2-c*c))/(16*d),
        at(diff(L,v),0)/L0-(2+b*b)/(2*b)-(2-b*b)*at(logJ,b/2)/4,
        (c-K(b/2,c))*D(b/2,c)-(c-b/2)*(1+c*b/2),
        (2-v*v)**2-c*c*v*v-4*(1-v*v)**2-v*v*(4-c*c-3*v*v)
    ]
    for i,X in enumerate(terms):
        if cancel(X)!=0: raise ValueError('rational identity '+str(i+1)+' '+str(factor(X))[:66])
    for m,n in [(3,2),(5,3)]:
        qp=n*(y+v**3)*(2-y*y+y*v)-m*v*(1+y*v)*(2+v*(y-v))
        require(cancel(diff(qp,y,2)+2*n*y+2*m*v**3+2*n*(v**3+2*y-v))==0,'concavity')
        lo,hi=((1-10*v*v,2-6*v-3*v*v+5*v**3) if m==3
               else (1-16*v*v,3-10*v-5*v*v+8*v**3))
        require(cancel(qp.subs(y,2*v)-v*(2+v**2)*lo)==0,'left endpoint')
        require(cancel(qp.subs(y,1)-(1+v)*hi)==0,'right endpoint')
    print('[PASS]',len(terms),'identities and both probability tests')

def constants():
    bounds=[
        (Q(3,16),Q(1,4)),(3*Q(1,18),Q(1,4)),
        (Q(21,20),Q(8,7)),(Q(2,5),Q(1,2)),
        (Q(9,16)*Q(25,36),Q(2,5)),(Q(1,256),Q(1,144)),
        (Q(1,5)+Q(1,256)+Q(6,64),Q(5,16)),
        (Q(9,64),Q(1,6)),(Q(33,64)*Q(5,3)*Q(9,8),1),
        (Q(33,64)*Q(8,5)*Q(89,80)*Q(137,128),1),
        (Q(33,64)*Q(8,5)*Q(17,16)*Q(73,64),1),
        (Q(9,16)**2/4,Q(9,50)),(Q(10,128),Q(9,100)),
        (Q(3,10),Q(36,29)**2*Q(16,81)),
        (Q(16,23)+Q(1,7)-2*Q(3,10)*Q(36,13),-Q(4,5)),
        (Q(8,7)+Q(7,16)-(2-Q(7,8)**2)/5,Q(27,20)),
        (2*Q(27,20)*Q(9,16)*Q(23,16)*(1-Q(23,36)),Q(4,5)),
        (Q(4,5)*Q(13,36),Q(7,24))
    ]
    for i,(x,y) in enumerate(bounds):
        require(x<y,'constant '+str(i+1))
    print('[PASS]',len(bounds),'strict rational comparisons')

def mass(sequence):
    def visit(i,n,A,B):
        if n==4: return A
        if i-n==4: return B
        if i==len(sequence): return max(A,B)
        t=sequence[i]
        w=(B-A)/(t*(B+A))
        if w>=1: return visit(i+1,n,A,B)
        if w<=-1: return visit(i+1,n+1,A,B)
        C=A*(1-w)*(2+t*(1+w))/4
        D=B*(1-w)*(2-t*(1+w))/4
        return visit(i+1,n+1,C,D)+visit(i+1,n,A-C,B-D)
    return visit(0,0,Q(1,2),Q(1,2))

def branch(b,c,d):
    if b>=2*c or d<=K(b/2,c):return 'copy'
    w=b/2
    dr=d-K(w,c)
    J=p(w,c)*dr**2/(4*d)
    der=J*((2+c*c-3*w*w)/((c+w)*D(w,c))-2*(2-c*c+2*c*w+w*w)/(D(w,c)**2*dr))
    m=(2+b*b)*J/(4*b)+der*(2-b*b)/8
    if m<=0:return 'slope'
    Z=16*c*m
    require(3*Z<=b and Z<=dr,'Z cut')
    return Z

def mixtures():
    rng=Random(711206)
    counts={k:0 for k in ['copy','slope','curved','small z','third','delete','join']}
    for j in range(20000):
        if min(counts.values())>=12:break
        b,c,d=(Q(x,1000) for x in rng.sample(range(1 if j%3 else 805,1000),3))
        if d>=c or b*8<d*7:continue
        T=branch(b,c,d)
        cat=T if isinstance(T,str) else ('small z' if j%2 else 'curved')
        if counts[cat]>=12:continue
        a=min(b,d/2)/3
        z=(a+c)/2
        if cat=='small z': z=T*Q(2,3);a=z/2
        h=a*Q(3,5)
        for i,(x,y) in enumerate([(h,(a+c)/2),(h*Q(5,4),h)]):
            row=(x,y,z,b,c,d)
            compare(row,i,h,a,x/2 if i else Q(0))
        counts[cat]+=1
    for j in range(12):
        c=Q(92+j%7,100)
        d=c-Q(1,100)
        b=Q(j+20,500)
        a=b/2
        h=3*a/4
        x,y=h*Q(6,5),h*Q(7,6)
        require(8*b<d and d>c*(6-c*c)/(4+2*c*c),'small fourth')
        require(mass((x,y,h,b,c,d))<mass((x,y,b,c,d)),'deletion')
        counts['delete']+=1
        for b in (d/8,d*Q(7,8),c*Q(5,6)):
            a=min(b,d)/2
            h=2*a/3
            x,y=h*Q(6,5),h*Q(7,6)
            compare((x,y,h,b,c,d),2,h,a,K(-x/2,y))
            counts['third']+=1
        b=Q(1,3)
        d=K(b/2,c)
        a=d/4
        h=3*a/4
        compare((h,c/2,d*Q(4,5),b,c,d),0,h,a,Q(0))
        counts['join']+=1
    require(min(counts.values())>=12,'missing mixture cases '+str(counts))
    print('[PASS]',sum(counts.values())+sum(counts[k] for k in ('copy','slope','curved','small z')),
          'exact comparisons, including 12 threshold cases and 12 direct deletions')

def compare(row,i,h,a,u):
    require(0<=u<h<a,'informative weak voter')
    lam=a*(h*h-u*u)/(h*(a*a-u*u))
    omit=mass(row[:i]+row[i+1:])
    swap=mass(row[:i]+(a,)+row[i+1:])
    require(mass(row)<(1-lam)*omit+lam*swap,'stopped mixture '+str(row))

if __name__=='__main__':
    try:
        algebra()
        constants()
        mixtures()
    except (ValueError,ArithmeticError) as exc:
        print('[FAIL]',exc)
        raise SystemExit(1)
