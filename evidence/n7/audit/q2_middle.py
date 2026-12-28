"""Independent weak-opener audit for q=2, strongest fourth."""
from collections import defaultdict
from itertools import permutations,product
from fractions import Fraction as F
from math import comb
from sympy import symbols, cancel, diff, ZZ
from sympy.polys.rings import ring

if not __debug__:
    raise RuntimeError("Run without -O")

def active_polynomial():
    # Build the expected square directly from all four outcome masses.
    R,j,r,T=ring("j,r,T",ZZ)
    def J(a,b):
        entries=[]
        for s in (j,-j):
            d,n=2+T*s*(a-s),a+s
            # K = n/d. The second outcome contributes (b +/- K)^3/(4b D).
            lp,lm=b*d+n,b*d-n
            dp,dm=2*d*d+T*n*lm,2*d*d-T*n*lp
            num=(lp**3*dm+lm**3*dp).exquo(4*b*d)
            entries.append((n*d*num,dp*dm))
        (a1,b1),(a2,b2)=entries
        return a1*b2+a2*b1,4*a*b1*b2
    p,q=J(r,R.one)
    a,b=J(R.one,r)
    W=(64*(p*b-q*a)).exquo(1-r*r)-(4-T*(2-T+(10-4*T)*j*j))*q*b
    assert all(i%2==0 and l%2==1 for i,l,k in W)
    terms={(i//2,l//2,k):int(v) for (i,l,k),v in W.items()}
    degrees=tuple(map(max,zip(*terms)))
    # x=(A+B s)/(m(1+s)). Convolve each axis separately.
    for axis,(A,B,m) in enumerate(((0,1,4),(1,4,4),(0,1,1))):
        d=degrees[axis]
        table={}
        for h in range(d+1):
            row=defaultdict(int)
            for i in range(h+1):
                for l in range(d-h+1):
                    row[i+l]+=m**(d-h)*comb(h,i)*A**(h-i)*B**i*comb(d-h,l)
            table[h]=row
        out=defaultdict(int)
        for key,v in terms.items():
            for i,q in table[key[axis]].items():
                out[key[:axis]+(i,)+key[axis+1:]]+=v*q
        terms=out
    counts=[0,0]
    for ijk in product(*(range(d+1) for d in degrees)):
        c=terms.get(ijk,0)
        assert c>=0
        counts[c>0]+=1
    assert counts[1]==2250,counts
    print(f"[PASS] active exchange from four masses, 2250 positive and {counts[0]} zero full-grid coefficients")
active_polynomial()

def eq(a,b):assert cancel(a-b)==0
h,j,z,t,r,v,V,w,u,d,x,X,c,s=symbols('h j z t r v V w u d x X c s')
def D(p,h,t=t):return 2+t*p*(h-p)
def K(p,h,t=t):return (p+h)/D(p,h,t)
def P(p,h,t=t):return (p+h)*D(p,h,t)/(4*h)
def M(X,h):
    A=1-t*X
    return X+(h*h-X)*A*A/(4*A-t*t*X*(h*h-X))
for i in (-1,1):
    eq(P(i*v,h)/K(i*v,h),D(i*v,h)**2/(4*h))
    eq((K(i*j,r)-K(i*j,1))/(1-r),-2*(1-t*j*j)/(D(i*j,1)*D(i*j,r)))
    eq((P(i*j,r)-P(i*j,1))/(1-r),i*j*(2-t*(r+j*j))/(4*r))
    slope=(u-v)/(1-r)
    p,q=K(i*v,r),K(i*u,1)
    dd=t*(i*((v+u)/2+(r+1)*slope/2)-(v+u)*slope)
    eq((q-p)/(1-r),(1+i*slope-(p+q)*dd/2)*2/(D(i*v,r)+D(i*u,1)))
    eq((P(i*u,1)-P(i*v,r))/(1-r),i*(slope*(2+t*(1-v*v-u*v-u*u))-v*(2-t*(r+v*v))/r)/4)
    eq(diff(K(i*v,h),v),i*(1-t*K(i*v,h)*(h-2*i*v))/D(i*v,h))
    eq(diff(K(i*v,h),h),(1-i*t*v*K(i*v,h))/D(i*v,h))
    eq(diff(K(i*v,h),t),-K(i*v,h)*i*v*(h-i*v)/D(i*v,h))
eq(diff(P(v,h),v),(2+t*(h*h-3*v*v))/(4*h))
eq(diff(P(v,h),h),v*(t*(h*h+v*v)-2)/(4*h*h))
eq(diff(P(v,h),t),v*(h*h-v*v)/(4*h))
# u7xy increments and v3reverse terminal square are equivalent in expectation.
G=M(v*v,h)-v*v
H=h*h-v*v
T=t*v*v
a=t*H/(1-T)
L=4-a*T
eq(G,H*(1-T)/L)
eq(diff(G,h),8*h*(1-T)/L**2)
eq(diff(G,v),2*v*(1-T)*(a*(a-T)/L**2-(1+a)/L))
eq(diff(G,t),-2*H*v*v*(2-a)/L**2)
eq(diff(M(X,h),X,2).subs(X,v*v),2*t*(a**3+16-8*a+4*T*(1-a))/L**3)
eq(a**3+16-8*a-9,(1-a)*(7-a-a*a))
eq(2*sum(P(i*v,1)*K(i*v,1) for i in (-1,1)),1+v*v)
eq(2*v+(c-v)**2/c,c+v*v/c)
eq((c-v)**2/c-(c-w)**2/c,(w-v)*((1-v/c)+(1-w/c)))
print("[PASS] active secants, both derivative trees and corrected through-four constant")

# Moving sixth threshold and the two-product loss formulas.
delta=d-x
omega=(w-v)/delta
U,u=1-v/d,1-w/x
eq((x*u*u-d*U*U)/delta,U*u-(1+omega)*(U+u))
for i in (-1,1):
    eq((P(i*w,x)-P(i*v,d))/delta,i*(v*(2-t*(v*v+x*d))/(x*d)+omega*(2+t*(x*x-v*v-v*w-w*w))/x)/4)
    k,q=K(i*v,d),K(i*w,x)
    midpoint=(k+q)/2
    eq((q-k)/delta,(-1+i*t*midpoint*(v+w)/2+i*omega*(1-t*midpoint*((d+x)/2-i*(v+w))))*2/(D(i*v,d)+D(i*w,x)))
eq(K(v,d)-v,(d-v)*(1-t*v*v)/D(v,d))
eq((P(d/2,h)*K(d/2,h)+P(-d/2,h)*K(-d/2,h)
    -P(x/2,h)*K(x/2,h)-P(-x/2,h)*K(-x/2,h))/delta,(d+x)/(8*h))
assert 2-2*F(5,8)**2==F(39,32)
print("[PASS] support split, moving sixth threshold and copying upper slope")

# Enumerate all words with weak first and last, high second, third, fifth, sixth.
slots=(1,2,4,5)
promote=("5124","1524","1254","1245")
down=("5142","5412","4512","1542","4152","1452","4125","1425")
classes=defaultdict(list)
for word in permutations("0123456"):
    x,y,z,lead,c,d,e=word
    if {x,e}!={"0","1"} or lead!="6":continue
    rank="".join(map(str,sorted(slots,key=lambda i:word[i])))
    if z<y:
        assert rank not in promote+down
        tag="middle"
    elif z<c:
        assert rank in promote
        tag="promote"
    else:
        assert rank in down
        tag="down"
    classes[tag].append("".join(word))
assert {k:len(v) for k,v in classes.items()}=={"middle":24,"promote":8,"down":16}
assert set(classes["promote"])==set("0346521 1346520 0246531 1246530 0236541 1236540 0236451 1236450".split())
assert len(set(promote+down))==12
for order in map(lambda rank:list(map(int,rank)),promote+down):
    a,b,f,h=order
    for roles in ((b,f,h,3,a,0),(a,f,h,3,b,0),(a,b,h,3,f,0)):
        assert sorted(roles)==list(range(6))
        assert list(roles[:3])==sorted(roles[:3],key=order.index)
for i,j,m in product(range(4),range(4,8),range(4)):
    if i>=2 and m<2:
        # At and below 5/8 low is available, with c=max and d<=z.
        assert promote[m][-1]=="4" and promote[m].index("5")<promote[m].index("2")
for rank in map(lambda p:list(map(int,p)),promote[:2]):
    for roles in ((1,2,4,3,5,0),(5,2,4,3,1,0),(5,1,4,3,2,0),(5,1,2,3,4,0)):
        assert sorted(roles)==list(range(6)) and rank.index(roles[1])<rank.index(roles[2])
        assert roles[-1]==0
print("[PASS] 24+8+16 words, 4+64+8+16 panels and rank maps")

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


def physical(order,M):
    return tuple(F(i)*M for i in order)
def check(x,y,z,c,d,e,M=F(1,2)):
    A=physical((x,y,z,1,c,d,e),M)
    a,b,f,h=sorted((y,z,c,d))
    alt=[(b,f,h,1,a,x,e),(a,f,h,1,b,x,e),(a,b,h,1,f,x,e)]
    if y>z:
        alt.append((x,z,y,1,c,d,e))
    else:
        alt.append((d,y,z,1,c,x,e))
        if z<c and d<=z and d<=F(5,8):
            alt.extend([(y,z,c,1,d,x,e),(d,z,c,1,y,x,e),(d,y,c,1,z,x,e)])
    assert max(score(physical(q,M)) for q in alt)>score(A)
    return A

# Exact boundary on opening agreement, with adjacent profiles on both sides.
for x,y in [(F(1,16),F(".999")),(F(1,2),F(".92"))]:
    z=K(x/2,y,F(1,4))
    assert F(1,2)<z<y
    for eps in (-1,0,1):
        check(x,y,z+F(eps,10**8),F(".67"),F(".85"),F(".47"))
# Copy at five with a live informative sixth after ++---.
p=check(F(".25"),F(".64"),F(".85"),F(".53"),F(".92"),F(".43"))
a,b=F(1,2),F(1,2)
for h,i in zip(p,"++--"):
    u,v=posterior_inc((a,b),h)
    a,b=(u,v) if i=="+" else (a-u,b-v)
assert b>a>0 and p[4]<(b-a)/(a+b)<p[5]
assert not sum(posterior_inc((a,b),p[4]))
assert 0<sum(posterior_inc((a,b),p[5]))<a+b
check(F(1,4),F(".54"),F(".8"),F(".9"),F(5,8),F(".45"))
A=check(*(F(n,128) for n in (1,65,66,127,67,64)),M=F(127,128))
assert score(A)>score((A[5],)+A[1:5]+(A[0],A[6]))+F(1,500)
print("[PASS] exact threshold profiles, copied fifth before active sixth, exchange obstruction")
