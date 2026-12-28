"""Four weak voters: independent checks of the 19 to 6 reduction."""
from fractions import Fraction as F
from itertools import permutations,product
from sympy import symbols,diff,cancel

if not __debug__:
    raise RuntimeError("Run without -O")
def eq(a,b): assert cancel(a-b)==0

X,t,w,W,y,v,u,T,k,d,z,a,b,c,h,r=symbols('X t w W y v u T k d z a b c h r')
def D(p,h,t=t):return 2+t*p*(h-p)
def K(p,h,t=t):return (p+h)/D(p,h,t)
def P(p,h,t=t):return (p+h)*D(p,h,t)/(4*h)
R=t*X
def B(W):return (2-R)**2-t*R*W
def H(W):return X+(W-X)*(1-R)**2/B(W)
L=4*(1-R)**3/(B(1)*B(w*w))
eq((1+H(w*w)-w-H(1)/w)/(1-w),1-H(1)/w-(1+w)*L)
eq(diff(H(1),t)/(H(1)-X),-2*X*(2-R-t)/((1-R)*B(1)))
for q,inc,limit in (
        (t,t*X*(8-4*R),X*(-4+4*t-R*(t-R))),
        (X,t*t*(4-R**2),t*(-4+2*t+R*(t+R)))):
    eq(diff(-diff(B(W),q)/B(W),W),inc/B(W)**2)
    eq((diff(L,q)/L).subs(w,1),limit/((1-R)*B(1)))
eq(B(1)-(4-R)*(1-R),R*(1-t))
eq((1-R/2)*(4-R)**2-16*(1-R),R**2*(5-R/2))
eq((K(v,w)-K(v,1))/(1-w),-2*(1-t*v*v)/(D(v,w)*D(v,1)))
eq((P(v,w)-P(v,1))/(1-w),v*(2-t*v*v-t*w)/(4*w))
du=(v-u)/(1-w)
E=-(v+u)/2
A=(K(-u,w)+K(-v,1))/2
C=(w+1)/2
eq((K(-v,1)-K(-u,w))/(1-w),
   (1-A*t*E-(1-A*t*(C-2*E))*du)*2/(D(-u,w)+D(-v,1)))
eq((P(-v,1)-P(-u,w))/(1-w),
   -((t*C+(2-t*(u*u+u*v+v*v))*C/w)*du+t*(u+v)/2-(u*(2-t*u*u)+v*(2-t*v*v))/(2*w))/4)
eq(P(-v,w)/K(-v,w),D(-v,w)**2/(4*w))
print("[PASS] shared high-swap formula, endpoint derivatives, clipped moment bounds")

# Second and first promotions, weighted through-five correction.
f=1-(1-T)*(1+k)/(4-k*T)+k*(1-T)*(k-T)/(4-k*T)**2
eq((4-k*T)**3*diff(f,k),-4*(1-T)*(T+2)*(2-k))
eq((4-k*T)**3*diff(f,T),2*(k**3+8+4*k*(1-k)+2*T*k*(1-k)))
eq(diff(H(1),X),f.subs({k:t*(1-X)/(1-R),T:R}))
alpha=(12-4*t+t*t)/16
eq(H(1)-F(1,4)-alpha*X,t*X**2*(16-t*(8-t*t)-R*(12-4*t+t*t))/(16*B(1)))
eq((H(d*d)-H(y*y))/(d-y),4*(1-R)**3*(d+y)/(B(d*d)*B(y*y)))
eq((K(v,d)-K(v,y))/(d-y),2*(1-t*v*v)/(D(v,d)*D(v,y)))
eq((P(v,d)-P(v,y))/(d-y),-v*(2-t*(v*v+y*d))/(4*y*d))
eq((K(v,d)-K(u,d))/(v-u),(1-t*K(u,d)*(d-u-v))/D(v,d))
eq((P(v,d)-P(u,d))/(v-u),(2+t*(d*d-u*u-u*v-v*v))/(4*d))
eq(2*v+(c-v)**2/c,c+v*v/c)
print("[PASS] weak promotion, monotone slopes and fifth clipping penalty")

# Moving threshold at vote five or six. Here d -> z and v -> u.
eq(z*b*b-d*a*a,(a+b)*(z*b-d*a)+(d-z)*a*b)
g=(u-v)/(d-z)
for i in (-1,1):
    q,p=K(i*v,d),K(i*u,z)
    eq((p-q)/(d-z),
       (i*t*(q+p)*(v+u)/4-1+i*g*(1-t*(q+p)*((z+d)/2-i*(v+u))/2))*2/(D(i*v,d)+D(i*u,z)))
    eq((P(i*u,z)-P(i*v,d))/(d-z),
       i*(v*(2-t*(v*v+z*d))/(z*d)+g*(2+t*(z*z-v*v-v*u-u*u))/z)/4)
    # Fixed final voter e = r*d. Active part. Derivatives in ratio coordinates.
    p,q=P(i*u,1,T),K(i*u,1,T)
    j=p*(r-q)**2/r
    eq(diff(j,u),i*(1-q/r)*((r-q)*(2+T*(1-3*u*u))/4-(1+i*u)*(1-T*q*(1-2*i*u))/2))
    eq(diff(j,T).subs(r,1),(1-q)*((1-q)*i*u*(1-u*u)/4+(1+i*u)*q*i*u*(1-i*u)/2))
    eq(1-q,(1-i*u)*(1+i*T*u)/D(i*u,1,T))
    # Centered comparison differentiates both d entries together.
    j=j.subs(r,1)
    at={u:v/d,T:t*d*d}
    for var,target in [(v,diff(j,u)),(d,j-u*diff(j,u)+2*T*diff(j,T)),(t,d**3*diff(j,T))]:
        eq(diff(d*j.subs(at),var),target.subs(at))
