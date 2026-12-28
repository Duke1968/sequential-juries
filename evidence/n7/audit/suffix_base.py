"""Base suffix audit. No proof or evaluation code is imported."""
from fractions import Fraction as F
from itertools import combinations, permutations
from sympy import symbols, diff, expand, cancel, integrate

if not __debug__:
    raise RuntimeError("Run without -O")

x,y,r,z,s,t,P,Q = symbols("x y r z s t P Q")
checks = 0

def eq(lhs, rhs, poly=False):
    global checks
    assert (expand if poly else cancel)(lhs-rhs)==0, checks
    checks += 1

D = lambda v,x: 2+v*(x-v)
p = lambda v,x: (x+v)*D(v,x)/(4*x)
k = lambda v,x: (x+v)/D(v,x)
# State likelihood masses for a ballot for +.
u,v = [(1+j*r)/2*integrate((1+j*x*s)/2,(s,-r/x,1)) for j in (1,-1)]
eq(u+v,p(r,x))
eq(u-v,(x+r)**2/(4*x))
eq((u-v)/(u+v),k(r,x))
eq(diff(k(r,x),r),(2-x*x+2*x*r+r*r)/D(r,x)**2)
eq(diff(k(r,x),x),2*(1-r*r)/D(r,x)**2)
eq(diff(p(r,x),x),-r*(2-x*x-r*r)/(4*x*x))
eq(diff(p(r,x),r),(2+x*x-3*r*r)/(4*x))

# Strip the factors 16xyD_x^2, 16xyD_x from the two ballot masses.
def numerators(x,y):
    d = D(r,x)
    M = (x+r)*(y*d+x+r)
    return M*(2*d*d+(x+r)*(y*d-x-r)),M*(y*d+x+r)
A,B = numerators(x,y)
C,E = numerators(y,x)
dx,dy = D(r,x),D(r,y)
eq(A,16*x*y*dx**2*p(r,x)*p(k(r,x),y))
eq(B,16*x*y*dx*p(r,x)*(y+k(r,x))**2/(4*y))
J = (x-y)*(1-r*r)**2
K = (x*x+y*y)*(2-r*r)+2*x*y*(1-r*r)-(x+y)*r*(2-r*r-x*y)-2*r*r
N = 16-2*(x*x+y*y)-12*r*r+2*r**4+r*(x+y)*(8-3*r*r-x*y)+r*r*(x*x+4*x*y+y*y)
eq(A*dy**2-C*dx**2,J*(2*(x+y)+r*(x-r)*(y-r))*N,True)
eq(B*dy-E*dx,J*K,True)
eq(K,(x*(x-r)+y*(y-r))*(2-r*r)+2*(1-r*r)*(x*y-r*r)
   +r*(x*y*(x+y)-2*r**3),True)

# The inner clipping seam. Only x,y can reach it, never y,x.
a = (y*(2-r*r)-r)/(1-r*y)
eq(k(r,a),y)
eq(a-y,(y-r)*(1+r*y)/(1-r*y))
f = 4*y*dy*(z+r)**2-numerators(y,z)[1]
eq(diff(f,z),2*(y-r)*dy*(z*(2-r*r-y*r)-y+r),True)
eq((y*(2-r*r-y*r)-y+r),(y+r)*(1-y*r),True)

# Propagating the unanimous event. First component probability, second bias mass.
h = Q/P
f,g = P*p(h,z),P*(z+h)**2/(4*z)
for lhs,rhs in ((diff(f,P),(z+h**3)/(2*z)),(diff(f,Q),(2+z*z-3*h*h)/(4*z)),
                (diff(g,P),(z*z-h*h)/(4*z)),(diff(g,Q),(z+h)/(2*z))):
    eq(lhs,rhs)
eq(f.subs(Q,P*z),P)
eq(g.subs(Q,P*z),P*z)
eq(g-Q,P*(z-h)**2/(4*z))

# Tied histories. Verify the second moment and the dissent correction.
eq(sum(p(j*r,x)*k(j*r,x)**2 for j in (1,-1)),
   r*r+(x*x-r*r)*(1-r*r)**2/((2-r*r)**2-r*r*x*x))
eq(sum(p(j*r,x)*k(j*r,x) for j in (1,-1))/2, (x*x+r*r)/(4*x))
v = k(-r,x)/t
eq(p(-r,x)*(t-k(-r,x))**2/(4*t), t*t*D(-r,x)**2*v*(1-v)**2/(16*x))
eq(4-27*s*(1-s)**2,(1-3*s)**2*(4-3*s),True)
eq(k(-y,x)-y,(x-3*y+y*y*(x+y))/D(-y,x))

def prior(r):
    return ((1+r)/2,(1-r)/2)

def step(state,x):
    u,v = state
    if not u+v:
        return state,state
    z = max(-1,min(1,(v-u)/(x*(u+v))))
    base,tilt = (1-F(z))/2,x*(1-z*z)/4
    a,b = u*(base+tilt),v*(base-tilt)
    return (a,b),(u-a,v-b)

