"""Independent identities, rank enumeration and boundary probes for the 19-order reduction."""
from itertools import permutations,product
from fractions import Fraction as F
from math import comb
from sympy import Poly,symbols,cancel,diff

if not __debug__:
    raise RuntimeError("Run without -O")

def eq(a,b):
    assert cancel(a-b)==0

def nonneg(expr,*xs):
    # Coefficient transformation (1+s)^n p(s/(1+s)), one coordinate at a time.
    A=Poly(expr,*xs)
    degrees=A.degree_list()
    out={}
    for i,c in A.terms():
        for k in product(*(range(x,y+1) for x,y in zip(i,degrees))):
            v=c
            for n,a,b in zip(degrees,i,k):
                v*=comb(n-a,b-a)
            out[k]=out.get(k,0)+v
    assert min(out.values())>=0

x,r,z,y,w,T,t,V,k,f,a,b,c,u,v=symbols('x r z y w T t V k f a b c u v')
def D(p,h,t=t): return 2+t*p*(h-p)
def K(p,h,t=t): return (h+p)/D(p,h,t)
def P(p,h,t=t): return (h+p)*D(p,h,t)/(4*h)
def M(V,h): return V+(h*h-V)*(1-t*V)**2/((2-t*V)**2-t*t*V*h*h)

# s4two: two-ballot secants in units of x, effective scale t.
q=F(1,2)
eq((P(q,r)-P(r/2,1))/(1-r),(1+1/r)*(8-t*(1+r*r))/32)
eq((K(-r/2,1)-K(-q,r))/(1-r),2*(24-t*(2*r*r+7*r+2))/((8-t*r*(2+r))*(8-t*(2*r+1))))
eq((K(r/2,1)-K(q,r))/(1-r),2*(8-t*(2*r*r+r+2))/((8+t*(1-(1-r)**2))*(8+t*(2*r-1))))
gain=(M(r*r/4,1)-M(F(1,4),r))/(1-r)
floor=(1+r)/16*(1-t*(1+(1-t)*r*r)/4)
AB=((8-t)**2-4*t*t*r*r)*((8-t*r*r)**2-4*t*t*r*r)
nonneg(cancel(64*AB*(gain-floor)/(t*t*(1+r))).subs(r,(x+1)/2),x,t)
# Third moment derivative grows in T, decreases in k.
A=4-T*k
slope=1+(1-T)*(k*(k-T)/A**2-(1+k)/A)
eq(diff(M(V,w),V),slope.subs({T:t*V,k:t*(w*w-V)/(1-t*V)}))
for g in (diff(slope,T),-diff(slope,k)):
    nonneg(cancel(A**3*g),T,k)
alpha=(12-4*t+t*t)/16
L=t*V**2*(16-t*(8-t*t)-t*V*(12-4*t+t*t))/(16*((2-t*V)**2-t*t*V))
eq(M(V,1),F(1,4)+alpha*V+L)
print("[PASS] opening reversal, supporting slopes and through-five remainder")

# s4swap and s4third: four-vote moment identities and slope upper bound.
E=(2-t*V)**2-t*t*V
J=t*V*(1-V)*(4-t*(1+3*V))/(4*E)
eq(M(V,1),(1+3*V)/4-J)
upper=(12+t*(7*V-3))/16
nonneg(cancel((upper-diff(M(V,1),V))*E**2).subs(V,25*x/64),x,t)
def den(h): return 4*(1-t*z*z)-t*t*z*z*(h*h-z*z)
eq((M(z*z,y)-M(z*z,w))/(y-w),4*(y+w)*(1-t*z*z)**3/(den(y)*den(w)))
eq((P(z,w)-P(z,y))/(y-w),z*(2-t*(z*z+y*w))/(4*y*w))
eq(1-(F(1,4)+3*(y*y/4+3*x*x/16)/4)/(y*w)-a*(1+w/y),
   F(7,16)-(16+9*x*x+12*(y-w)**2)/(64*y*w)+(F(3,16)-a)*(1+w/y))
r1=K(-u,w)
r2=K(-v,y)
du=(v-u)/(y-w)
eq((r2-r1)/(y-w),
   (1+t*(r1+r2)*(u+v)/4-(1-t*(r1+r2)*((w+y)/2+u+v)/2)*du)*2/(D(-u,w)+D(-v,y)))
eq((P(-v,y)-P(-u,w))/(y-w),
   ((u*(2-t*u*u)+v*(2-t*v*v))/(2*w*y)-t*(u+v)/2
    -(t*(w+y)/2+(2-t*(u*u+u*v+v*v))*(w+y)/(2*w*y))*du)/4)
# Lower direct comparison at w <= 27/32, also used by s4third.
for s,h,plus in ((w,y,y*y-w*w),(y,w,0)):
    eq(16*w*(1+(4*h*h+3*s*s+9*z*z)/16)-16*(w*w+(4+3*y*y+9*z*z)/16),
       (1-w)*(12*w-4-4*w*w-9*z*z)-3*(1-w)*y*y+w*plus)
print("[PASS] second-fourth cancellation, derivative majorant and path secants")

