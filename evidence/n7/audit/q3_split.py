"""Independent exact identities, paths and chart coverage for q3mid and q3top."""
from fractions import Fraction as F
from itertools import product
from sympy import symbols, cancel, diff

if not __debug__:
    raise RuntimeError("Run without -O")

x, h, t, y, w, b, X, N, n = symbols("x h t y w b X N n")
D = lambda v, a: 2+t*v*(a-v)
K = lambda v, a: (a+v)/D(v,a)
P = lambda v, a: (a+v)*D(v,a)/(4*a)
tau = lambda a, z: t*(a*a-z)/(1-t*z)
d = lambda a, z: 4-t*z*tau(a,z)
H = lambda a, z: z+(a*a-z)*(1-t*z)/d(a,z)
J = lambda a, z: z*(a*a-z)*(1-t*(a*a-z)/d(a,z))
checks = 0

def eq(lhs, rhs):
    global checks
    assert cancel(lhs-rhs) == 0, checks
    checks += 1

def delta(fn):
    return (fn(y)-fn(w))/(y-w)

# Active vote moments and exchange derivatives. Use x with either sign.
eq(P(x,h)+P(-x,h), 1)
eq(2*sum(P(v,h)*K(v,h) for v in (x,-x)), h+x*x/h)
eq(sum(P(v,h)*K(v,h)**2 for v in (x,-x)), H(h,x*x))
eq(-diff(K(x,h),h), -2*(1-t*x*x)/D(x,h)**2)
eq(-diff(P(x,h),h), x*(2-t*(x*x+h*h))/(4*h*h))
eq(diff(K(x,h),x), (1-K(x,h)*t*(h-2*x))/D(x,h))
eq(diff(P(x,h),x), (2+t*(h*h-3*x*x))/(4*h))
eq(diff(P(x,h),t), x*(h*h-x*x)/(4*h))
eq(diff(K(x,h),t), -K(x,h)*x*(h-x)/D(x,h))
eq(delta(lambda a:P(x,a)), x*(t*(x*x+y*w)-2)/(4*y*w))
eq(delta(lambda a:K(x,a)), 2*(1-t*x*x)/(D(x,y)*D(x,w)))
eq(H(h,X), X+(h*h-X-t*J(h,X))/4)
eq(delta(lambda a:H(a,X)), 4*(y+w)*(1-t*X)/(d(y,X)*d(w,X)))
eq(delta(lambda a:J(a,X)), (y+w)*X*(1-t*(y*y-X)/d(y,X)
                                               -4*t*(w*w-X)/(d(y,X)*d(w,X))))
V = t*X
r, D1 = tau(1,X), d(1,X)
dr = -t*(1-t)/(1-V)**2
eq(diff(r,X), dr)
eq(diff(J(1,X),X), (1-2*X)*(1-t*(1-X)/D1)
                   +t*X*(1-X)*(1-(1-X)*(dr*V+t*r)/D1)/D1)
A = lambda a, m: (1+3*H(a,X)-t*m)/4
dq = (y+A(w,n)/y-w-A(y,N)/w)/(y-w)
eq(dq, 1-A(y,N)/(y*w)-delta(lambda a:3*H(a,X)/4)/y+t*(N-n)/(4*y*(y-w)))
C = 1-(4+9*X+3*(w*w+w*y+y*y))/(16*w*y)
eq(dq, C+t*((3*J(y,X)+4*N)/(w*y)+(3*delta(lambda a:J(a,X))
                                            +4*(N-n)/(y-w))/y)/16)
eq(diff(C,w), (4+9*X+3*y*y-3*w*w)/(16*w*w*y))
eq(diff(C,y), (4+9*X+3*w*w-3*y*y)/(16*y*y*w))
# Centered fallback, derivatives of the second moment increment.
r, D1 = tau(h,X), d(h,X)
eq(diff(H(h,X),h), 8*h*(1-V)/D1**2)
eq(diff(H(h,X)-X,X), (1-V)*(r*(r-V)/D1**2-(1+r)/D1))
eq(diff(H(h,X),t), -2*(h*h-X)*X*(2-r)/D1**2)

