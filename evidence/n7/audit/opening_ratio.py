"""Direct rational control nets for the two large-ratio exchange arguments.

Terms represent polynomials in x,y,d,t. Convert powers to Bernstein controls
on a box, retaining zero coefficients and endpoint indices on every axis.
"""
from fractions import Fraction as Q
from collections import defaultdict
from math import comb,prod
from sympy import QQ
from sympy.polys.rings import ring
from itertools import product
from functools import lru_cache

ring4,x,y,d,t=ring('x,y,d,t',QQ)
q=lambda s:Q(str(s))
def require(b,tag):
    if not b:
        raise ValueError(tag)

@lru_cache(maxsize=None)
def transform(n,j,a,b):
    # Expand (a+(b-a)u)^j, then u^r -> C(k,r)/C(n,r) in control k.
    return tuple(sum(a**(j-r)*(b-a)**r*comb(j,r)*Q(comb(k,r),comb(n,r))
                     for r in range(min(j,k)+1)) for k in range(n+1))

def convert(poly,domain,deg):
    out={idx:Q(int(z.numerator),int(z.denominator)) for idx,z in poly.items()}
    for axis,(n,(lo,hi)) in enumerate(zip(deg,domain)):
        if not n:continue
        new=defaultdict(Q)
        for idx,m in out.items():
            if not m:continue
            for k,factor in enumerate(transform(n,idx[axis],lo,hi)):
                if factor:
                    new[idx[:axis]+(k,)+idx[axis+1:]]+=m*factor
        out=new
    return out

def net(num,den,domain,tag):
    # A strictly positive control denominator gives a convex combination
    # of the control ratios, with no assumptions about interior extrema.
    deg=tuple(max(idx[j] for idx in (*num,*den)) for j in range(4))
    A=convert(num,domain,deg)
    B=convert(den,domain,deg)
    require(len(B)==prod(n+1 for n in deg) and min(B.values())>0,tag+' denominator')
    low=min(A.get(idx,0)/b for idx,b in B.items())
    require(low>0,tag+' insufficient controls, test refinement')
    return len(B),low

def marginals(upper):
    m,T,c0,k0,h0,mu,beta,alpha,mx=map(q,
        ('.77','.127','2.5','.8125','.923','.97','.39','.44','.253') if upper else
        ('.75','.143','2.46','.7925','.90','.92','.385','.40','.255'))
    box=((m,Q(1)),)*3+((Q(0),T),)
    u=2-Q(3,4)*t
    R=1+t/8
    denom=32*y*d*u
    S=(2*d*u+2*y-x)*R
    A=(2*y+x)*(4*d+2*y+x)*R**2*u
    B=2*(2*y-x)*S
    D=(2+t)*S+2*mx*(2*y-x)*(2+d*t)*u
    target=x*(3-t)**2/32+alpha*(1-x)
    k=k0+(1-d)/4+(1-y)/8+(1-x)/16+mu*t
    cost1=k*(1-k)*(q('1.875')+q('.66')*t-(1+beta-q('.65')*t)*(1-k))
    cost2=k*(1-(q('.58')*k+q('.42')*h0)**2)
    opts=[(cost1,q('.088')+Q(9,32)*(1+k)),(cost2,q('.668'))]
    n=0
    for j,(f,g) in enumerate(opts,1):
        val=target*denom-A*f
        if upper:
            cases=[val-q('.675')*B-q('.055')*(2-x)*D]
        else:
            # Both linear pieces of (L-.63t)_+. Neither is dropped.
            cases=[val-B*g-Q(7,8)*h*D for h in (0,q('.145')-x/16-q('.63')*t)]
        lows=[]
        for polynomial in cases:
            size,lo=net(polynomial,denom,box,f'case {c0} / {j}')
            lows.append(lo)
            n+=size
        print('[PASS] C >=',c0,'slot',j,'gap at least',min(lows)*10**9//1,'/ 10^9',flush=True)
    bound=(q('.675') if upper else q('.668'))*B
    if upper:bound+=q('.055')*(2-x)*D
    else:bound+=Q(7,8)*(q('.145')-x/16)*D
    size,lo=net((target-alpha*(1-m))*denom-bound,denom,box,'inactive')
    print('[PASS] C >=',c0,'inactive gap at least',lo*10**9//1,'/ 10^9,',n+size,'total controls',flush=True)
    return n+size

if __name__=='__main__':
    try:
        for high in (False,True):
            marginals(high)
    except ValueError as exc:
        print('[FAIL]',exc)
        raise SystemExit(1)