# Curvature and inversion of r0. Here w is the fourth ability.
E5=f*D(-u,w)-w+u
J5=w*P(-u,w)*(f-r1)**2/f
kp=diff(r1,u)
ep=diff(E5,u)
eq(J5,r1*E5**2/(4*f))
eq(diff(kp,u),2*t*(r1+(w+2*u)*kp)/D(-u,w))
eq(diff(J5,u,2),r1*ep**2/(2*f)+kp*E5*ep/f-t*r1*E5+diff(kp,u)*E5**2/(4*f))
eq(diff(P(z,1)*K(z,1),z,2),F(1,2))
eq(K(-u,u+2*b*(1-t*u*u)/(1+t*u*b)),b)
lower=K(-F(5,8),1)
eq(2*lower-F(3,8),F(65,64)*t*lower)
assert F(1,32)-F(1,64*16)>F(1,64)
assert F(11,64)**2/(4*F(3,8)) < F(1,16)*F(63,64)**2
assert D(-F(13,16),1,F(4,5))>F(2,3)
assert K(F(5,8),1,F(4,5))==F(26,35)
assert D(-F(26,35),1,1)>F(2,3)
assert F(1,2)**2*F(9,16)*F(3,2)==F(27,128)
assert 2*(1-F(1,4))/(2+F(1,16))**2>F(11,16)*F(27,128)
for i,j,l in product((-1,1),repeat=3):
    m5=1-l*j*(1+i)
    assert (abs(m5)==1)==(i<0 or l==j)
    if abs(m5)==1: assert 1+i*m5==0
for i in (-1,1):
    # Sixth decrease in units of the old sixth ability, w = new input / x.
    U=x*w
    gamma=(U-z)/(1-x)
    sec=(2-t*(1-i*(z+U)-z*U))/(D(i*z,1)*D(i*U,1))
    eq((K(i*z,1)-K(i*U,x))/(1-x),2*(1-t*U**2)/(D(i*U,1)*D(i*U,x))-i*gamma*sec)
print("[PASS] curvature, inversion, derivative cuts and retained final signs")

def eligible(word):
    # Input from fortyfour: keep both tail orientations after i456, i465,
    # i564, with the two-small-opening rows permitting descending only.
    x,y,z,w,u,v,a=word
    if x>'3' or a>min(u,v):
        return False
    if y+z+w in ('465','564'):
        return True
    if y+z+w=='456':
        return x>='2'
    return y<'4' and z in '45' and w=='6' and u>v

pool={''.join(p) for p in permutations('0123456') if eligible(p)}
assert len(pool)==44
for step,n in ((lambda o:o=='2456130',1),
               (lambda o:o[3]=='6' and o[0]>o[1],12),
               (lambda o:o[2]=='6' and o[0]<'2',8),
               (lambda o:o[1:4]=='564',4)):
    doomed=set(filter(step,pool))
    assert len(doomed)==n
    pool-=doomed
assert len(pool)==19
third={p for p in pool if p[2]=='6'}
assert third=={'2465310','2465130','3465210','3465120'}
candidates=set('3456210 2456310 2356410 3456120 3465210 3564210 4563210 3465120'.split())
assert candidates-pool=={'3564210','4563210'}
assert len(pool-candidates)==13 and len(pool-third)==15
print("[PASS] 44 to 19, including 13 outsiders and four conditional third-place orders")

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


def superior(order,*rivals):
    def value(seq):
        return score(tuple(F(q)/2 for q in seq))
    assert max(map(value,rivals))>value(order)

for y,z,c in ((F(9,64),F(".94"),F(11,16)),(F(3,16),F(8,13),F(".90"))):
    x=2*y
    d,e=F(".12"),F(".1")
    h,w=max(z,c),min(z,c)
    superior((x,y,z,1,c,d,e),(y,x,z,1,c,d,e),(x,w,h,1,y,d,e),
             (d,w,h,1,x,y,e),(y,w,h,1,x,d,e))
# Exchange at the small/high chart seam, both suffix orientations.
for w in (F(".83"),F(27,32),F(".92")):
    x,y,c,b,a=map(F,(".26",".96",".47",".25",".15"))
    for suffix in ((c,b,a),(b,c,a)):
        p=(x,y,1,w)+suffix
        if w<=F(27,32): superior(p,(x,w,y,1,c,b,a))
        if w>=F(27,32): superior(p,(x,w,1,y)+suffix)

# The fifth voter is exactly on the least tied input at eps=0.
x,y,c,w=map(F,(".05",".89",".45",".9"))
tau=F(1,4)
r0=K(-K(K(-x/2,y,tau),1,tau),w,tau)
for eps in (-1,0,1):
    b=r0+F(eps,10**7)
    a=(b+x)/2
    assert x<a<b<c
    for f,d in ((c,b),(b,c)):
        p=x,y,1,w,f,d,a
        rivals=[(x,min(y,w),max(y,w),1,c,b,a),(d,y,1,w,f,x,a)]
        if f==b and b<=r0:
            assert score(tuple(j/2 for j in (x,y,F(1),w,c,b,a)))>=score(tuple(F(j)/2 for j in p))
        else:
            superior(p,*rivals)
print("[PASS] exact opening copy, chart seam and least-tie thresholds including a>x")
