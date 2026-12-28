"""Standard-library exact proof of the moment bound. Run without -O."""
from itertools import product
from math import factorial, comb

class Poly(dict):
    @staticmethod
    def const(a):
        return a if isinstance(a,Poly) else Poly({(0,0,0):a})
    def add(self,k,v):
        if (v:=self.get(k,0)+v): self[k]=v
        elif k in self: del self[k]
    def __add__(self,o):
        q=Poly(self)
        for k,v in self.const(o).items(): q.add(k,v)
        return q
    __radd__=__add__
    def __mul__(self,o):
        q=Poly()
        for (i,j,k),v in self.items():
            for (a,b,c),u in self.const(o).items():
                q.add((i+a,j+b,k+c),v*u)
        return q
    __rmul__=__mul__
    def __sub__(self,o): return self+(-1)*o
    def __rsub__(self,o): return o+(-1)*self
    def __pow__(self,n):
        return self*self**(n-1) if n else self.const(1)
    def shift(self,pos,n):
        assert all(k[pos]>=n for k in self)
        return Poly({k[:pos]+(k[pos]-n,)+k[pos+1:]:v for k,v in self.items()})
    def even(self):
        assert all(i%2==j%2==0 for i,j,k in self)
        return Poly({(i//2,j//2,k):v for (i,j,k),v in self.items()})

x,z,t=(Poly({e:1}) for e in ((1,0,0),(0,1,0),(0,0,1)))

def moment(a,b):
    def branch(i):
        D=8+t*x*(2*i*a-x)
        Y=2*(2*a+i*x)
        N=b*b*D**4+(3-2*t*b*b)*Y**2*D**2-2*t*Y**4
        Q=(2*D**2-t*Y**2)**2-t**2*Y**2*b**2*D**2
        return (2*a+i*x)*D*N, Q
    n,r=branch(1)
    m,s=branch(-1)
    p=n*s+m*r
    return p.shift(1,1) if a==z else p, 32*r*s

def rational():
    n,r=moment(z,1)
    m,s=moment(1,z)
    h=(n*s-m*r).even()
    # The variable z now represents Z=z^2. Divide h by 1-Z.
    b=Poly()
    for (i,j,k),v in h.items():
        for u in range(j): b.add((i,u,k),-v)
    assert b*(1-z)==h
    return b,(r*s).even()

def bern(p,degrees):
    # Shared positive scale: prod(n_i!) times 4^n_2.
    for axis,n in enumerate(degrees):
        def factor(j,k):
            assert 0<=k<=n
            def coeff(r):
                return comb(j,r)*factorial(r)*factorial(n-r)
            if axis!=1: return coeff(k)
            return 4**(n-k)*sum(comb(k,r)*3**r*coeff(r) for r in range(k+1))
        L=[[factor(j,k) for k in range(n+1)] for j in range(n+1)]
        out=Poly()
        for key,v in p.items():
            for j in range(n+1):
                out.add(key[:axis]+(j,)+key[axis+1:],L[j][key[axis]]*v)
        p=out
    return p

def bound(X,Z,T):
    return 64-T*(16+16*Z+40*X)+T*T*(-1+22*Z+14*X+11*X*Z)

def prove():
    assert __debug__
    m,q=rational()
    u=1024*m-bound(x,z,t)*q
    for order,c,d in ((0,5,3),(1,2,1),(2,10,1)):
        degrees=17,7,18-order
        a=bern(u.shift(2,order),degrees)
        b=bern(q,degrees)
        N=0
        for k in product(*(range(n+1) for n in degrees)):
            assert b.get(k,0)>0 and 0<=d*a.get(k,0)<=c*b[k]
            N+=1
        print(f"[PASS] residual divided by t^{order} in [0,{c}/{d}] via {N} Bernstein coefficients")
if __name__=='__main__': prove()
