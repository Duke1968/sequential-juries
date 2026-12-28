"""Independent fifth-position algebra, chart cover and exact chronological obstructions."""
from fractions import Fraction as F
from itertools import permutations, product
from sympy import symbols, diff, cancel

if not __debug__:
    raise RuntimeError("Run without -O")

def eq(lhs,rhs):
    assert cancel(lhs-rhs)==0

h,r,t=symbols('h r t')
def D(s): return 2+t*s*(h-s)
def K(s): return (h+s)/D(s)
def P(s): return (h+s)*D(s)/(4*h)

# Magnitudes, probabilities and monotone endpoint rules for active ballots.
eq(P(r)+P(-r),1)
eq(P(r)/K(r),D(r)**2/(4*h))
eq(K(r)-r,(h-r)*(1-t*r*r)/D(r))
eq(h/2-K(-r),r*(2-t*h*(h+r))/(2*D(-r)))
eq(K(r)-h/2,r*(2-t*h*(h-r))/(2*D(r)))
eq(diff(K(r),r),(2-t*(h*h-2*h*r-r*r))/D(r)**2)
eq(diff(K(r),h),2*(1-t*r*r)/D(r)**2)
eq(diff(K(r),t),-r*(h*h-r*r)/D(r)**2)
eq(diff(P(-r),h),r*(2-t*(h*h+r*r))/(4*h*h))
eq(diff(P(-r),r),-(2+t*(h*h-3*r*r))/(4*h))
eq(diff(P(-r),t),-r*(h*h-r*r)/(4*h))
eq(P(r)*K(r)-P(-r)*K(-r),r)
eq(P(r)*K(r)+P(-r)*K(-r),r+(h-r)**2/(2*h))

# Copying region, last two restricted votes.
eq(P(-r)*diff(K(-r),h),(h-r)*(1-t*r*r)/(2*h*D(-r)))
eq(D(-r)-(1-t*r*r),1-t*r*h)
eq(diff((h-r)**2/(2*h),h)-(h-r)/(2*h),r*(h-r)/(2*h*h))

# Second-moment enclosure and competing order through the strongest.
q=r*r
U=1-t*q
E=D(r)*D(-r)
eq(E,4*U-t*t*q*(h*h-q))
eq(E-4*U**2,t*q*(4-3*t*q-t*h*h))
eq(P(r)*K(r)**2+P(-r)*K(-r)**2,q+(h*h-q)*U**2/E)
eq(q+(h*h-q)*U/4,(h*h+(3-t*h*h)*q)/4+t*q*q/4)
b,z=symbols('b z')
eq((b*b+3*(z*z+3*q)/4)/4-(b*b+(3-t*b*b)*q)/4,
   (3*z*z+(4*t*b*b-3)*q)/16)
eq(b*b*(1-q/(z*z))-(b*b-q),q*(z*z-b*b)/(z*z))
p,H,A=symbols("p H A")
eq(A*H*(1-p)/p-(1-A)*H,H*(A/p-1))
print("[PASS] endpoint signs, copy restriction, both moments, conditional comparison")

# Piecewise coverage on all closed-cell endpoints and interval interiors.
D=2**24
bands=[(0,9,0,9,F(1,32)),(9,12,0,9,F(63,2048)),(12,16,0,8,F(1,56)),
       (12,16,8,9,F(1,48)),(0,6,9,12,F(1,40))]
for z,b in product(range(33),repeat=2):  # /32, hence endpoints and midpoints
    covered=[h for l,u,a,e,h in bands if 2*l<=z<=2*u and 2*a<=b<=2*e]
    assert bool(covered)==(b<=18 or (b<=24 and z<=12))
    assert all(0<F(int(h*D),D)<=h for h in covered)
for b,c,d in permutations(range(3)):
    if c>d:
        assert [max(b,c),min(max(b,d),c),min(b,d)]==sorted([b,c,d],reverse=True)
for signs in product((-1,1),repeat=6):
    side=m=1
    tape=[1]
    for k,i in enumerate(signs,2):
        m=1+i*m
        side*=i
        tape.append(side)
        assert m==sum(tape)*side
        end=max(tape.count(-1),tape.count(1))==4
        assert end==(abs(m)+k>=8)
        if k==3: assert m in (3,-1,1)
        if k==4: assert end==(tape==[1]*4)
        if end: break
