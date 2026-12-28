from math import comb
from sympy.polys import ring,ZZ
R,j,r,t=ring('j,r,t',ZZ)
def J(a,b):
    def ND(v):
        W=(a+v)**2
        u=2+t*v*(a-v)
        A=b*b*u**4+(3-2*t*b*b)*W*u*u-2*t*W*W
        B=4*u**4-(4*t+t*t*b*b)*W*u*u+t*t*W*W
        return (a+v)*u*A,B
    p,q=ND(j)
    m,n=ND(-j)
    return p*n+q*m,4*a*q*n
def lift(d,axis,width):
    deg=max(idx[axis] for idx in d)
    ans={}
    for idx,c in d.items():
        k=idx[axis]
        key=list(idx)
        for h in range(deg-k+1):
            key[axis]=k+h
            u=tuple(key)
            ans[u]=ans.get(u,0)+c*comb(deg-k,h)*(width**(deg-k))
    return {idx:z for idx,z in ans.items() if z}
p,q=J(r,1)
m,n=J(1,r)
d=(p*n-q*m).exquo(1-r*r)
test=64*d-q*n*(4-t*(2-t+(10-4*t)*j*j))
terms={i:int(v) for i,v in test.items()}

if not all(i%2==0 and k%2==1 for i,k,s in terms):
    raise SystemExit('[FAIL] parity')
# Substitute j^2=u/(4+4u), r^2=(1+4v)/(4+4v), t=w/(1+w)
terms={(i//2,(k-1)//2,s):v for (i,k,s),v in terms.items()}
terms=lift(terms,0,4)
terms=lift(terms,2,1)
e=max(i[1] for i in terms)
def shift(terms):
    out={}
    for (i,k,s),z in terms.items():
        for j0 in range(k+1):
            idx=(i,j0,s)
            out[idx]=out.get(idx,0)+z*comb(k,j0)*3**j0*4**(e-k)
    return out
terms=lift(shift(terms),1,1)
neg=[(v,i) for i,v in terms.items() if v<0]
if neg or not terms:
    raise SystemExit('[FAIL] sign test')
print(f'[PASS] ordered pair from a biased prior, {len(terms)} positive coefficients')

