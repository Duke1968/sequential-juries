"""Independent algebra and rational likelihood checks for n7/thirdlast."""
from fractions import Fraction as Q
from itertools import permutations
from sympy import symbols, diff, cancel

if not __debug__:
    raise RuntimeError("Run without -O")

t,h,y,z,r,a,b,x,k,L,M,V,W,u = symbols("t h y z r a b x k L M V W u")
D = lambda v,x: 2+t*v*(x-v)
P = lambda v,x: (x+v)*D(v,x)/(4*x)
K = lambda v,x: (x+v)/D(v,x)
g = lambda v,x: (x-v)**2/(4*x)
identities = 0

def eq(left, right):
    global identities
    assert cancel(left-right) == 0, identities
    identities += 1

# Confirmation, dissent, mass ordering and copy geometry.
eq(K(h,x)-h, (x-h)*(1-t*h*h)/D(h,x))
eq(x-K(h,x), (x-h)*(1+t*h*x)/D(h,x))
eq(x/2-K(-h,x), h*(2-t*x*(x+h))/(2*D(-h,x)))
eq(diff(K(h,x),x), 2*(1-t*h*h)/D(h,x)**2)
eq(diff(K(h,x),h), (2-t*(x*x-2*x*h-h*h))/D(h,x)**2)
eq(-diff(P(-h,x),h)/P(-h,x), 1/(x-h)+t*(x+2*h)/D(-h,x))
eq(K(-Q(3,4),2), Q(5,8)/(1-Q(33,32)*t))
assert Q(4,5)+Q(7,8)/(2-Q(3,8)*Q(11,8)) < 2

# Continuation after a forced first copy. The conditional gain is in c units.
eq(P(-h,x)*K(-h,x), (x-h)**2/(4*x))
eq(diff(P(-h,1),h,2), 3*t*h/2)
eq(diff(P(-h,1),h), -(2+t*(1-3*h*h))/4)
eq((h+g(h,a))-h*diff(h+g(h,a),h), (a*a-h*h)/(4*a))
eq(P(-h,b)*g(K(-h,b),a), (b-h)*(a*D(-h,b)-b+h)**2/(16*a*b*D(-h,b)))
eq((1-u)*(1+3*u/4)**2-1, u*(8-15*u-9*u*u)/16)
assert 8-15*Q(2,5)-9*Q(2,5)**2 > 0
assert Q(1,2)-Q(3,16)-Q(1,4)*Q(9,16)>0
eq(diff(P(-h,x),x)/P(-h,x), 1/(x-h)-1/x-t*h/D(-h,x))
assert 4-Q(4,3)-Q(1,6)>Q(1,2)

# Trailer. Compare the normalized Q increment, final threshold and weight.
d=1-h
X=h+d*y
F=D(h,X)
J=(1-t*h*h)*y/F
j=h+d*J
H=2+t*j*d*(1-J)
T=((1+t*h)**2*d*y*y+2*y*(h**3*t*(t-2)+3*h+2)-4*(1+h)*(1-t*h*h))/(16*X*F)
eq(K(h,X), j)
eq(P(h,X)*(1+j)**2/4, (1+h)**2/4+d**2*y*T)
eq(h+d*z-K(j,1), d*((1-J)*(1+t*j)/H-(1-z)))
eq(P(h,X)*P(j,1)/(4*(h+d*z)), (X+h)*F*(1+j)*H/(64*X*(h+d*z)))
eq((K(h,1)-h)/d, (1-t*h*h)/(2+t*h*d))
eq((Q(11,10)*(1-a)/(a-h)-1)*(a-h)/(1-a), Q(11,10)-(a-h)/(1-a))

# Tie secants and positive-part clipping. L and M denote the two positive gaps.
l=b-h
v=a*D(-h,b)
eq(16*(g(h,b)+P(-h,b)*g(K(-h,b),a)), l/b*(v+2*l+l*l/v))
eq((g(r,x)-g(r,a))/(x-a), ((a-r)/a+r*(x-r)/(a*x))/4)
eq((P(-r,x)-P(-r,a))/(x-a), r*((2-t*r*r)/(a*x)-t)/4)
for s in [-1,1]:
    eq((K(s*r,x)-K(s*r,a))/(x-a), 2*(1-t*r*r)/(D(s*r,x)*D(s*r,a)))
A = r+(1-r)*k
eq((1-K(r,A))/(1-A), 1+k*(1+t*r*A)/((1-k)*D(r,A)))
eq((W+2*M+M*M/W)-(V+2*L+L*L/V),
   (W-V)*(1-(L/V)*(M/W))+(M-L)*(2+L/V+M/W))
eq((1-x/y)-(1-h), (-(x-h)+h*(y-1))/y)
eq((Q(11,10)*(1-k)-k)/k, Q(11,10)*(1-A)/(A-r)-1)

# Integrate the two state likelihoods from the signal threshold to quota.
def step(mass,ability):
    p,q = mass
    raw = (q-p)/(ability*(p+q))
    cut = max(-1,min(1,raw))
    base = (1-Q(cut))/2
    bonus = ability*(1-cut*cut)/4
    left,right = p*(base+bonus),q*(base-bonus)
    if left+right:
        yield "+",(left,right)
    if left+right < p+q:
        yield "-",(p-left,q-right)

def value(mass,positive,remaining):
    if positive==4:
        return mass[0]
    if 7-len(remaining)-positive==4:
        return mass[1]
    return sum(value(m,positive+(s=="+"),remaining[1:]) for s,m in step(mass,remaining[0]))

def prefix(first):
    paths = {"":(Q(1,2),Q(1,2))}
    for ability in first:
        paths = {h+s:m for h,p in paths.items() for s,m in step(p,ability) if h or s=="+"}
    assert sum(map(sum,paths.values())) == Q(1,2)
    return paths

