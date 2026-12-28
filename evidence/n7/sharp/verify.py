"""Scalar checks, exact 5,040-order witness, and local comparisons at one algebraic limit."""
import sys
from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations,product
base=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(base/'regimes'),str(base/'core')]
from exact import rho,joint,scores,advance,root
from cluster import I,S

def point(a):
    return I.cover(a,a)
zero=point(0)
one=point(1)

class D:
    """Forward derivative over dyadic intervals, nestable for mixed partials."""
    def __init__(self,v,d):
        self.v,self.d=v,d
    def coerce(self,b):
        if isinstance(b,D):return b
        assert type(b)==int
        return D(self.v*0+b,self.v*0)
    def __neg__(self):return D(-self.v,-self.d)
    def __add__(self,b):
        b=self.coerce(b)
        return D(self.v+b.v,self.d+b.d)
    __radd__=__add__
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        b=self.coerce(b)
        return D(self.v*b.v,self.d*b.v+self.v*b.d)
    __rmul__=__mul__
    def __truediv__(self,b):
        b=self.coerce(b)
        c=self.v/b.v
        return D(c,(self.d-c*b.d)/b.v)

def inside(v,a,b):
    assert v.l>Q(a)*S and v.h<Q(b)*S,(v,a,b)

def sq(x):return x*x
def K(t,v,w):return (w+v)/(2+t*v*(w-v))
def P(t,v,w):return (w+v)*(2+t*v*(w-v))/(4*w)
def g(v,w):return sq(w-v)/(4*w)

def opening(t,x,y,d,C):
    U=K(t,x/2,y)
    m=K(t,-x/2,y)
    u=K(t,U,d)
    s=K(t,m,d)
    k=K(t,-u,C)
    l=K(t,-s,C)
    A=P(t,x/2,y)*P(t,U,d)*P(t,-u,C)
    B=P(t,-x/2,y)*P(t,m,d)*P(t,-s,C)
    return k,l,A,B,U,m,u,s

def center(t):
    r=t*0+1
    s=K(t,K(t,-r/2,r),r)
    C=(2+s-t*s*s)/(1+t*s)
    k,l,A,B,U,m,u,s=opening(t,r,r,r,C)
    R=B/A
    j=K(t,K(t,k,r),r)
    Q1=sq(1-t*k*k)*(1-k)*(3+k+t*k*(1-k))/(8*sq(2+t*k*(1-k)))
    alpha=(1-t)/2
    E=alpha*((1+alpha)*j/4-r/4-sq(j-r/2)/(8*j))
    return C,k,j,R,Q1,E,Q1-R*E

def T(t,l,a,b,z):
    def H(v):return g(v,b)+P(t,-v,b)*g(K(t,-v,b),z)
    return g(l,a)+P(t,l,a)*H(K(t,l,a))+P(t,-l,a)*H(K(t,-l,a))

def H(t,k,a,b):
    return P(t,k,a)*sq(b+K(t,k,a))/(4*b)

def tangent(fun,t,v,a,b,z=None):
    # derivative in h at h=0 of f(m+h,m-h) with m=(a+b)/2
    m=(a+b)/2
    hold=lambda x:D(x,x*0)
    args=[hold(t),hold(v),D(m,m*0+1),D(m,m*0-1)]
    if z is not None:args.append(hold(z))
    return fun(*args).d

def local_grad(t0,C0,i):
    # Coordinates C-C*,1-y,y-x,x-c,c-b,b-l.
    dx=-int(i in (1,2))
    dy=-int(i==1)
    dc=-int(i in (1,2,3))
    db=-int(i in (1,2,3,4))
    dl=-int(i in (1,2,3,4,5))
    dC=int(i==0)
    C=D(C0,point(dC))
    x=D(one,point(dx)); y=D(one,point(dy)); d=D(one,zero)
    c=D(one,point(dc)); b=D(one,point(db))
    lt=opening(D(t0,one),d,d,d,D(C0,zero))[1].d
    l0=opening(D(t0,zero),x,y,d,C)[1].d
    t=D(t0,(point(dl)-l0)/lt)
    k,l,A,B,*_=opening(t,x,y,d,C)
    j=K(t,K(t,k,b),c)
    v=tangent(H,t,k,b,c)+(B/A)*tangent(T,t,l,b,c,j)
    return v.d

def slots(t,C,j,i,mask1,mask2):
    # Derivative of normalized gain, varying a single position.
    a=[D(one,point(int(i==q))) for q in range(5)]
    x,y,d,b,c=a
    t=D(t,zero); C=D(C,zero); j=D(j,zero)
    k,l,A,B,U,m,u,s=opening(t,x,y,d,C)
    def moment(v):
        return P(t,v,d)*sq(K(t,v,d))+P(t,-v,d)*sq(K(t,-v,d))
    F=P(t,x/2,y)*moment(U)+P(t,-x/2,y)*moment(m)
    G=H(t,k,b,c)-k
    alpha=(1-t)/2
    first=mask1*(b-l)
    second=mask2*(c-l-alpha*first)
    N=alpha*((x*0+1+2*g((x*0+1)/2,j))*first+j*second)/4
    return (F+4*C*(A*G+B*N)).d

