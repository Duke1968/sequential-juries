"""Exact identities and domain checks for the q=3 strongest-fourth finish."""
from fractions import Fraction as F
from itertools import permutations, product
from sympy import symbols, cancel, diff, Rational

if not __debug__:
    raise RuntimeError("Run without -O")

def eq(a,b):
    assert cancel(a-b) == 0

t,h,v,w,X,z,c,x,d,L,r,u,a,B = symbols('t h v w X z c x d L r u a B')
def D(v,h,t=t): return 2+t*v*(h-v)
def P(v,h,t=t): return (h+v)*D(v,h,t)/(4*h)
def K(v,h,t=t): return (h+v)/D(v,h,t)
def M(X,h):
    U=1-t*X
    return X+(h*h-X)*U**2/(4*U-t*t*X*(h*h-X))

# The observation moment and its derivatives from the two branches.
eq(P(v,h)+P(-v,h),1)
for power,target in ((1,(h*h+v*v)/(2*h)),(2,M(v*v,h))):
    eq(sum(P(i*v,h)*K(i*v,h)**power for i in (1,-1)),target)
T=t*X
R=t*(h*h-X)/(1-T)
b=4-T*R
eq(diff(M(X,h),X),1+(1-T)*(R*(R-T)/b**2-(1+R)/b))
eq(diff(M(X,h),X).subs(X,0),(12-t*h*h*(4-t*h*h))/16)
eq(diff(M(X,h),X,2),2*t*(R**3+16-8*R+4*T*(1-R))/b**3)
eq(r**3+16-8*r-9,(1-r)*(7-r-r*r))
U=1-t*X
def den(h): return 4*U-t*t*X*(h*h-X)
eq((M(X,c)-M(X,z))/(c-z),4*(c+z)*U**3/(den(c)*den(z)))
eq((P(v,c)-P(v,z))/(c-z),-v*(2-t*(v*v+c*z))/(4*z*c))
eq((K(v,c)-K(v,z))/(c-z),2*(1-t*v*v)/(D(v,z)*D(v,c)))
eq((K(w,h)-K(v,h))/(w-v),(2-t*(h*h-h*(v+w)-v*w))/(D(v,h)*D(w,h)))
eq((K(w,h)-K(v,h))/(w-v),(1-t*K(v,h)*(h-v-w))/D(w,h))
eq((P(w,h)-P(v,h))/(w-v),(2+t*(h*h-v*v-v*w-w*w))/(4*h))

# Differentiated tree for the stopped score, equations before clipping.
for sym,pk,kk in (
    (v,(2+t*(h*h-3*v*v))/(4*h),(1-K(v,h)*t*(h-2*v))/D(v,h)),
    (h,v*(t*(h*h+v*v)-2)/(4*h*h),(1-K(v,h)*t*v)/D(v,h)),
    (t,v*(h*h-v*v)/(4*h),-K(v,h)*v*(h-v)/D(v,h))):
    eq(diff(P(v,h),sym),pk)
    eq(diff(K(v,h),sym),kk)
delta=d-x
omega=(w-v)/delta
A0,A1=1-v/d,1-w/x
eq((x*A1**2-d*A0**2)/delta,A0*A1-(1+omega)*(A0+A1))
s0,s1=symbols('s0 s1')
eq(x*s1**2-d*s0**2,(s0+s1)*(x*s1-d*s0)+delta*s0*s1)
for i in (-1,1):
    p,q=P(i*v,d),P(i*w,x)
    k,j=K(i*v,d),K(i*w,x)
    avg=(k+j)/2
    eq((q-p)/delta,i*(v*(2-t*(v*v+x*d))/(x*d)+omega*(2+t*(x*x-v*v-v*w-w*w))/x)/4)
    eq((j-k)/delta,(-1+i*t*avg*(v+w)/2+i*omega*(1-t*avg*((d+x)/2-i*(v+w))))*2/(D(i*v,d)+D(i*w,x)))
    p,k=P(i*u,1,L),K(i*u,1,L)
    A=(2+L*(1-3*u*u))/4
    H=(1+i*u)*(1-k*L*(1-2*i*u))/2
    G=p*(r-k)**2/r
    eq(diff(G,u),i*(1-k/r)*((r-k)*A-H))
    eq(diff(G,L).subs(r,1),(1-k)*((1-k)*i*u*(1-u*u)/4+(1+i*u)*k*i*u*(1-i*u)/2))
    eq(1-k,(1-i*u)*(1+i*L*u)/D(i*u,1,L))