def tie_gain(r,t,x,y,z):
    out = (x-r)**2/(4*x)
    for w in (r,-r):
        den = 2+t*w*(x-w)
        j = (x+w)/den
        gap = max(Q(0),y-j)
        v = z*(2-t*j*(y+j))
        out += (x+w)*den/(4*x)*gap/y*(v+2*gap+gap*gap/v)/16
    return out

def trailer_gain(h,t,x,w):
    d = 1-h
    y,z = (x-h)/d,(w-h)/d
    F = 2+t*h*d*y
    J = (1-t*h*h)*y/F
    j = h+d*J
    H = 2+t*j*d*(1-J)
    T = ((1+t*h)**2*d*y*y+2*y*(h**3*t*(t-2)+3*h+2)-4*(1+h)*(1-t*h*h))/(16*x*F)
    loss = (1-J)*(1+t*j)/H-(1-z)
    return (1+h)**2/4+d*d*(y*T+(x+h)*F*(1+j)*H*max(0,loss)**2/(64*x*w))

seen = set()
n = 0
def profile(pool):
    global n
    p = pool[-2]
    assert 0<min(pool) and max(pool)<1 and 2*p<=pool[-1] and len(set(pool))==7
    for initial in permutations(pool[:-1],3):
        alpha,beta,c = sorted(set(pool[:-1])-set(initial))
        a,b,t = alpha/c,beta/c,c*c
        first = prefix(initial+(pool[-1],))
        prob = {h:sum(m) for h,m in first.items()}
        mag = {h:abs(m[0]-m[1])/prob[h]/c for h,m in first.items()}
        if "+--+" not in prob:
            assert "+-+-" not in prob
            seen.add("no split")
        elif "+-+-" not in prob:
            seen.add("third copy")
        else:
            assert prob["+-+-"]<=prob["+--+"]
            assert mag["+-+-"]>=mag["+--+"]
        if "+--+" in prob:
            assert mag["+--+"] >= Q(5,8)/(1-t)
            assert mag["+++-"] <= mag["+--+"]
        if "++-+" in prob:
            assert mag["++-+"]>=Q(3,4)
        assert mag["+++-"]>=Q(9,16)
        all_orders = list(permutations((alpha,beta,c)))
        scores = {o:sum(value(m,h.count("+"),o) for h,m in first.items()) for o in all_orders}
        A,B,E = (alpha,c,beta),(beta,c,alpha),(c,beta,alpha)
        assert max(scores.values()) == max(scores[B],scores[E])
        if any(h!="++++" and v<a for h,v in mag.items()):
            assert scores[A] < max(scores[B],scores[E])
        r = mag.get("+--+",1)
        if r>=a:
            assert scores[A]<=scores[E]
        else:
            lam = max(0,Q(11,10)*(1-a)/(a-r)-1)
            seen.add("positive lambda" if lam else "zero lambda")
            def blend(vals):
                A,B,E=vals
                return (B-A)/(b-a)+lam*(E-A)/(1-a)
            assert blend([scores[o] for o in (A,B,E)])>0
            for h,m in first.items():
                vv = [value(m,h.count("+"),o)/prob[h]/c for o in (A,B,E)]
                if h in ("+--+","+-+-"):
                    if mag[h]<a:
                        for val,o in zip(vv,(A,B,E)):
                            assert val-(1/c+mag[h])/2 == tie_gain(mag[h],t,*(z/c for z in o))
                        assert vv[1]>vv[0] and blend(vv)>0
                        if h=="+-+-": seen.add("second active")
                    elif mag[h]<1:
                        seen.add("second copy")
                        assert blend(vv)>=-max(0,(1-a)/8-lam*(2*a-b)**2/(64*a))
                    else:
                        seen.add("all copy")
                        assert len(set(vv))==1
                else:
                    assert blend(vv)>=0
                    if h=="+++-":
                        assert blend(vv)>0
                        for val,(x,w) in zip(vv,((a,b),(b,a))):
                            assert val-(1/c-mag[h])/2 == trailer_gain(mag[h],t,x,w)
        n+=1

for row in [(15,25,32,33,34,35,70),(8,16,19,20,24,25,50),(1,2,3,4,5,6,21)]:
    profile(tuple(Q(v,100) for v in row))
seam = (Q(10,131),Q(1,5),Q(1,4),Q(7,20),Q(9,25),Q(2,5),Q(4,5))
profile(seam)
assert "+-+-" not in prefix((seam[1],seam[2],seam[0],seam[6]))
# Conditional ties at R=a, R=b, R=1 and K(r,1)=b.
c0,r0,a0 = Q(1,4),Q(3,4),Q(4,5)
b0 = (1+r0)/(2+c0**2*r0*(1-r0))
assert r0<a0<b0<1
for s in (r0,a0,b0,Q(1)):
    masses = ((1+c0*s)/2,(1-c0*s)/2)
    vals = []
    for o in ((a0,1,b0),(b0,1,a0),(1,b0,a0)):
        val=value(masses,2,tuple(c0*v for v in o))/c0
        vals.append(val)
        if s<=a0:
            assert val-masses[0]/c0 == tie_gain(s,c0**2,*o)
    if s>=a0:
        assert vals[2]>=vals[0] and vals[1]-vals[0]>=-(1-s)*(b0-a0)/8
    if s==1:
        assert len(set(vals))==1

assert {"no split","third copy","positive lambda","zero lambda","second active","second copy","all copy"} == seen,seen
print(f"[PASS] thirdlast, {identities} identities, {n} rational prefixes, {', '.join(sorted(seen))}")