# Re-derive conditional signed and tie secants before clipping.
k, v, p, q = K(x,1), K(x,b), P(x,1), P(x,b)
U = lambda a: 2*(1-t*a*a)/(D(a,1)*D(a,b))
S = lambda a,c: (2-t*(b*b-b*(a+c)-a*c))/(D(a,b)*D(c,b))
eq((K(x,b)-K(h,b))/(x-h), S(x,h))
eq((k-v)/(1-b), U(x))
eq((k-x)/(1-x), (1-t*x*x)/D(x,1))
# Use un-nested symbols for the two conditional probability secants.
eq((q-p)/(1-b), x*(2-t*(b+x*x))/(4*b))
eq((P(-h,1)-P(-h,b))/(1-b), h*(2-t*(b+h*h))/(4*b))
eq((P(-h,b)-P(-y,b))/(y-h), (2+t*(b*b-y*y-y*h-h*h))/(4*b))
V = t*x*x
G = (1+b*b)*(2-V)+2*b*(1-V)-(1+b)*x*(2-V-t*b)-2*x*x
eq((p*(b+k)**2/b-q*(1+v)**2)/(1-b), (1-V)**2*G/(4*b*D(x,1)*D(x,b)))
Vh = lambda a: 4*(1-t*X)-t*t*X*(a*a-X)
eq((b+H(1,X)/b-1-H(b,X))/(1-b), -1+H(1,X)/b+4*(1+b)*(1-t*X)**3/(Vh(1)*Vh(b)))
# Tangents for the tie correction and for the sorting penalty.
g = lambda a: (a-x)**2/a
eq(g(b)+(h-b)*diff(g(b),b), (1-x*x/b**2)*(h-2*b*x/(b+x)))
f = lambda a: X-N*a+n*a*a
eq(f(x)-f(h)-(2*n*h-N)*(x-h), n*(x-h)**2)

# Rank labels in midfour order x,y,w,b,c,e, inserting the maximum.
def place(code):
    z = "".join("354120"[i] for i in code)
    return z[:3]+"6"+z[3:]

assert tuple(map(place, ((4,0,1,2,3,5),(0,2,1,4,3,5),(4,2,1,0,3,5)))) == (
    "2356410", "3456210", "2456310")
margins = {}
for i,j,k in product((1,-1), repeat=3):
    votes = [1, i, i*j, i*j*k]
    lead = votes[-1]*sum(votes)
    assert lead == 1+k*(1+j*(1+i))
    margins["".join("+" if a>0 else "-" for a in votes)] = lead
assert sorted(margins.values()) == [-2,0,0,0,2,2,2,4]
assert {h for h,m in margins.items() if not m} == {"+--+","+-+-","++--"}
assert margins["+++-"] == -2
assert F(1,2)+F(3,8)*F(27,32) < F(27,32)
assert F(7,8) < F(29,32)
assert F(1,16)/F(1,2) == F(1,8)
assert F(3,8)*F(1,2)**2 == F(3,32)

# Closed panels in units of 1/32, coordinates w,t,c.
early = [((2*j,min(2*j+2,27)),(0,32),(2,16)) for j in range(8,14)]
early += [((max(27,2*j),2*j+2),(2*k,2*k+4),(2,16))
          for k in range(4,15,2) for j in range(13,16) if k>4 or j==13]
top = [((j,30 if j==29 else 32),(2*k,2*k+2),(2,16))
       for j in (29,30) for k in range(6)]
cut = (2,5,8,16)
mid = [((j,j+1),(0,8 if j==27 else 12),cut[k:k+2])
       for j in (27,28) for k in range(3)]
panels = early+top+mid
assert len(panels) == 40
domain = ((16,32),(0,32),(2,16))
def doubled_nodes(axis):
    edges = sorted({s for p in panels for s in p[axis]})
    assert (edges[0],edges[-1]) == domain[axis]
    return [2*y for y in edges]+[l+h for l,h in zip(edges,edges[1:])]

cells = 0
for point in product(*(doubled_nodes(i) for i in range(3))):
    containing = [p for p in panels if all(2*l<=s<=2*h for s,(l,h) in zip(point,p))]
    assert containing
    if not any(p in early for p in containing):
        assert any(p in mid+top for p in containing)
    cells += 1
print(f"[PASS] q3 split, {checks} identities, 8 histories, 3 rivals, 40 panels, {cells} cells")