def score(state,seq,yes):
    if yes>=4 or not sum(state):
        return state[0]
    if 7-len(seq)-yes>=4:
        return state[1]
    a,b = step(state,seq[0])
    return score(a,seq[1:],yes+1)+score(b,seq[1:],yes)

def pair(r,x,y):
    a,b = step(step(prior(r),x)[0],y)[0]
    return a+b,a-b

def strict_inversion(r,seq):
    seq = list(seq)
    while True:
        idx = next((i for i in range(2) if seq[i]<seq[i+1]),None)
        if idx is None:
            return False
        u,v = prior(r) if idx==0 else step(prior(r),seq[0])[0]
        if u+v and -seq[idx+1]<(u-v)/(u+v)<seq[idx]:
            return True
        seq[idx],seq[idx+1] = seq[idx+1],seq[idx]

def gain(z,s):
    return max(0,z-s)**2/(4*z)

grid = tuple(F(i,8) for i in range(1,8))
biases = tuple(F(i,8) for i in range(-8,9))
pairs = leads = ties = 0
for y,x in combinations(grid,2):
    for r in biases:
        for w in (y,k(r,x)) if -x<r<x else (y,):
            old,new = pair(r,w,x),pair(r,x,w)
            assert all(d>=e and (d>e)==(-x<r<w) for d,e in zip(new,old))
            pairs+=1
for a,b,c in combinations(grid,3):
    for r in biases:
        top = score(prior(r),(c,b,a),1)
        for seq in permutations((a,b,c)):
            diff0 = top-score(prior(r),seq,1)
            assert diff0>=0 and (diff0>0)==strict_inversion(r,seq)
            leads+=1
        for x,t in ((a,b),(b,a)):
            gap = top-score(prior(r),(x,c,t),1)
            lower = (pair(r,c,x)[1]-pair(r,x,c)[1])/2
            assert gap>=lower and (not lower or gap>lower)
            if r<0:
                continue
            gap = score(prior(r),(c,b,a),2)-score(prior(r),(x,c,t),2)
            if r>=c:
                assert gap==0
            elif r>=x:
                q = p(-r,c)
                j,v = k(r,c),k(-r,c)
                bonus = lambda h: p(-h,b)*gain(a,k(-h,b)) if h<b else 0
                assert gap==(1-q)*(gain(b,j)+bonus(j))+q*(gain(b,v)-gain(t,v)+bonus(v))
                equal = j>=b and (v>=b or (t==b and k(-v,b)>=a))
                assert gap>=0 and (gap==0)==equal
            else:
                loss = (x*x-r*r)*(1-r*r)**2/(((2-r*r)**2-r*r*x*x)*4*c)
                extra = 0 if t<=k(-x,c) else t*t/(27*c)
                assert gap>=-loss-extra
                if k(-b,c)>=b:
                    assert gap==-loss
            ties+=1

# Exact copying seams for the two later ballots. Perturb just one ability.
r,c = F(1,3),F(3,4)
b,v = k(r,c),k(-r,c)
a = k(-v,b)
eps = F(1,10000)
assert 0<a<a+eps<r<b<b+eps<c and 0<v<v+eps<r
def tied_gap(x,b):
    return score(prior(r),(c,b,x),2)-score(prior(r),(x,c,b),2)
assert tied_gap(a,b)==0
assert tied_gap(a+eps,b)>0 and tied_gap(a,b+eps)>0
def copied_middle(b):
    return score(prior(r),(c,b,v/2),2)-score(prior(r),(b,c,v/2),2)
assert copied_middle(v)==0 and copied_middle(v+eps)>0
# Sharpness precisely on k(-b,c)=b.
a,b,r = F(1,8),F(1,4),F(1,5)
c = b*(3-b*b)/(1+b*b)
assert k(-b,c)==b
loss = score(prior(r),(b,c,a),2)-score(prior(r),(c,b,a),2)
assert loss==(b*b-r*r)*(1-r*r)**2/(((2-r*r)**2-r*r*b*b)*4*c)>0

# Fixed-prefix examples. 0,1,2 denote the increasing suffix ranks.
for row,den,win,floor in (((1,2,3,4,5,6,7),8,(2,1,0),F(3,1000)),
                          ((6,3,7,2,1,5,8),10,(1,2,0),F(2,1000)),
                          ((9,12,7,6,1,2,3),13,(0,2,1),F(5,10**8))):
    seq = tuple(F(i,den) for i in row)
    vals = {idx:score(prior(F(0)),seq[:4]+tuple(seq[4+i] for i in idx),0)
            for idx in permutations(range(3))}
    assert vals.pop(win)>max(vals.values())+floor
assert len({p for p in permutations(range(7)) if p[-2]>p[-1]})==2520
print(f"[PASS] suffix, {checks} identities, {pairs} pairs, {leads} leads, {ties} ties, 3 fixed prefixes")
