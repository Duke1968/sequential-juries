"""q=2. Exact algebra and independent profile and rank probes, separate from traversal."""
from fractions import Fraction as F
from itertools import permutations,product
from sympy import Poly, symbols, diff, cancel, expand

if not __debug__:
    raise RuntimeError("Use Python without -O")


def eq(a,b):
    assert cancel(a-b)==0


x,u,v,h,w,X,t,k,r,T,s,z,d,B,A=symbols('x u v h w X t k r T s z d B A')
def D(a,h,t=t): return 2+t*a*(h-a)
def P(a,h,t=t): return (h+a)*D(a,h,t)/(4*h)
def K(a,h,t=t): return (h+a)/D(a,h,t)
def H(X,h,t=t): return X+(h*h-X)*(1-t*X)**2/((2-t*X)**2-t*t*X*h*h)
def mean(a,b): return (a+b)/2

# Derivatives of active and copying terms in Old and ex::Tree.
eq(P(u,h)+P(-u,h),1)
eq(sum(P(i*u,h)*K(i*u,h)**2 for i in [1,-1]),H(u*u,h))
eq(sum(2*P(i*u,h)*K(i*u,h) for i in [1,-1]),h+u*u/h)
eq(w+u*u/w-(u-w)**2/w,2*u)
for a,b in [(u,-2*(u-w)/w),(w,(u-w)/w*(2+(u-w)/w))]:
    eq(diff(-(u-w)**2/w,a),b)
eq(diff(P(u,h),u),(2+t*(h*h-3*u*u))/(4*h))
eq(diff(P(u,h),h),u*(t*(u*u+h*h)-2)/(4*h*h))
eq(diff(P(u,h),t),u*(h*h-u*u)/(4*h))
eq(diff(K(u,h),u),(1-t*(h-2*u)*K(u,h))/D(u,h))
eq(diff(K(u,h),h),(1-t*u*K(u,h))/D(u,h))
eq(diff(K(u,h),t),-u*(h-u)*K(u,h)/D(u,h))
eq(4-u*(2+u-u*u)**2,(1-u)**2*(4+4*u-u**3))

def slope(T,k): return 1-(1-T)*(1+k)/(4-k*T)+(1-T)*k*(k-T)/(4-k*T)**2
R=t*X
q=t*(h*h-X)/(1-R)
Y=4-q*R
J=H(X,h)-X
eq(J,(h*h-X)*(1-R)/Y)
eq(diff(J,X),slope(R,q)-1)
eq(diff(J,h),8*h*(1-R)/Y**2)
eq(diff(J,t),-2*(h*h-X)*X*(2-q)/Y**2)
eq(diff(slope(T,k),T)*(4-k*T)**3,2*(2*T*k*(1-k)+k**3+4*k*(1-k)+8))
eq(diff(slope(T,k),k)*(4-k*T)**3,-4*(1-T)*(T+2)*(2-k))

# Opening secants and the through-three squared moment estimate.
half=F(1,2)
eq((P(half,r)-P(r/2,1))/(1-r),(1+1/r)*(8-t*(1+r*r))/32)
eq((K(-r/2,1)-K(-half,r))/(1-r),
    2*(24-t*(2*r*r+7*r+2))/((8-t*r*(2+r))*(8-t*(2*r+1))))
eq((K(r/2,1)-K(half,r))/(1-r),
    2*(8-t*(2*r*r+r+2))/((8+t*(1-(1-r)**2))*(8+t*(2*r-1))))
