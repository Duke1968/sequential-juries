"""Independent identities, coefficient tests and panel indices for v3front / v3late."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb
from sympy import symbols, diff, cancel, Poly

if not __debug__:
    raise RuntimeError("Run without -O")

u,v,w,t,z,b,j,r,y,U,V,X,Y = symbols("u v w t z b j r y U V X Y")
D = lambda v,b: 2+t*v*(b-v)
K = lambda v,b: (b+v)/D(v,b)
P = lambda v,b: (b+v)*D(v,b)/(4*b)
n=0
def eq(a,b):
    global n
    assert cancel(a-b)==0,n
    n+=1

# Active turnover. Work in y units until multiplying the third magnitude by y.
eq((P(j,r)-P(j,1))/(1-r),j*(2-t*(r+j*j))/(4*r))
du=(U-V)/(1-r)
dp=(du*(2+t*(1-V*V-V*U-U*U))-V/r*(2-t*(r+V*V)))/4
eq((P(U,1)-P(V,r))/(1-r),dp)
for i in (-1,1):
    eq((K(i*j,r)-K(i*j,1))/(1-r),-2*(1-t*j*j)/(D(i*j,r)*D(i*j,1)))
    a,b1=D(i*V,r),D(i*U,1)
    dD=t*(i*((V+U)/2+(r+1)*du/2)-(V+U)*du)
    eq((b1-a)/(1-r),dD)
    eq((K(i*U,1)-K(i*V,r))/(1-r),
       (1+i*du-(K(i*U,1)+K(i*V,r))*dD/2)/((a+b1)/2))
    eq(P(i*V,r),K(i*V,r)*D(i*V,r)**2/(4*r))
eq(4-u*(2+u-u*u)**2,(1-u)**2*(4+4*u-u**3))
eq(1-t*(2-t+(10-4*t)*j*j)/4,
   F(3,8)+(1-t)**2*F(1,2)+(1-t)*F(1,8)+t*(10-4*t)*(F(1,4)-j*j)/4)
eq((1-P(u,b))/(b-u),D(-u,b)/(4*b))

# Re-derive the two mass comparisons with cleared denominators.
# A(u) / (16 z D(u,z)^2) is the event: agreement at z, dissent at 1.
def A(u):
    d=D(u,z)
    return (z+u)*(d-z-u)*(2*d**2-t*(z+u)*(d+z+u))
f=P(u,z)*P(-K(u,z),1)
eq(A(u),16*z*D(u,z)**2*f)
d=D(u,z)
L=(1-u)*D(-u,1)
odd=cancel((A(u)*D(-u,z)**2-A(-u)*d**2)/u)
rat=diff(A(u),u)*d*L-A(u)*(2*diff(d,u)*L+d*diff(L,u))
# All operations below are integer after clearing cube denominators.
def positive(poly):
    terms=poly.as_dict()
    for i,degree in enumerate(poly.degree_list()):
        out=defaultdict(int)
        assert all(c.is_Integer if hasattr(c,'is_Integer') else isinstance(c,int) for c in terms.values())
        for key,c in terms.items():
            for k in range(degree-key[i]+1):
                shifted=key[:i]+(key[i]+k,)+key[i+1:]
                out[shifted]+=int(c)*comb(degree-key[i],k)
        terms=out
    assert min(terms.values())>=0 and max(terms.values())>0
    return sum(val>0 for val in terms.values())

# Clear the original denominators: f(u)-f(-u) has factor u, ratio derivative
# has denominator 4 z D(u,z)^3 L^2. Reflect corners by continuity.
p1=Poly(odd.subs(z,u+(1-u)*Y).subs(u,X/2),X,Y,t).clear_denoms(convert=True)[1]
p2=Poly(rat.subs(u,z*X),X,z,t)
counts=(positive(p1),positive(p2))

# Conditional secants in H units; u is signed with respect to the vote.
inv=lambda w: 2*(1-t*w*w)/(D(w,b)*D(w,1))
sec=lambda v,w: (2-t*(b*b-b*(v+w)-v*w))/(D(v,b)*D(w,b))
eq((K(v,b)-K(w,b))/(v-w),sec(v,w))
eq((K(u,1)-K(u,b))/(1-b),inv(u))
eq((K(u,1)-u)/(1-u),(1-t*u*u)/D(u,1))
k,a=K(u,1),K(u,b)
p,q=P(u,1),P(u,b)
Z=t*u*u
N=(1+b*b)*(2-Z)+2*b*(1-Z)-(1+b)*u*(2-Z-t*b)-2*u*u
eq((p*(b+k)**2/b-q*(1+a)**2)/(1-b),(1-Z)**2*N/(4*b*D(u,1)*D(u,b)))
eq((q-p)/(1-b),u*(2-t*(b+u*u))/(4*b))
eq((P(-v,1)-P(-v,b))/(1-b),v*(2-t*(b+v*v))/(4*b))
eq((P(-v,b)-P(-w,b))/(w-v),(2+t*(b*b-v*v-v*w-w*w))/(4*b))
V0=lambda h: 4*(1-t*X)-t*t*X*(h*h-X)
mom=lambda h: X+(h*h-X)*(1-t*X)**2/V0(h)
eq((b+mom(1)/b-1-mom(b))/(1-b),
   -1+mom(1)/b+4*(1+b)*(1-t*X)**3/(V0(1)*V0(b)))
g=lambda y,v:(y-v)**2/y
eq(g(b,v)+diff(g(b,v),b)*(y-b),(1-v*v/(b*b))*(y-2*b*v/(b+v)))
eq(g(y,w)-g(y,v),2*(v-w)*(1-(v+w)/(2*y)))
eq(g(y,v)-g(y,w)-diff(g(y,w),w)*(v-w),(v-w)**2/y)

# Four increasing-front exclusions, nine weak-sixth reversals.
front=set()
late=set()
for x,y,z in permutations("345"):
    if max(x,z)<y:
        for suffix in ("210","120"):
            front.add(x+y+z+"6"+suffix)
for x in "012":
    e,W=sorted(set("012")-{x})
    for y,z in combinations("345",2):
        H,=set("345")-{y,z}
        late.add(x+y+z+"6"+W+H+e)
assert len(front)==4 and len(late)==9
hist={}
for i,j,l in product((1,-1),repeat=3):
    v=(1,i,i*j,i*j*l)
    hist["".join("+" if n==1 else "-" for n in v)]=sum(v)*v[-1]
assert [h for h in hist if hist[h]<0]==["+++-"]
assert {h for h in hist if not hist[h]}=={"++--","+--+","+-+-"}
assert hist["++-+"]==2
# Lower edge of the shared cells. Near reversal extends to x=y, y=z+1/8.
assert F(3,4)*(F(1,2)+F(1,8))<F(1,2)
assert (1-F(7,8))/2==F(1,16)
assert (1-F(3,4))/2==F(1,8)

# Exact coverage of the five dyadic table pitches and the inclusive RMQ.
S=1<<26
for h in range(7,12):
    step=S>>h
    N=1+S//step
    start=N//16
    assert start*step==S//16 and (N-1)*step==S
    # At every lower endpoint check singleton, half-span and full-span queries.
    # Verify that the selected nodes form the exact ordered interval union.
    for l in range(start,N):
        for r in {l,N-1,l+(N-l-1)//2}:
            L,H=N+l,N+r
            left,right=[],[]
            while L<=H:
                if L%2: left.append(L); L+=1
                if H%2==0: right.append(H); H-=1
                L//=2; H//=2
            i=l
            for node in left+right[::-1]:
                width=1
                while node<N:
                    node*=2; width*=2
                assert node==N+i and node+width<=2*N
                i+=width
            assert i==r+1
    # Panel side 2^(-4-depth), containing eight b steps and four t steps.
    assert S>>(4+h-7)==8*step
print(f"[PASS] v3front/v3late, {n} identities, mass coefficients {counts}, 13 rank words, five table pitches")
