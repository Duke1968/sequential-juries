"""Slow third voter followed by a stronger fourth voter. Four coefficient signs."""
from functools import lru_cache
from math import comb
import sys
import numpy as np
from sympy.polys.rings import ring
from sympy.polys.domains import ZZ

R,x,z,b,t = ring("x,z,b,t",ZZ)
one=R.one

def target(big,top):
    # z is fourth, b=max(h,w), H=min(b,1/2) and g=2H.
    a,y=(z,x) if top else (x,z)
    g=one if big else 2*b
    D=2*(8-t*x*(2+x))
    N=4*(2-x)
    r=g*(D//2)  # H D
    T=128*z*b*D**2*(r-N)**2
    for sign in (-1,1):
        v=r+sign*N
        d=2*D*z-v
        T+=v*d*(16*b*D*d+(4*b*D-d)**2)
    L=8+t*a*(2*y-a)
    M=8-t*a*(2*y+a)
    F=2*(2*y+a)
    J=2*L**2-t*F*(L+F)
    base=(a*a-x*x)*L*M+(4*y*y-a*a)*(4-t*a*a)**2
    # Vnew - Vold >= base/(16 LM) + tangent/(2048 y L^2)
    #                        - (2-x)T/(16384 g z b D^3)
    tangent=(2*y+a)*(L-F)*(3*b*J-4*L*(L-F))
    return 8*g*z*b*D**3*(128*y*L*base+M*tangent)-(2-x)*T*y*L**2*M

def insert(p,i,u,d=one):
    """Return d^n p(...,u/d,...) by exact homogeneous substitution."""
    degree=p.degree(i)
    c=[R.zero]*(degree+1)
    for powers,k in p.items():
        c[powers[i]]+=R.from_dict({powers[:i]+(0,)+powers[i+1:]:k})
    result=c[degree]
    for j in range(degree-1,-1,-1):
        result=result*u+c[j]*d**(degree-j)
    return result

@lru_cache(None)
def matrix(n,a,b,c):
    """Column i expands (a+bv)^i c^(n-i) (1+v)^(n-i)."""
    return np.array([[c**(n-i)*sum(comb(i,j)*a**(i-j)*b**j*comb(n-i,d-j)
                for j in range(max(0,d+i-n),min(i,d)+1)) for i in range(n+1)]
                for d in range(n+1)],dtype=object)

def certify(big,top):
    p=target(big,top)
    unit=(0,1,1)
    half=(1,2,2)
    domain=[half if top else unit,unit if top else half,unit,unit]
    if big:
        p=insert(p,2,1+b*(2*z-1),2*one)
        if top:p=insert(p,1,1+z*(2*x-1),2*one)
    else:
        if top:p=insert(p,1,b+(x-b)*z)
        D=8-t*x*(2+x)
        p=insert(p,2,4*(2-x)+b*(D-4*(2-x)),2*D)
    if not top:p=insert(p,0,z*x)
    data=np.zeros(tuple(d+1 for d in p.degrees()),dtype=object)
    for k,c in p.items():data[k]=int(c)
    for j,params in enumerate(domain):
        a=np.moveaxis(data,j,0)
        out=matrix(len(a)-1,*params)@a.reshape(len(a),-1)
        data=np.moveaxis(out.reshape(a.shape),0,j)
    if np.any(data<=0):
        raise ValueError(f'nonpositive coefficient big={big} top={top}, index={np.argwhere(data<=0)[0].tolist()}')
    return int(np.count_nonzero(data)),data.size

if __name__=='__main__':
    try:
        counts=[certify(b,t) for b in (False,True) for t in (False,True)]
        print(f'[PASS] Low third and larger fourth, four symbolic signs, {sum(m for m,n in counts):,} positive coefficients of {sum(n for m,n in counts):,}, remainder zero')
    except Exception as exc:sys.exit(f'[FAIL] {exc}')
