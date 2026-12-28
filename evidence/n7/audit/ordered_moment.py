"""Ordered-pair curvature by differentiating before folding the sign variable."""
from math import comb,prod
import numpy as np
import sympy as sy

def require(b,msg):
    if not b:raise ValueError(str(msg))

def controls(terms):
    # Full Bernstein tensor with each entry scaled by positive binomials.
    shape=tuple(max(k[i] for k in terms)+1 for i in range(len(next(iter(terms)))))
    data=np.zeros(shape,dtype=object)
    for k,v in terms.items():data[k]=int(v)
    for i,n in enumerate(shape):
        T=np.array([[comb(n-1-k,j-k) if k<=j else 0 for k in range(n)] for j in range(n)],dtype=object)
        moved=np.moveaxis(data,i,0)
        out=T@moved.reshape(n,-1)
        data=np.moveaxis(out.reshape(moved.shape),0,i)
    require(all(type(x) is int and x>=0 for x in data.flat),'signed control')
    require(sum(data.flat)>0,'zero polynomial')
    for m in (1,2,3):
        x=tuple(m+i for i in range(len(shape)))
        direct=sum(int(v)*prod(X**k*(1+X)**(n-1-k) for X,k,n in zip(x,key,shape))
                   for key,v in terms.items())
        back=sum(int(data[key])*prod(X**k for X,k in zip(x,key)) for key in np.ndindex(shape))
        require(direct==back,('basis check',m))
    return shape,int((data>0).sum()),int((data==0).sum())

def orientation():
    r,t=sy.symbols('r t')
    def step(B,X):
        return X+(B-X)*(1-t*X)**2/((2-t*X)**2-t*t*B*X)
    delta=step(1,r*r/4)-step(r*r,sy.Rational(1,4))
    a,b=sy.cancel(delta/(1-r*r)-sy.Rational(3,64)).as_numer_denom()
    sign=sy.sign(b.subs({r:1,t:0}))
    for p in (a,b):
        q=sy.Poly((sign*p).subs(r,(1+r)/2),r,t,domain='QQ')
        _,zz=q.clear_denoms(convert=True)
        shape,yes,no=controls(zz.as_dict())
        require(no==0,'weak orientation coefficient')
        print('[PASS] orientation',shape,yes,'strict controls',flush=True)

def convexity():
    s,z,C=sy.symbols('s z C')
    B=C*z
    def arc(u):
        den=2+B*u*(1-u)
        a=den**2
        b=B*(1+u)**2
        # Compose X=b/a with the active one-ballot second moment:
        # X + (C-X)(1-X)^2/((2-X)^2-CX).
        bottom=(2*a-b)**2-C*a*b
        top=sy.cancel((b*bottom+(C*a-b)*(a-b)**2)/a)
        return (1+u)*den*top,bottom
    x,y=arc(s)
    r,q=arc(-s)
    def poly(f):return sy.Poly(f,s,z,C,domain='ZZ')
    P=poly(x)*poly(q)+poly(r)*poly(y)
    Q=poly(y)*poly(q)
    require(all(k[0]%2==0 for f in (P,Q) for k in f.monoms()),'parity')
    # For E=P/(4Q), E_rr=(s E_ss-E_s)/(4s^3), r=s^2.
    D=P.diff(s)*Q-P*Q.diff(s)
    N=poly(s)*(D.diff(s)*Q-2*D*Q.diff(s))-D*Q
    require(all(i>=3 and i%2==1 for i,j,k in N.monoms()),'curvature removable factor')
    terms={((i-3)//2,j,k):v for (i,j,k),v in N.terms()}
    shape,yes,no=controls(terms)
    print('[PASS] curvature tensor',shape,yes,'positive',no,'zero',flush=True)
    require(yes==11970,'published positive count')

if __name__=='__main__':
    try:
        orientation()
        convexity()
    except (ValueError,ArithmeticError) as exc:
        print('[FAIL]',str(exc)[:160])
        raise SystemExit(1)
