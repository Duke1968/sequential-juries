"""Strongest-third eliminations on high inputs. No original proof module imported."""
from itertools import permutations,product
from collections import Counter
from fractions import Fraction as Q
from sympy.polys.fields import field
from sympy import QQ

def require(ok,name):
    if not ok:
        raise ArithmeticError(name)

def ranks():
    groups=Counter()
    left=set()
    all_sort=0
    for indices in permutations(range(6)):
        x,y,w,c,d,e=indices
        if x<y and w<d and e<c<d:
            all_sort+=1
        if x>y or e!=0:
            continue
        word=f'{x}{y}6{w}{c}{d}{e}'
        if max(w,c)<d:
            kind='sort'
        elif max(w,d)<c:
            kind='late'
        elif x<min(d,c):
            kind='sixth'
        elif c<x<d:
            kind='first6'
        elif d<x<c:
            kind='middle'
        elif c<d and w<y:
            kind='reverse'
        else:
            kind='left'
            left.add(word)
        groups[kind]+=1
    require(all_sort==45 and groups==Counter(sort=20,late=20,sixth=8,first6=3,
             middle=3,reverse=2,left=4),'partition')
    require(left==set('3465210 3564210 4563210 3465120'.split()),'survivors')
    hist=Counter(1+j*(1+i*m) for m,i,j in product((0,2),(1,-1),(1,-1)))
    require(hist==Counter({0:3,2:3,4:1,-2:1}),'margins')
    for h in (Q(1,2),Q(7,8),Q(1)):
        for t in (Q(0),Q(1,2),Q(1)):
            a=3*h/2/(2+t*h*h/4)
            require(2*h/3<=a<=3*h/4,'agreement cutoff')
    return 60

def identities():
    F,a,z,u,v,t,r,p,b,h=field('a,z,u,v,t,r,p,b,h',QQ)
    n=0
    def eq(lhs,rhs,name):
        nonlocal n
        require(lhs==rhs,name)
        n+=1

    def D(s,h):return 2+t*s*(h-s)
    def K(s,h):return (s+h)/D(s,h)
    def P(s,h):return (s+h)*D(s,h)/(4*h)
    delta=1-z
    for i in (1,-1):
        eq((K(i*a,z)-K(i*a,1))/delta,-2*(1-t*a*a)/(D(i*a,1)*D(i*a,z)),'du')
        eq((P(i*a,z)-P(i*a,1))/delta,i*a*(2-t*a*a-t*z)/(4*z),'dp')
        l,m=K(i*u,z),K(i*v,1)
        E=i*(u+v)/2
        A=(l+m)/2
        C=(z+1)/2
        d=(v-u)/delta
        eq((m-l)/delta,2*(1-A*t*E+i*(1-A*t*(C-2*E))*d)/(D(i*u,z)+D(i*v,1)),'dr')
        eq((P(i*v,1)-P(i*u,z))/delta,i*((t*C+(2-t*(u*u+u*v+v*v))*C/z)*d+
             t*(u+v)/2-(u*(2-t*u*u)+v*(2-t*v*v))/(2*z))/4,'dpa')
        q=K(i*r,1)
        prob=P(i*r,1)
        active=prob*(h-q)**2/h
        B=1-q/h
        eq(a*active+b*active.diff(r),
           (a*prob+i*b*(2+t*(1-3*r*r))/4)*h*B*B-
           i*b*(1+i*r)*(1-t*q*(1-2*i*r))*B/2,'tail tangent')

    X=p
    V=t*X
    def k(d):return t*(d*d-X)/(1-V)
    def den(d):return 4-k(d)*V
    def M(d):return X+(d*d-X)*(1-V)/den(d)
    L=4*(1-V)/(den(1)*den(z))
    eq((1+M(z)-z-M(1)/z)/(1-z),1-M(1)/z-(1+z)*L,'through four')
    eq(-L.diff(X)/t,4*(1-(k(1)-V)/den(1)-(k(z)-V)/den(z))/(den(1)*den(z)),'L slope')
    eq(M(1).diff(X),1-(1-V)*(1+k(1))/den(1)+k(1)*(1-V)*(k(1)-V)/den(1)**2,'moment slope')
    eq(1-2*(1-V)/(4-V)+(1-V)**2/(4-V)**2,9/(4-V)**2,'slope endpoint')
    eq(9/(4-V)**2-QQ(9,16)-9*V/32,9*V**2*(6-V)/(32*(4-V)**2),'linear minorant')
    eq((b-V)/(4-V*b)+V/4-b*(4-V*V)/16,V*b*b*(4-V*V)/(16*(4-V*b)),'convex tangent')
    eq((1+V/2)/4-(1+V/2-(4-V*V)*b/16)/(4-V*b),
       b*(4-4*V-3*V*V)/(16*(4-V*b)),'L majorant')
    eq((M(1)-X).diff(t)/(M(1)-X),X*(-4+2*t*(1+X))/((1-V)**2*den(1)),'scale')
    return n

if __name__=='__main__':
    try:
        print(f'[PASS] {ranks()} ranks and all opening histories, {identities()} exact secant and tangent identities')
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:160])
        raise SystemExit(1)