print("[PASS] five closed charts, tail permutation and quota masks")

def f(r): return r*(1-r)**2/2
narrow,wide=F(".036"),F(".043")
for a,k in ((narrow,F(7,64)),(wide,F(1,12))):
    assert min(k,F(".4")**2/2)>a
    assert min(k,F(1,32))>2*a/3
    assert min((1-u)*(3*u-1)/2 for u in (F(1,2),F(7,8)))>a
    assert f(F(".675"))-F(".075")*a>F(".75")*a
    if a==narrow:
        assert (k-a)/2>a
    else:
        assert F(".7")*k-F(".3")*a>a
        assert F(".7")*(k-a)/2>F(".3")*a

cost1=tuple(map(F,(".036",".027",".018",".009")))
L1=max(c*min(F(i,8),F(".45")) for i,c in enumerate(cost1,1))
assert L1==F(".00675")
L2=L1+F(".9")*cost1[-1]
assert L2==F(".01485")
for u,rho in ((F(".625"),1),(F(".75"),F(".6"))):
    assert f((F(".9")+u)/2)-(F(".9")-u)*narrow/2>rho*L2
for u in (F(1,2),F(3,4)):
    assert u*((1-u*u)/16-narrow/2)>L1

cost2=tuple(map(F,(".043",".032",".0275",".0225",".0188",".0125",".0075")))
ell=cost2[2]
E=max(c*F(i,16) for i,c in enumerate(cost2,2))
assert E==F(".00705")
W=max((c-ell)*F(i,16) for i,c in enumerate(cost2,2))
assert W==F(".0019375") and ell+W/F(".375")<(F(".11")-wide)/2
# Alternative to the 203-node scalar recursion for z>=3/4.
# In the constant-minimum branch r>=3/8 and s<=1/2 settle every cell.
assert F(".11")*F(3,8)-wide/2>E+cost2[-2]
# Otherwise r>=1/2 and f(r)-C*s decreases in both variables.
stack=[(F(0),F(".75"),F(".75"),F(1))]
leaves=0
while stack:
    l,u,m,z=stack.pop()
    if (z+u)/2>=F(1,2):
        C=F(".035") if m-u>=F(".22") else wide
        H=0 if 2*m+l>=F(5,2) else cost2[-1] if m>=F(7,8) else cost2[-2]
        p=max(l,F(1,2))
        if p*(f((z+u)/2)-C*(z-u)/2)<=(1-p)*(E+z*H):
            assert u-l>F(1,2**18)
            stack.extend((a,b,c,d) for a,b in ((l,(l+u)/2),((l+u)/2,u))
                         for c,d in ((m,(m+z)/2),((m+z)/2,z)))
            continue
    leaves+=1
print("[PASS] analytic scalar margins, independent high-z proof,",leaves,"leaves")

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


def reliability(nums,scale,word,all_active=False):
    seq=tuple(F(nums[int(i)],scale) for i in word)
    if all_active:
        live=[(F(1,2),F(1,2),0)]
        for j,h in enumerate(seq,1):
            kids=[]
            informative=False
            for a,b,k in live:
                u,v=posterior_inc((a,b),h)
                if 0<u+v<a+b: informative=True
                for x,y,o in ((u,v,k+1),(a-u,b-v,k)):
                    if x+y and max(o,j-o)<4: kids.append((x,y,o))
            live=kids
            assert informative
    return score(seq)

def first(w,live=False):
    return reliability((1,20,400,4998,4999,5000,10000),100000,w,live)
old=first("0125643",True)
assert min(first("3456210"),first("0156432"))>old
assert old>F(1,50000)+max(first("".join(a)+"6"+"".join(b))
                           for a in permutations("012") for b in permutations("345"))
def second(w,live=False):
    return reliability((1,10,270,690,700,780,1000),10000,w,live)
old=second("0145632",True)
assert second("0156432")+F(1,10000)<old<second("0146532")-F(1,10000)
print("[PASS] exact obstructions, all voters informative, 36 first-profile rivals")
