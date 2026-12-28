"""Rational Taylor bounds for the sharp ADO comparison, no subdivision."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sharp'))
from verify import D,K,opening,sq,center
from itertools import combinations_with_replacement
from fractions import Fraction as Q
zero=Q(0)
def up(r):
    """Round a nonnegative absolute error up to a multiple of 10^-14."""
    assert isinstance(r,(Q,int)) and r>=0
    return Q(-(-r*10**14//1),10**14)

basis=[x for n in range(3) for x in combinations_with_replacement(range(4),n)]
class A:
    """Quadratic Taylor polynomial and uniform bound on the error."""
    def __init__(self,v,r=0):
        assert all(isinstance(x,Q) for x in v.values())
        self.v=v
        self.r=r
        self.norm=[sum(abs(x) for m,x in v.items() if len(m)==i) for i in range(3)]
    @property
    def l(self):return self.v[()]-self.norm[1]-self.norm[2]-self.r
    def __add__(a,b):
        if type(b)==int:return A({**a.v,():a.v[()]+b},a.r)
        return A({k:v+b.v[k] for k,v in a.v.items()},a.r+b.r)
    __radd__=__add__
    def __neg__(a):return A({k:-x for k,x in a.v.items()},a.r)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return b+(-a)
    def __mul__(a,b):
        if type(b)==int:return A({k:v*b for k,v in a.v.items()},a.r*abs(b))
        p={k:zero for k in basis}
        for i,x in a.v.items():
            for j,y in b.v.items():
                if len(i)+len(j)<=2:
                    p[tuple(sorted(i+j))]+=x*y
        r=sum(x*y for i,x in enumerate(a.norm+[a.r]) for j,y in enumerate(b.norm+[b.r]) if i+j>2)
        return A(p,up(r))
    __rmul__=__mul__
    def __truediv__(a,b):
        if type(b)==int:
            assert b>0
            return A({k:v/b for k,v in a.v.items()},up(Q(a.r,b)))
        assert b.l>0
        # Formal power-series division. Higher terms bound the residual.
        v=a.v.copy()
        for m in basis:
            v[m]=v[m]/b.v[()]
            for j,y in b.v.items():
                if 0<len(j)<=2-len(m):
                    v[tuple(sorted(m+j))]-=v[m]*y
        c=A(v)
        r=a.r+sum(x*y for i,x in enumerate(c.norm) for j,y in enumerate(b.norm+[b.r]) if i+j>2)
        c.r=up(r/b.l)
        return c

def source(m,r,i):
    return A({k:Q(m) if k==() else Q(r) if k==(i,) else zero for k in basis})

unit=source(1,0,0)
null=source(0,0,0)


def calc(C,y,x,t):
    _,l,A,B,_,_,u,s=opening(t,x,y,x*0+1,C)
    h=1-(u-s)*(2-t*(C*C+C*(u+s)-u*s))/((2-t*u*(C+u))*(C-s))
    T=t*l*l
    z=K(T,K(T,h,1),1)
    f=(1-T)/2
    e=f*((1+f)*z/4-(x*0+1)/4-sq(z-(x*0+1)/2)/(8*z))
    d=(1-h)*(3+h+T*h*(1-h))*sq(1-T*h*h)/(8*sq(2+T*h*(1-h)))
    return d-(B/A)*e,l
def signs(box):
    def grad(dir):
        a,b=calc(*(D(v,unit if c else null) for v,c in zip(box,dir)))
        return a.d,b.d
    gt,lt=grad([0,0,0,1])
    gx,lx=grad([0,0,1,0])
    gy,ly=grad([0,1,1,0])
    gc,lc=grad([1,0,0,0])
    return lt,-gt,-gx*lt-gt*(1-lx),-gy*lt-gt*(1-ly),gc*lt-gt*lc


def check():
    if not __debug__: raise RuntimeError('enable assertions')
    inputs=[('2.4795','.0205'),('.955','.045'),('.955','.045'),('.045','.045')]
    box=[source(c,r,i) for i,(c,r) in enumerate(inputs)]
    bounds=('.83','.04','.007','.027','.014')
    for value,bound in zip(signs(box),bounds):
        assert value.l>Q(bound)
    C,k,j,R,d,e,psi=center(Q('.0855'))
    assert Q('2.459')<C<Q('2.46') and psi>Q('-.00013')
    assert calc(C,Q(1),Q(1),Q('.0855'))==(psi,1)
    print('[PASS] sharp suffix envelope, five derivative signs and lower endpoint')

if __name__=='__main__':
    try: check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
