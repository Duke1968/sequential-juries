"""Rational slope certificate for the five-vote opening exchange."""
S=1<<24

class R:
    def __init__(self,l,h):
        assert l<=h
        self.l,self.h=l,h
    def __add__(self,y):
        b=wrap(y)
        return R(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):return R(-self.h,-self.l)
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        b=wrap(y)
        c=[x*y for x in (self.l,self.h) for y in (b.l,b.h)]
        return R(min(c)//S,-((-max(c))//S))
    __rmul__=__mul__
    def __truediv__(self,y):
        b=wrap(y)
        assert b.l>0
        return R(self.l*S//(b.h if self.l>=0 else b.l),
                 -((-self.h*S)//(b.l if self.h>=0 else b.h)))
    def __rtruediv__(self,y):return wrap(y)/self
    def __pow__(self,k):
        assert k>=1
        return self if k==1 else self**(k-1)*self

def wrap(q):return R(q*S,q*S) if isinstance(q,int) else q
def beta(t):return (12-4*t+t*t)/16
def coeffs(u,z,t):
    D=2-t*u*(z+u)
    E=2+t*u*(z-u)
    if min(D.l,E.l)<=0:return None
    return ((z+u)/E,(z-u)/D,(2+t*(z*z-3*u*u))/(4*z),
            (z+u)*(2+t*(u*u+2*z*u-z*z))/(4*z*E),
            (z-u)*(2+t*(u*u-2*z*u-z*z))/(4*z*D))

def less(x,y):return R(min(x.l,y.l),min(x.h,y.h))

def check(x,t,z=None):
    a=2*(x*x+x+1)/((1+x)*(8-t*(1+x*x)))
    d=2*(2*x-1)/(8-t*(2*x+1))
    J=(8-5*t)*(2*x*x-1)+t*(1-x)*(2*x**3+4*x*x-4*x-3)
    if J.h<=0:return True
    alpha=R(0,J.h)/((2*x-1)*(24-t*(2*x*x+7*x+2)))
    b=beta(t)
    if z is None:
        b=less(b,(1+a)/(2+t/4))
        return (b*(beta(t/4)*d-(a-d)**2/(12*a))-alpha*a).l>0
    if z.h<a.l:return True
    z=R(max(z.l,a.l),z.h)
    lo,hi=coeffs(d,z,t),coeffs(a,z,t)
    if lo is None or hi is None:return False
    r,s,p,B,c=lo
    u,v,q,f,g=hi
    b=less(b,(1+r)/(2+t/4))
    P=p-alpha*q
    D=c+alpha*q*(s-v)
    if P.l<=0 or (d/z-alpha*q*(r-v)).l<=0:return False
    h=r-s
    # Upper bound for max of D*y-P*y^2/2 on [0,h].
    if h.h*P.l>=D.h*S:
        cost=R(0,-((-D.h*D.h)//(2*P.l)))
    else:
        y=R(h.h,h.h)
        cost=R(D.h,D.h)*y-R(P.l,P.l)*y*y/2
    L=b*(beta(t*z*z)*d-alpha*q*(r*r-s*s)/2-alpha*q*(s-v)*s-cost)
    U=alpha*(f*u+q*(u*u-r*r)/2-b*g*v)
    if r.l>=S:
        L=L+(1-b)*less(B,d/z-alpha*q*(r-v))*r
    return (L-U).l>0

def certify(box,k=0):
    assert k<72
    if len(box)==3 and box[2].l>=S:
        x,t,z=box
        T=min(t.h,-((-S**3)//(z.l*z.l)))
        if T<t.l:return 1,k
        box=[x,R(t.l,T),z]
    if check(*box):return 1,k
    axis=max(range(len(box)),key=lambda j:(box[j].h-box[j].l)*(6,1,2)[j])
    lo,hi=box[axis].l,box[axis].h
    mid=(lo+hi)//2
    assert lo<mid<hi
    def half(l,h):return certify(box[:axis]+[R(l,h)]+box[axis+1:],k+1)
    m,r=half(lo,mid)
    n,s=half(mid,hi)
    return m+n,max(r,s)

def main():
    if not __debug__:raise RuntimeError("assertions disabled")
    box=[R(7*S//10,S),R(0,S)]
    for name,sub in [('small',box),('large',box+[R(0,S)]),
                     ('above opener',box+[R(S,5*S//2)])]:
        n,d=certify(sub)
        print('[PASS]',name,'third ability,',n,'rational boxes, depth',d,flush=True)

if __name__=='__main__':
    try:main()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__)
        raise SystemExit(1)