G=(H(r*r/4,1)-H(F(1,4),r))/(1-r)
g=(1+r)*(1-t*(1+(1-t)*r*r)/4)/16
poly=Poly(cancel(64*((8-t)**2-4*t*t*r*r)*((8-t*r*r)**2-4*t*t*r*r)*(G-g)/(t*t*(1+r))),r,t)
assert all(i%2==0 for i,j in poly.monoms())
squares=sum(c*((s+F(1,4))**(i//2)*(1+s)**(4-i//2))*z**j*(1+z)**(4-j)
            for (i,j),c in poly.terms())
coefs=Poly(expand(squares),s,z)
assert len(coefs.terms())==25 and min(coefs.coeffs())>0

# Third-fourth exchange, same motions as a second-third exchange in y units.
L=4*(1-R)**3/((2-R)**2-t*R)/((2-R)**2-t*R*w*w)
eq((1+H(X,w)-w-H(X,1)/w)/(1-w),1-H(X,1)/w-(1+w)*L)
for i in (1,-1):
    eq((K(i*u,w)-K(i*u,1))/(1-w),-2*(1-t*u*u)/(D(i*u,1)*D(i*u,w)))
    eq((P(i*u,w)-P(i*u,1))/(1-w),i*u*(2-t*u*u-t*w)/(4*w))
    du=(v-u)/(1-w)
    e=i*mean(u,v)
    a=mean(K(i*u,w),K(i*v,1))
    c=mean(w,1)
    eq((K(i*v,1)-K(i*u,w))/(1-w),
       (1-a*t*e+i*(1-a*t*(c-2*e))*du)/mean(D(i*u,w),D(i*v,1)))
    eq((P(i*v,1)-P(i*u,w))/(1-w),i*((t*c+(2-t*(u*u+u*v+v*v))*c/w)*du
           +t*mean(u,v)-mean(u*(2-t*u*u),v*(2-t*v*v))/w)/4)
    # pair_floor active last-ballot correction, z=e/d
    n=K(i*r,1,T)
    p=P(i*r,1,T)
    b=1-n/z
    j=(1-r)**2+p*z*b*b
    price=A*p+i*B*(2+T*(1-3*r*r))/4
    force=i*B*(1+i*r)*(1-T*n*(1-2*i*r))/2
    eq(A*j+B*diff(j,r),(1-r)*(A*(1-r)-2*B)+price*z*b*b-force*b)
eq((A*x*x-B*x*(1-x))*(4*A+B)+B*B*(1-x),
   ((2*A+B)*x-B)**2 + A*B*x*x)

# Maximal agreement probability at each slab endpoint.
for top,tmax,agr,spl in [(5,F(1,4),-6,20),(5,F(1,4),-3,12),(5,1,-3,12),(6,1,-3,13)]:
    p=F(3,4)*(1+tmax*F(top,8)**2/8)
    assert p*agr+(1-p)*spl>0
for j in range(4,7):
    assert F(3,4)*F(j+1,8)<F(j,8)
assert K(F(1,4),F(1,2),1)==F(4,11)
assert K(-F(1,4),1,1)==F(4,9)
print("[PASS] conditional derivatives, active secants, pair tangent, 25 opening coefficients and slab weights")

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


# Compute relative-favorite gains conditioned on a third and fourth ballot.
def by_condition(seq,M):
    x,y,h,w,*last=seq
    t=M*M
    seen=set()
    def paths(a,m,b):
        if b<=a:
            yield F(1),a,m+1
        else:
            for i in (1,-1):
                yield P(i*a,b,t),K(i*a,b,t),1+i*m
    def tail(a,m,k):
        if k+abs(m)>=8: return F(0)
        c=seq[k]
        g=max(0,c-a)**2/c
        if k==6: return g
        return g+sum(p*tail(v,n,k+1) for p,v,n in paths(a,m,c))
    def pair(a,m):
        assert a<h
        g=w+H(a*a,h,t)/w
        for p,v,n in paths(a,m,h):
            if v>=w and n+1<4 and v<last[0]: seen.add("live")
            if v==w: seen.add("seam")
            g+=p*(sum(q*tail(b,l,4) for q,b,l in paths(v,n,w))-max(0,v-w)**2/w)
        return g
    g=sum(p*pair(a,m) for p,a,m in paths(x/2,1,y))
    actual=score(tuple(M*v for v in seq))
    assert g==4*(actual-half)/M
    return actual,seen

M=F(99,100)
x,y,z,h,c,d,e=seq=tuple(F(i,100) for i in (98,99,51,100,60,32,18))
def rho(seq): return score(tuple(M*s for s in seq))
assert rho(seq)-rho((x,z,y,h,c,d,e))>F(3,10000)
assert rho((z,x,y,h,c,d,e))-rho(seq)>F(1,200)
# Include the third-vote seam at both x<z and x>z.
for x in [F(52,100),F(84,100)]:
    y=F(91,100)
    z=K(x/2,y,M*M)
    assert z>half and (x<z)==(x==F(52,100))
    assert rho((min(x,z),max(x,z),y,h,c,d,e))>rho((x,y,z,h,c,d,e))
history=set()
count=0
for M in (F(1,11),F(99,100)):
    for x,y in ((F(9,10),F(7,10)),(F(11,20),F(59,100)),(half,half)):
        u=K(-x/2,y,M*M)
        for w in (half,K(u,1,M*M),F(5,8),F(3,4),F(7,8),F(999,1000)):
            for d in (F(1,128),F(1,16),half):
                s=(x,y,F(1),w,F(99,100),d,d)
                a,events=by_condition(s,M)
                history.update(events)
                count+=1
                if y>=x and w>=y:
                    b,_=by_condition((x,y,w,F(1),*s[4:]),M)
                    assert b>a
assert history=={"live","seam"}
print(f"[PASS] exact failed plain swap, two third-vote seams, {count} conditional probes including copied fourth and live fifth")

early,opening,last,keep4,other=[set() for _ in range(5)]
for i,j,k,c in permutations("2345"):
    if i<j:
        word=i+j+k+"6"+c+"10"
        (early if j>k or k<c else keep4).add(word)
    word=i+j+"6"+k+c+"10"
    (opening if j<i else last if j<k and i<c else other).add(word)
assert early==set("2346510 2436510 2536410 2546310 3426510 3526410 3546210 4526310 4536210".split())
assert keep4==set("3456210 2456310 2356410".split())
assert opening==set("3264510 3265410 4263510 4265310 4362510 4365210 5263410 5264310 5362410 5364210 5462310 5463210".split())
assert last==set("2364510 2365410 2465310".split())
assert len(other)==9
print("[PASS] disjoint h10 removals 9+12+3. Three fourth and nine third survive these cuts")

for M,weak,high in [
    (F(99,100),[F(1,400),F(1,128)],[5001,5002,9500,9999]),
    (F(1,100),[F(1,256),F(1,32)],[5500,5600,5700,9900]),
    (F(2,3),[F(1,3),half],[5100,5600,7300,9100])]:
    a=weak+[F(v,10000) for v in high]+[F(1)]
    for word in sorted(early|opening|last):
        seq=tuple(a[int(i)] for i in word)
        x,y,z,w,c,d,e=seq
        if word in early:
            if z<y:
                if z>=K(x/2,y,M*M): rival=[(x,z,y,w,c,d,e)]
                else: rival=[(min(x,z),max(x,z),y,w,c,d,e)]
            else:
                rival=[(x,y,c,w,z,d,e),(x,z,c,w,y,d,e),(y,z,c,w,x,d,e)]
        elif word in opening:
            high=tuple(sorted((x,y,w,c)))
            rival=[(y,x,z,w,c,d,e)]
            rival.extend(high[:i]+high[i+1:]+(z,high[i],d,e) for i in range(4))
        else:
            rival=[(x,y,w,z,c,d,e)]
        assert all(sorted(v)==a for v in rival)
        assert rho(seq)<max(map(rho,rival))
print("[PASS] 72 rational profiles checked against prescribed rivals")
