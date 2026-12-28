"""Dyadic enclosure of the seven position derivatives, including t=0,1 limits."""
from fractions import Fraction as Q
S=1<<60
class I:
    __slots__=('l','h')
    def __init__(self,l,h=None):
        self.l=l
        self.h=l if h is None else h
        assert self.l<=self.h
    @staticmethod
    def cover(l,h):
        return I(int(l*S//1),int(-((-h*S)//1)))
    def __add__(x,y):
        if type(y)==int: return I(x.l+y*S,x.h+y*S)
        return I(x.l+y.l,x.h+y.h)
    __radd__=__add__
    def __neg__(x): return I(-x.h,-x.l)
    def __sub__(x,y): return x+(-y)
    def __rsub__(x,y): return y+(-x)
    def __mul__(x,y):
        if type(y)==int: return I(x.l*y,x.h*y) if y>=0 else I(x.h*y,x.l*y)
        p=x.l*y.l,x.l*y.h,x.h*y.l,x.h*y.h
        return I(min(p)//S,-(-max(p)//S))
    __rmul__=__mul__
    def __truediv__(x,y):
        if type(y)==int:
            assert y>0
            return I(x.l//y,-(-x.h//y))
        assert y.l>0
        return I(x.l*S//(y.l if x.l<0 else y.h),-((-x.h*S)//(y.h if x.h<0 else y.l)))
    def __repr__(x):
        return f'[{x.l/S:.6g},{x.h/S:.6g}]'

def endpoints(b,v,t):
    u0,u1=Q(v.l,S),Q(v.h,S)
    x,y=Q(b.l,S),Q(b.h,S)
    l,h=Q(t.l,S),Q(t.h,S)
    def k(x,v,t): return (x+v)/(2+t*v*(x-v))
    def p(x,v,t): return (x+v)*(2+t*v*(x-v))/(4*x)
    if u0>=0:
        return I.cover(k(x,u0,h),k(y,u1,l)),I.cover(p(y,u0,l),p(x,u1,h))
    assert u1<=0
    return I.cover(k(x,u0,l),k(y,u1,h)),I.cover(p(x,u0,h),p(y,u1,l))

class Jet:
    __slots__=('v','d')
    def __init__(self,v,d=None):
        self.v=v
        self.d=d if d is not None else I(0)
    @property
    def l(self): return self.v.l
    @property
    def h(self): return self.v.h
    def __add__(x,y):
        if type(y)==int: return Jet(x.v+y,x.d)
        return Jet(x.v+y.v,x.d+y.d)
    __radd__=__add__
    def __neg__(x): return Jet(-x.v,-x.d)
    def __sub__(x,y): return x+(-y)
    def __rsub__(x,y): return y+(-x)
    def __mul__(x,y):
        if type(y)==int: return Jet(x.v*y,x.d*y)
        return Jet(x.v*y.v,x.v*y.d+x.d*y.v)
    __rmul__=__mul__
    def __truediv__(x,y):
        if type(y)==int: return Jet(x.v/y,x.d/y)
        val=x.v/y.v
        return Jet(val,(x.d-val*y.d)/y.v)

def posterior(b,v,t):
    if type(t)==I: return endpoints(b,v,t)
    x,u,w=b.v,v.v,t.v
    k,p=endpoints(x,u,w)
    dk=((1-w*k*(x-2*u))*v.d-k*u*(x-u))/(2+w*u*(x-u))
    dp=((2+w*(x*x-3*u*u))*v.d+u*(x*x-u*u))/(4*x)
    return Jet(k,dk),Jet(p,dp)

def enclose(bs,t):
    constant=I if type(t)==I else lambda x: Jet(I(x))
    def node(i,j,v):
        # i voters have acted. j favored the side of the latest vote.
        if j==4: return v/2,constant(S//2),[constant(0)]*(7-i)
        b=bs[i]
        if not 0<=v.l<=v.h<b.l: raise ArithmeticError('copying not excluded')
        z=v/b
        if i==6: return (b+v*z)/4,z/2,[(1-z*z)/4]
        r,p=posterior(b,v,t)
        s,q=posterior(b,-v,t)
        F,f,a=node(i+1,j+1,r)
        G,g,d=node(i+1,i-j+1,s)
        Pv=(2+t*(b*b-3*v*v))/(4*b)
        Pb=-z*(2-t*(b*b+v*v))/(4*b)
        Dv=Pv*(F-G)+((1+z)*(1-t*r*(b-2*v))*f-(1-z)*(1-t*s*(b+2*v))*g)/4
        Db=Pb*(F-G)+(1-t*v*v)*(r*f+s*g)/(2*b)
        return p*F+q*G,Dv,[Db]+[p*x+q*y for x,y in zip(a,d)]
    f,df,g=node(1,1,bs[0]/2)
    return [df/2]+g

def margins(g):
    return [g[i].l-g[j].h for i,j in [(3,2),(2,1),(1,0),(1,4),(0,5),(4,5),(5,6)]]

def certify():
    if not __debug__: raise RuntimeError('enable assertions')
    close=I.cover(Q(249,250),Q(1))
    broad=I.cover(Q(99,100),Q(1))
    for h in range(256):
        t=I.cover(Q(h,256),Q(h+1,256))
        g=enclose([Jet(close)]*7,Jet(t,I(S)))
        diff=g[0]-g[4]
        assert min(margins(g))*1250>S,('narrow ranking',h)
        assert diff.d.l*250>S,('scale slope',h)
        if h<86: assert diff.h<0,('low scale',h)
        if h>=192: assert diff.l>0,('high scale',h)
        if h>=64:
            g=enclose([broad]*7,t)
            assert min(margins(g))*5000>S,('broad ranking',h)
            if h>=240: assert g[0].l>g[4].h,('high cluster',h)
    print('[PASS] n=7 position ranks and scale slope over 256 scale ranges, broader ranks over 192, all votes active')
if __name__=='__main__':
    try: certify()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)