tlo=Q('0.08240407537319882183')
thi=Q('0.08240407537319882184')
def pair_probability(t,k,a,b):return P(t,k,a)*P(t,K(t,k,a),b)
def scalar_check():
    t=D(I.cover(Q('.0824'),Q('.08241')),one)
    r=D(one,zero)
    C,k,j,R,d,e,gap=center(t)
    _,_,A,B,U,m,u,s=opening(t,r,r,r,C)
    boxes=[(U,'.742','.743','-.093','-.091'),(m,'.257','.259','.099','.101'),
        (u,'.864','.865','-.130','-.128'),(s,'.624','.625','-.012','-.010'),
        (C,'2.465','2.466','-1.85','-1.83'),(k,'.908','.909','.41','.43'),
        (j,'.973','.974','.07','.08'),(R,'.277','.278','.06','.07'),
        (d,'.0096','.0098','-.063','-.061'),(e,'.0349','.0351','-.086','-.083')]
    for v,l,h,dl,dh in boxes:
        inside(v.v,l,h)
        inside(v.d,dl,dh)
    inside(gap.d,'-.042','-.040')
    inside(K(t,-m,r).v,'.375','.377')
    p=tangent(pair_probability,t.v,k.v,one,one)
    inside(p,'.214','.216')
    # Rational endpoint signs; no rounding for the narrow bracket.
    for x,sgn in [(Q('.0824'),1),(Q('.08241'),-1),(tlo,1),(thi,-1)]:
        _,v,z,_,dh,dt,psi=center(x)
        assert psi*sgn>0
        assert tangent(H,x,v,Q(1),Q(1))==dh
        assert tangent(T,x,Q(1),Q(1),Q(1),z)==-dt
    assert Q('2.465197359983933846')<center(thi)[0]<center(tlo)[0]<Q('2.465197359983933847')
    print('[PASS] scalar root, derivatives and rational endpoint signs')

def class_check():
    p=Q('0.287061100418')
    c=Q('2.465197359983')
    z=Q('0.973512219335')
    t=I.cover(tlo,thi)
    C,k,j,R,d,e,gap=center(t)
    alpha=(1-t)/2
    ep=alpha*((1+alpha)/4-(1-one/(4*j*j))/8)
    inside(ep,'.12','.13')
    inside(R*ep,'.03','.04')
    inside(opening(D(t,one),D(one,zero),D(one,zero),D(one,zero),D(C,zero))[1].d,'.5','2')
    inside((tangent(pair_probability,t,k,one,one)-d/j)/2,'.10','.11')
    assert p*p<tlo<thi<(p+Q(1,10**12))**2
    inside(C,c,c+Q(1,10**12))
    inside(j,z,z+Q(1,10**12))
    def score(i,h):
        sequence=[p]*7
        sequence[i]=p*c
        sequence[h]=p*z
        ab=[x.as_integer_ratio() for x in sequence]
        states=root(ab[0])
        total=(1<<99)+(ab[0][0]<<98)//ab[0][1]
        for n,b in enumerate(ab[1:],2):
            states,v=advance(states,b,n,100)
            total+=v
        return total
    data={(i,h):score(i,h) for i,h in permutations(range(7),2)}
    assert len(data)==42
    best=data.pop((3,6))
    assert Q(best-max(data.values())-35,2**100)>Q(5,10**6)
    bounds=[('.280','.285'),('.377','.387'),('.498','.517'),('.061','.129'),('.043','.102')]
    for m,n in product(range(2),repeat=2):
        for i,(a,b) in enumerate(bounds):
            inside(slots(t,C,j,i,m,n),a,b)
    for i,(a,b) in enumerate([('.022','.023'),('.044','.045'),('.025','.026'),
                              ('.053','.054'),('.096','.097'),('.147','.148')]):
        inside(local_grad(t,C,i),a,b)
    print('[PASS] 42 central classes, four copying patterns and six directional signs')

def witness():
    n=10**20
    p=28706110041801080205
    row=(97351221933569179431,n-4,n-3,n-2,n-1,n,246519735998393300000)
    a=tuple(Q(p*j,n*n) for j in row)
    assert a[6]/a[5]==Q('2.465197359983933')
    data=dict(scores(a,180))
    assert len(data)==5040
    first,second,third=sorted(data,key=data.get,reverse=True)[:3]
    assert first=='3456120' and second=='3456210' and data[third]+35<data[second]
    assert data[first]-data[second]-35==15824352301424642
    for o in (first,second):
        value=joint(a,o)
        assert value==rho(a,o)
        assert data[o]<=value*2**180<data[o]+35
    print('[PASS] unique 3456120 at ratio 2.465197359983933, 5,040 competitors and both state likelihoods')

if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        scalar_check()
        class_check()
        witness()
    except Exception as exc:print('[FAIL]',type(exc).__name__,exc);sys.exit(1)