# Terminal derivative envelope when the full last ratio range is used.
eq(a*(a+B)-(a+B/3)**2,B*(3*a-B)/9)
eq(a*(a+B)-4*a*a,a*(B-3*a))
eq((2*a+B)**2-4*a*(a+B),B**2)
eq((1-v/d)*(d-v)-(1-v/(r*d))*(r*d-v),(1-r)*(d-v*v/(r*d)))
print("[PASS] observation moments, gradients, two swaps, terminal bounds")

# Independent chronology partition. The input to this block has one weak
# opener, two increasing high voters, high fifth and sorted weak last pair.
cases={(i,j):set() for i,j in product((False,True),repeat=2)}
for word in permutations("0123456"):
    X,Y,Z,M,C,D,E=map(int,word)
    if M==6 and X<=2 and 3<=Y<Z and C>=3 and E<D<=2:
        cases[X<D,Z<C].add("".join(word))
assert cases=={(True,False):{"0356421","0456321","1356420","1456320"},
               (True,True):{"0346521","1346520"},(False,True):{"2346510"},
               (False,False):{"2356410","2456310"}}
def orders(mode):
    return [(1,2,4,3,5,0) if mode else (1,2,4,3,0,5),(0,2,4,3,1,5)]+(
        [(5,2,4,3,1,0),(5,1,4,3,2,0),(5,1,2,3,4,0)] if mode else [])
for mode in (False,True):
    for word in cases[mode,True]:
        for roles in orders(mode):
            Y,Z,C,M,Fifth,Sixth=[word[k] for k in roles]
            assert sorted(roles)==list(range(6))
            assert Y<Z<C<M and Fifth>Sixth and Sixth<=word[5]
# Enumerate the signs before each possible stopping depth.
for signs in product((-1,1),repeat=5):
    side=m=1
    history=[side]
    for length,i in enumerate(signs,2):
        m=1+i*m
        side*=i
        history.append(side)
        assert side*m==sum(history)
        stop=max(history.count(1),history.count(-1))==4
        assert stop==(length+abs(m)>=8)
        if length==4: assert stop==(m==4) and (not stop or i==1)
        if length==5: assert stop==(abs(m)==3)
        if length==6: assert (not stop)==(m==0)
        if stop: break

# Every open elementary cell of x,d,z and its faces lie in these closed
# panels. For x=d or z=c the corresponding swapped strict rank is excluded.
def panels(i,j,k):
    if i>=k: yield ("promote",i,j)
    if i<=k:
        if k<2: yield ("quarter",i,j)
        else: yield ("bands" if i<2 else "upper",i,j,k)
boxes={p for i,j,k in product(range(4),range(4,8),range(4)) for p in panels(i,j,k)}
assert [sum(p[0]==driver for p in boxes) for driver in ("promote","quarter","bands","upper")]==[16,8,16,12]
print("[PASS] 9 rank cases, rival hypotheses, sign masks, 52 panels")

# Independently integrate the two state densities through quota.
def posterior_inc(state,h):
    a,b=state
    cut=min(F(1),max(F(-1),(b-a)/((a+b)*h)))
    p=(1-cut)/2
    q=h*(1-cut*cut)/4
    return a*(p+q),b*(p-q)

def score(seq,state=(F(1,2),F(1,2)),yes=0):
    a,b=state
    if yes==4 or not a+b:
        return a
    if 7-len(seq)-yes==4:
        return b
    u,v=posterior_inc(state,seq[0])
    return score(seq[1:],(u,v),yes+1)+score(seq[1:],(a-u,b-v),yes)


profile=tuple(F(n,10000) for n in (400,501,502,1000,999,401,285))
def gain(roles):
    rival=tuple(profile[i] for i in roles)+(profile[-1],)
    return score(rival)-score(profile)
assert gain(orders(True)[-1]) < -F(1,5_000_000)
assert max(gain(k) for k in orders(True)+[(0,1,4,3,2,5)]) > F(9,10_000)
print("[PASS] exact first-sixth obstruction and alternate rival")
