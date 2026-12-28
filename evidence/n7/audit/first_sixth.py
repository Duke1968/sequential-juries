"""Independent algebra and rank coverage of first_d, first_b, low_b and three."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd
from sympy import symbols, cancel, diff

if not __debug__:
    raise RuntimeError("Run without -O")

u,v,w,x,y,z,d,t,b,c,C,X,m,f,Q,L,R,H = symbols("u v w x y z d t b c C X m f Q L R H")
D = lambda u,b: 2+t*u*(b-u)
P = lambda u,b: (b+u)*D(u,b)/(4*b)
K = lambda u,b: (b+u)/D(u,b)
W = lambda u: (C-u)*D(-u,C)
n=0

def eq(lhs,rhs):
    global n
    assert cancel(lhs-rhs)==0,n
    n+=1

# Initial transitions, clipping and fifth gain.
eq((K(u,b)-K(v,b))/(u-v),(2-t*(b*b-b*(u+v)-u*v))/(D(u,b)*D(v,b)))
eq((P(u,b)-P(v,b))/(u-v),(2+t*(b*b-u*u-u*v-v*v))/(4*b))
eq((W(u)-W(v))/(v-u),2+t*(C*C-u*u-u*v-v*v))
eq(diff(K(v,b),v),F(1,2)+(t*(3*v*v-b*b)-t*t*v*v*(b-v)**2/2)/D(v,b)**2)
eq(diff(K(v,b),b),2*(1-t*v*v)/D(v,b)**2)
eq(diff(P(v,1),v,2),-3*t*v/2)
eq(diff(P(v,1)*K(v,1),v,2),F(1,2))
k=K(-u,C)
E=c*D(-u,C)-C+u
J=k*E**2/(4*c)
kp=diff(k,u)
eq(J,W(u)*(c-k)**2/(4*c))
eq(diff(J,u,2),k*(diff(E,u)+E*kp/k)**2/(2*c)
   +(kp+t*k*k)*E*E/(2*c*k*D(-u,C))-t*k*E)
eq(P(-u,c),K(-u,c)/c*(D(-u,c)/2)**2)
assert F(7,8)**2/(4*(2-F(7,8))) < F(171,1000)
assert 1-2*F(1,4)*(1+F(7,8))>0
assert 2*(1-F(1,4))/(2+F(1,16))**2 > F(3,4)**3/4

# Sixth and seventh losses in units of the old sixth ability times its decrease.
eta=(X*w-z)/(1-X)
new=m-(1-X)*f
eq((m*(1-z)**2-new*X*(1-w)**2)/(1-X),
   m*(1-z*w+eta*(2-z-w))+f*X*(1-w)**2)
for i in (-1,1):
    eq((P(i*z,1)-P(i*X*w,X))/(1-X),
       i*(t*w*(1+X+eta*(z+X*w))-(w+eta)*(2+t*(1-z*z)))/4)
    eq((K(i*z,1)-K(i*X*w,X))/(1-X),
       (2*(1-i*eta)+t*(i*eta*(X-z*X*w)-(z+eta)*(z+X*w)))/
       (D(i*z,1)*D(i*X*w,X)))
eq((m*(Q+(1-X)*L)*H*H-new*Q*(H+(1-X)*R)**2)/(1-X),
   (m*L+f*Q)*H*H-new*Q*R*(2*H+(1-X)*R))
eq(diff((x-u)/(x-v),x),(u-v)/(x-v)**2)
eq((m+(1-X)*f)*H**2-m*(H-(1-X)*v)**2,
   (1-X)*(f*H**2+m*v*(2*H-(1-X)*v)))

# low_b. The cubic lower bound and the probability correction.
h=b-d
ell=(1+t*b*b)/2
j=1-b
A=(1-t*b*b)/(2*b)
eq((1-h)**2-d*d/b-(1-A*d)*(j+ell*d)**2,
   d*(2*j*(1-ell)-d*(j/b+ell*ell)+A*(j+ell*d)**2))
eq(1-A*d-P(h,b),t*d*d*(2*b+h)/(4*b))
eq(1-K(h,b),j+d*(1+t*h*b)/D(h,b))

# Look at all signs relative to the most recent ballot. Fourth vote dissents.
allowed=0
for i,j,l in product((-1,1),repeat=3):
    margin=1+l*(1-(1+j*(1+i)))
    assert (5+abs(margin)<8)==(i==-1 or l==j)
    if abs(margin)==1:
        allowed+=1
        assert [s for s in (-1,1) if 1+s*margin==0]==[i]
assert allowed==6

# Impose the ordered prefix and compare both sorted-last-pair representatives.
keep=set()
for x,y in combinations(range(5),2):
    a,b,c=sorted(set(range(5))-{x,y})
    if y<c:  # second_d on bca, first_d or second_c on cba
        assert x<b or b<x
        continue
    if x<b:  # first_d on cba, first_b on bca
        assert x<b<c<y
        continue
    prefix=f"{x}{y}56"
    keep.add(prefix+f"{c}{b}{a}")
    if x>c:
        keep.add(prefix+f"{b}{c}{a}")
    else:  # 2456130 eliminated by low_b or first_b/high, or ties cba
        assert a<b<x<c<y and prefix=="2456"
assert keep=={"3456210","3456120","2456310"}

# Integer posterior weights U,V. Integrate the signal density directly at cut A/B.
# Child probabilities have denominator 4NB²(U+V), but common factors cancel
# in conditional state weights. An exact grid encloses all sums to quota.
grid=1<<128
def branches(U,V,m,N):
    A=N*(V-U)
    B=m*(U+V)
    if abs(A)>=B:
        yield (A<0,U,V,1,1)
        return
    den=4*N*B*B*(U+V)
    for sign in (1,-1):
        # P(signal vote +/- | true +) for this branch is
        # (B-sign*A)*(2NB+m*(A+sign*B))/(4NB²).
        a=U*(2*N*B+m*(A+sign*B))
        b=V*(2*N*B-m*(A+sign*B))
        div=gcd(a,b)
        yield sign==1,a//div,b//div,(B-sign*A)*(a+b),den

def bound(seq,N,U=1,V=1,yes=0):
    if yes==4 or 7-len(seq)-yes==4:
        num=(U if yes==4 else V)*grid
        return num//(U+V),-(-num//(U+V))
    left=right=0
    for inc,a,b,w,den in branches(U,V,seq[0],N):
        lo,hi=bound(seq[1:],N,a,b,yes+inc)
        left+=lo*w
        right+=hi*w
    return left//den,-(-right//den)

cases=(
    ((100,768,769,895,896,1000,2000),100000,"3456210"),
    ((742,747,827,897,986,1000,2000),10000,"2456310"),
    ((9800,9996,9997,9998,9999,10000,23000),23923,"3456120"))
for row,N,winner in cases:
    seq=tuple(row[int(i)] for i in winner)
    threshold=bound(seq,N)[0]
    for rival in permutations(row):
        if rival!=seq:
            assert bound(rival,N)[1]<threshold,(winner,rival)

# Distinct interior thresholds of the last voter on 3-3 histories.
row=(0,990,991,997,998,1000,2100)
N=100000
knots=set()
for word in keep:
    states=[(1,1,0)]
    for i,letter in enumerate(word[:6]):
        states=[(a,b,yes+inc) for U,V,yes in states if max(yes,i-yes)<4
                for inc,a,b,_,_ in branches(U,V,row[int(letter)],N)]
    local={F(abs(a-b),a+b) for a,b,yes in states if yes==3
           and 0<N*abs(a-b)<row[1]*(a+b)}
    assert len(local)==6
    knots.update(local)
assert len(knots)==18
print(f"[PASS] first-sixth, {n} identities, 6 sign triples, 10 opening pairs, "
      "3 strict winners against 5039 rivals each, 18 interior knots")
