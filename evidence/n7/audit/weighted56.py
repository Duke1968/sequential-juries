"""Reconstruct the weighted exchange tests using exact tensor interpolation."""
from fractions import Fraction as F
from math import factorial, prod, lcm
from sympy import symbols, Poly, cancel, diff, QQ

def require(x,why):
    if not x:raise ValueError(why)

x,r,t,y=symbols('x r t y')
def D(w,h): return 2+t*w*(h-w)
def B(w):return (1+x*x)*(2-t*w*w)+2*x*(1-t*w*w)-(1+x)*w*(2-t*(x+w*w))-2*w*w
def R(w): return (1-x)*(1-t*w*w)**2*B(w)/(16*x*D(w,x)*D(w,1))
def penalty(w,h,j):return (w+h)*(j*D(w,h)-h-w)**2/(16*j*h*D(w,h))
d0=(1-x)*(x-r*r)/(4*x)
clip=d0-penalty(r,x,1)
def case(kind,a,k):
    if kind=='monotone':
        test=cancel(-16*x*D(r,x)**2*diff(clip,r)/(1-r))
        j=y*(1-t*r)/2
    else:
        active=kind=='active'
        test=(k+a)*(R(r) if active else clip)+k*R(-r)-k*d0
        test*=16*x*D(-r,x)*D(-r,1)*D(r,x)
        if active:test*=D(r,1)
        test=cancel(test/(1-x if active else 1-r))
        j=y if active else y/2
    pol=cancel(test.subs(x,r+(1-r)*j))
    return Poly(pol,y,r,t,domain=QQ).clear_denoms(convert=True)[1]

def basis(n):
    # Newton interpolation basis falling factorials in monomial coordinates.
    B=[[0]*(n+1) for _ in range(n+1)]
    B[0][0]=1
    for j in range(1,n+1):
        for i in range(j+1):
            B[j][i]=(B[j-1][i-1] if i else 0)-(j-1)*B[j-1][i]
    return B

def reconstruct(vals,n):
    V=[0]*(n+1)
    for j,row in enumerate(basis(n)):
        require(vals[0]%factorial(j)==0,'integer divided difference')
        c=vals[0]//factorial(j)
        for i in range(j+1):V[i]+=row[i]*c
        vals=[v-u for u,v in zip(vals,vals[1:])]
    return V

def tensor(p,L,b):
    # Evaluate the multi-homogeneous lift on the Cartesian grid 0..degree.
    # t has degree nt+nr because numerator and denominator of r are affine in Z.
    nw,nr,nt=p.degree_list()
    dims=(nw,nr,nr+nt)
    terms=[(I,int(c)) for I,c in p.terms()]
    def scaled(num,den,d):return [num**j*den**(d-j) for j in range(d+1)]
    def eval_at(W,X,Z):
        s=lcm(L.denominator,b.denominator)
        A=int(L*s)*(1+Z)*169
        B=s*(1+Z)*169-int(b*s)*64*Z
        require(0<A<B,'lower endpoint')
        a=scaled(W,1+W,nw)
        z=scaled(64*Z,169*(1+Z),nt)
        v=scaled(A+B*X,B*(1+X),nr)
        return sum(c*a[i]*v[j]*z[k] for (i,j,k),c in terms)
    coeff={(i,j,k):eval_at(i,j,k) for i in range(nw+1) for j in range(nr+1) for k in range(nt+nr+1)}
    for n in dims:
        parts={}
        for (j,w,z),a in coeff.items():
            parts.setdefault((w,z),[0]*(n+1))[j]=a
        coeff={(w,z,j):c for (w,z),a in parts.items() for j,c in enumerate(reconstruct(a,n))}
    require(len(coeff)==prod(n+1 for n in dims) and min(coeff.values())>=0,'coefficient sign')
    require(sum(c*2**i*3**j*5**k for (i,j,k),c in coeff.items())==eval_at(2,3,5),'interpolation')
    return len(coeff),sum(x>0 for x in coeff.values())

def main():
    for w in [r,-r]:
        require(cancel(R(w)-d0-penalty(w,1,x)+penalty(w,x,1))==0,'active bias mass')
    require(cancel(clip.subs(x,r))==0,'copying endpoint')
    require(cancel((R(r)-clip).subs(x,(1+r)/D(r,1)))==0,'clipping join')
    limits=[(F(7,16),F(57,64),1,2),(F(9,16),F(17,32),1,10),(F(13,16),F(0),0,1)]
    counts=[tensor(case('monotone',0,1),F(3,8),F(0))]
    for L,b,a,k in limits:
        for tag in ('active','clip'):
            counts.append(tensor(case(tag,a,k),L,b))
    require([n for n,_ in counts]==[850,936,825,936,825,560,825],'test inventory')
    print('[PASS] four identities and seven independently interpolated arrays',counts)
    print('[PASS]',sum(c for m,c in counts),'positive and',sum(m-c for m,c in counts),'zero coefficients')

if __name__=='__main__':
    try:main()
    except (ValueError,ArithmeticError) as e:
        print('[FAIL]',str(e)[:140])
        raise SystemExit(1)
