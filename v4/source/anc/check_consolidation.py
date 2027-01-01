"""Independent diagnostics for the consolidation. Use Python 3 and SymPy."""
from fractions import Fraction as F
from itertools import combinations, permutations
from functools import lru_cache

@lru_cache(maxsize=50000)
def step(v, a):
    if abs(v) >= a:
        return ((1 if v > 0 else -1, F(1), v),)
    result = []
    for side in (1,-1):
        d = 2 + v*(side*a-v)
        result.append((side, (a+side*v)*d/(4*a), (v+side*a)/d))
    return tuple(result)

def walk(order):
    nodes = [(F(0),0,F(1))]
    for a in order:
        children = []
        for v, gap, mass in nodes:
            for side, prob, u in step(v,a):
                if prob:
                    children.append((u,gap+side,mass*prob))
        nodes = children
    return nodes

def score(order):
    # Keep the tally. Frozen histories cannot earn information after quota.
    total = F(0)
    def node(v,i,j,mass):
        nonlocal total
        if i == 3 or j == 3:
            total += mass*(1+(v if i==3 else -v))/2
        else:
            for side,prob,u in step(v,order[i+j]):
                if prob:
                    node(u,i+(side==1),j+(side==-1),mass*prob)
    node(F(0),0,0,F(1))
    return total

def scores(a):
    choices = {o:score(o) for o in permutations(a)}
    best = max(choices.values())
    actual = {o for o,v in choices.items() if v==best}
    reps = [tuple(a[int(i)] for i in s) for s in ("23410","13420")]
    benchmark = max(choices[o] for o in reps)
    proposed = set()
    for o in reps:
        if choices[o] != benchmark:
            continue
        proposed.add(o)
        x,y = o[-2:]
        if all(abs(gap)==3 or -gap*v<=-x or -gap*v>=y for v,gap,mass in walk(o[:3])):
            proposed.add(o[:3]+(y,x))
    if proposed != actual:
        raise AssertionError(("[FAIL] tie rule",a,actual,proposed))
    return len(actual)

def observed(a):
    degree = 2 if len(a)==3 else 1
    values = {o:sum(mass*abs(v)**degree for v,gap,mass in walk(o)) for o in permutations(a)}
    best = max(values.values())
    for o,val in values.items():
        if val==best and not o[0]<o[1]<o[2]:
            raise AssertionError(("[FAIL] unordered observed prefix",o,best))

def sample():
    grid = [F(i,10) for i in range(1,10)]
    grid += [F(1,40)]
    grid.sort()
    for n in [3,4]:
        profiles = list(combinations(grid,n))
        for a in profiles:
            observed(a)
        print("[PASS]",len(profiles),"profiles of",n,"observations")
    profiles = list(combinations(grid,5))
    for raw,d in [([1,2,3,4,16],20),([15,16,17,20,25],100),
                  ([15,16,17,20,35],100),([38,39,40,52,62],100)]:
        profiles.append(tuple(F(i,d) for i in raw))
    ties = sum(scores(a)>1 for a in profiles)
    print("[PASS]",len(profiles),"five-voter profiles, all 120 orders,",ties,"profiles with ties")

if __name__ == "__main__":
    sample()

# Identities for the observation operator and the change from stopping to observation.
from sympy import symbols, cancel, diff, Rational as R, simplify
x,t,h,z,w,p,v=symbols("x t h z w p v", positive=True)
D=8-t*(2*x+1)
E=8-t*(1+x*x)
F=8-t*x*(2+x)
m=2*(2-x)/F
d=2*(2*x-1)/D
a=2*(x*x+x+1)/((1+x)*E)
P=(1+x/2)*(2+t*x/2*(1-x/2))/4
Pd=(x+R(1,2))*(2+t*(x-R(1,2))/2)/(4*x)
U=2*(2+x)/(8+t*x*(2-x))
V=2*(2*x+1)/(8+t*(2*x-1))
J=(a-m)*(1+x)*E*F/2
u=(1-p)/(2-t*p*(1+p))
A=2*(1-p)*(1-(1-p)**2/(1+p)**2)
X=4*p/(1+p)
r=(z+p)/(2+p*(z-p))
s=(z-p)/(2-p*(z+p))
q=(z-p)*(2-p*(z+p))/(4*z)
B=z*z-v
C=1-v
tests=[
 Pd-P-(1-x*x)*E/(32*x), Pd*V-P*U-(Pd-P)*a,
 (1-Pd)/(Pd-P)-(2*x-1)*D/((1-x*x)*E),
 J-(8-5*t)*(2*x*x-1)-t*(1-x)*(2*x**3+4*x**2-4*x-3),
 m-d-2*(1-x)*(24-t*(2*x**2+7*x+2))/(F*D),
 m+d-2*(1+x)/F-2*t*(2*x-1)*(1-x**2)/(F*D),
 (1+x)*(2*x-1)-2*(2-x)*(2*x**2-1)-(1-x)*(3+2*x-4*x**2),
 (a/m).subs(x,1)-1-(8-5*t)/(2*(8-2*t)),
 A-8*p*(1-p)/(1+p)**2, 1-A-(1-3*p)**2/(1+p)**2,
 X*(2-X)**2/A-2*(1-p)/(1+p),
 r+s-z-z*p**2*(z*z-p*p)/((2+p*(z-p))*(2-p*(z+p))),
 (1-q)*r*r+q*s*s-p*p-(B*C*C/(4*C-v*B)).subs(v,p*p),
 diff((4*C-v*B)/(B*C**2),v)-4*(B+C)/(B*B*C*C)+(1+v)/C**3,
 4*z*q*(-s.diff(p))-(z-p)*(2-z*z-2*z*p+p*p)/(2-p*(z+p)),
 (h/2+x**2/(8*h)-x/2)-h*(2-x/h)**2/8,
 (2-t*u**2)**2-t*t*h*h*u*u-4*(1-t*u**2)**2-t*u**2*(4-3*t*u**2-t*h*h)
]
for i,vv in enumerate(tests):
    vvv=cancel(vv)
    if vvv!=0:raise ValueError(("[FAIL]",i,vvv))
print("[PASS]",len(tests),"identities for the four-observation reduction")