print("[PASS] moving-threshold secants and fixed and repeated terminal derivatives")

# Enumerate inputs to the final four interval jobs directly from the 19 rows.
prior={p for p in ("".join(word) for word in permutations("0123456"))
       if p in ("2456310","3456210","3456120","2465310","2465130","3465210","3465120")
       or (p[0]<p[1]<"4" and p[2:4] in ("46","56") and p[4]>p[5]>p[6])}
assert len(prior)==19
excluded={"2465310":"t4cba","2465130":"t4bca"}
panels=[0]*4
for p in prior:
    x,y,z,lead,c,d,e=p
    if lead!="6" or y>="4":continue
    assert x<y and e<d<"4"<=min(z,c)
    if x<d:
        panels[2*(y<d)+(z>c)]+=1
        excluded[p]="t4weak"
    elif z<c:
        assert p=="2346510"
        excluded[p]="t4zc"
assert panels==[2,2,3,3]
kept=prior-excluded.keys()
assert kept==set("3456210 2456310 3456120 2356410 3465210 3465120".split())
assert {p for p in kept if p[2]=="6"}=={"3465210","3465120"}
for signs in product((-1,1),repeat=5):
    votes=[1]
    side=m=1
    for ballot,i in enumerate(signs,2):
        m=1+i*m
        side*=i
        votes.append(side)
        assert side*m==sum(votes)
        ended=max(votes.count(1),votes.count(-1))==4
        assert ended==(abs(m)+ballot>=8)
        if ballot==4:
            if i<0: assert not ended and m==-signs[1]*(1+signs[0])
        if ballot==5: assert ended==(last*i==2)
        if ballot==6: assert (not ended)==(i==-last)
        if ended: break
        last=m
for parts in (1,2,4,8,16,32):
    assert (2**26)%parts==0
assert F(9,64)-F(1,8)==F(1,64)
print("[PASS] 19 orders, 6 survivors, all four weak panels and quota masks")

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


def likelihood(seq,M=F(1,2)):
    return score(tuple(F(i)*M for i in seq))

def weak(x,y,z,c,d,e):
    assert x<min(y,d) and e<d
    lo,hi=sorted((z,c))
    old=likelihood((x,y,z,1,c,d,e))
    exchange=(d,y,z,1,c,x,e) if d<y else (x,d,z,1,c,y,e)
    pool=[exchange]
    for first,f,g in ((x,y,d),(y,x,d),(d,x,y)):
        pool.append((first,lo,hi,1,max(f,g),min(f,g),e))
    assert max(map(likelihood,pool))>old

for d,y in [(F(3,16),F(".44")),(F(".44"),F(3,16))]:
    for z,c in permutations((F(".55"),F(13,16))):
        for x in (F(1,16),F(1,8),F(9,64)):
            weak(x,y,z,c,d,F(".16"))

# d<y. After +++-- the new sixth copies with probability one at x=h;
# the sign agreeing with the posterior makes 3:3, and e>h observes.
d,y,z,c=map(F,(".46",".49",".94",".55"))
state=F(1,2),F(1,2)
for h,sign in zip((d,y,z,1,c),"+++--"):
    u,v=posterior_inc(state,F(h)/2)
    state=(u,v) if sign=="+" else (state[0]-u,state[1]-v)
assert state[1]>state[0]>0
h=2*(state[1]-state[0])/sum(state)
e=(d+h)/2
assert F(1,8)<h<e<d
assert sum(posterior_inc(state,h/2))==0
assert 0<sum(posterior_inc(state,e/2))<sum(state)
for j in (-1,0,1):
    weak(h+F(j,10**8),y,z,c,d,e)

for suffix in permutations((F(".49"),F(".10"))):
    for w in (F(13,16),F(27,32),F(31,32),F(999999,1000000)):
        a=(F(".26"),F(".74"),1,w)+suffix+(F(".05"),)
        assert likelihood(a[:2]+(w,1)+a[4:])>likelihood(a)
# Standalone third-fifth exchange is insufficient.
def obstruct(order):
    abilities=(13,14,25,32,97,99,100)
    return likelihood(tuple(F(abilities[int(k)],100) for k in order),F(1,10))
assert obstruct("2346510")-obstruct("2356410")>F(34,10**7)
assert obstruct("3456210")-obstruct("2346510")>F(32,10**5)
print("[PASS] joint likelihood thresholds, sixth copying with a live seventh, exchange obstruction")
