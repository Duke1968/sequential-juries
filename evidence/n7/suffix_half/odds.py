"""Exact polynomial sign tests for the two conditional path mass comparisons."""
import sympy as S
from math import comb
u,z,t,h=S.symbols('u z t h')
D=lambda u,z:2+t*u*(z-u)
P=lambda u,z:(z+u)*D(u,z)/(4*z)
K=lambda u,z:(z+u)/D(u,z)
def f(u,z):
    return P(u,z)*P(-K(u,z),1)
f0=P(-u,1)
def check():
    if not __debug__:raise ValueError('enable assertions')
    sizes=[]
    for j,expr in enumerate(((f(u,z)-f(-u,z))/u,S.diff(f(u,z)/f0,u))):
        num,den=S.fraction(S.cancel(expr))
        target=(4*z*D(u,z)**2*D(-u,z)**2 if j==0
                else 4*z*(1-u)**2*D(u,z)**3*D(-u,1)**2)
        assert S.expand(den-target)==0
        if j==0:poly=S.Poly(num.subs(z,u+(1-u)*h).subs(u,u/2),u,h,t)
        else:poly=S.Poly(num.subs(u,z*h),h,z,t)
        coeff=poly.as_dict()
        # Apply the substitution X = s/(1+s), clearing one denominator per axis.
        for i,d in enumerate(poly.degree_list()):
            new={}
            for inds,w in coeff.items():
                for k in range(inds[i],d+1):
                    key=inds[:i]+(k,)+inds[i+1:]
                    new[key]=new.get(key,0)+w*comb(d-inds[i],k-inds[i])
            coeff=new
        assert min(coeff.values())>=0
        sizes.append(poly.degree_list())
    assert sizes==[(10,6,5),(10,11,5)]
    print('[PASS] two probability comparisons with nonnegative coefficients',sizes)


if __name__=='__main__':
    check()
