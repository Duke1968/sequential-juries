"""Independent exact checks for five-list final comparisons and witness profiles."""
from fractions import Fraction as F
from itertools import permutations
from math import gcd
from pathlib import Path
import sys
from sympy import symbols,cancel,diff

if not __debug__: raise RuntimeError("run without -O")
n7=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(n7/'core'),str(n7.parent)]
from select_order import five_orders
from n7.five_close.select_five import solve

def eq(a,b):assert cancel(a-b)==0
def D(v,h,t):return 2+t*v*(h-v)
def K(v,h,t=1):return (h+v)/D(v,h,t)
def P(v,h,t=1):return (h+v)*D(v,h,t)/(4*h)
def H(X,h,t):return X+(h*h-X)*(1-t*X)**2/((2-t*X)**2-t*t*h*h*X)
def beta(T):return (12-4*T+T*T)/16


u,v,a,b,h,e,x,t,y,w,z=symbols("u v a b h e x t y w z")
r=K(u,1,t)
s=K(-u,1,t)
p=P(u,1,t)
c=-(1-p)*diff(s,u)
m=diff(H(u*u,1,t),u)/(2*u)
# Scaled derivative when only the dissent branch remains active.
mixed=1+(e-s)*(c-diff(p,u)*(e-s)/2)/(e*u)
eq(mixed.subs(e,r),m/r)
eq(diff(mixed,e,2),-(2*c*s+diff(p,u)*s**2)/(u*e**3))
h0=1-t
eq(16*D(-u,1,t)**2*(mixed.subs(e,F(1,2))-beta(t)-F(1,2)+3*u/8),
   t*u*(9*(1-u)**2*(1+3*u+u*u)+u*(1-u)*(19+29*u+12*u*u)*h0+
        (3+3*u+4*u*u+7*u**3+3*u**4)*h0**2+u*(1+u)**2*h0**3))
eq(32*(2*(beta(t)+9*t*u*u/32)+9*t*u*(1-u)/16-3*(3+u)/8),
   (1-u)*(1-t)*(12-4*t)+u*t*(2+4*t))
eq(16*(1+v)*(F(5,4)-t/4-3*v/8-3*(1+(1-v)*(2-t)/(4*(1+v)))/4),
   2-t+(8-7*t)*v-6*v*v)
eq(diff(P(u,h,t),u),(2+t*(h*h-3*u*u))/(4*h))
eq(diff(K(u,h,t),u),(2+t*(u*u+2*h*u-h*h))/D(u,h,t)**2)
eq(diff(p*r+(1-p)*s,u),u)
eq(diff(p*r-(1-p)*s,u),1)
eq(diff(K(u,1,t),u)*p,(1+u)*(2+t*(u*u+2*u-1))/(4*D(u,1,t)))

# Agreement transport and slope loss.
d=K(-F(1,2),x,t)
m0=K(-x/2,1,t)
po=P(F(1,2),x,t)
pn=P(x/2,1,t)
delta=po-pn
A=2*(x*x+x+1)/((1+x)*(8-t*(1+x*x)))
eq(delta,(1-x*x)*(8-t*(1+x*x))/(32*x))
eq(po*K(F(1,2),x,t)-pn*K(x/2,1,t),delta*A)
eq((A-m0)*delta/((1-po)*(m0-d)),
   ((8-5*t)*(2*x*x-1)+t*(1-x)*(2*x**3+4*x*x-4*x-3))/
   ((2*x-1)*(24-t*(2*x*x+7*x+2))))
eq((K(v,b)-K(v,a))/(K(v,a)-v),2*(b-a)/((a-v)*D(v,b,1)))

# Five_close, including the squared spread bound after scaling by y.
eq(1-(r*r-s*s)/u,
    (8*t*(1-u*u)*(1-t*u*u)**2+t**4*u**4*(1-u*u)**2)/(D(u,1,t)*D(-u,1,t))**2)
eq(diff(P(v,y,t),y)/(2*y),-v*(2-t*(y*y+v*v))/(8*y**3))
eq(diff(K(v,y,t),y)/(2*y),(1-t*v*v)/(y*D(v,y,t)**2))
eq(diff(H(v*v,y,t),y)/(2*y),4*(1-t*v*v)**3/((2-t*v*v)**2-t*t*y*y*v*v)**2)
W=(h+v)*D(v,h,t)
k=K(v,h,t)
phi=W*(e-k)**2/(4*e)
eq(diff(phi,e)/(2*e),W*(1-k*k/e**2)/(8*e))
eq(diff(phi,v),diff(W,v)*(e-k)**2/(4*e)-W*diff(k,v)*(1-k/e)/2)

# Inner mixed curvature. Upper correction by AM-GM.
f=1+u*u+(1-p)*(e-s)**2/e
eq(diff(f,u,2)/2,1-(e-s)*(1-3*t*u*(e+s)/2)/(2*e)
   +(1-u)*(2-t*(1+2*u-u*u))**2/(4*D(-u,1,t)**3*e))
eq((u-(1-z)*v)**2-z*(u*u-(1-z)*v*v),(1-z)*(u-v)**2)
# Two independent forms of both varying-ability secants.
eq((K(v,b,t)-K(u,a,t))*D(v,b,t),
   (1-t*v*K(u,a,t))*(b-a)+(1-t*(a-u-v)*K(u,a,t))*(v-u))
eq(4*a*(P(v,b,t)-P(u,a,t)),
   (2+t*(a*a-u*u-u*v-v*v))*(v-u)+v*(t*a-(2-t*v*v)/b)*(b-a))
eq((K(v,b,t)-K(u,a,t))*(D(v,b,t)+D(u,a,t))/2,
   (v-u)+(b-a)-t*(K(v,b,t)+K(u,a,t))/4*
   ((a+b-2*u-2*v)*(v-u)+(u+v)*(b-a)))
eq(8*(P(v,b,t)-P(u,a,t)),
   (t+(2-t*(u*u+u*v+v*v))/(a*b))*(a+b)*(v-u)+
   (t*(u+v)-(u*(2-t*u*u)+v*(2-t*v*v))/(a*b))*(b-a))
def den(X,h):return (2-t*X)**2-t*t*h*h*X
eq((H(b,1,t)-H(a,1,t))/(b-a),
   (12-4*t+t*t-(8+t)*t*(a+b)+(5+4*t)*t*t*a*b)/(den(a,1)*den(b,1)))
eq((H(u,a,t)-H(u,z,t))/(a-z),4*(1-t*u)**3*(a+z)/(den(u,a)*den(u,z)))
eq(-diff((e-h)**2/e,e)+v*diff((e-h)**2/e,h),(1-h/e)**2-2*(1+v)*(1-h/e))


# The conditional C>=2 exchange used after the ten-opening theorem.
C,Z=symbols("C Z")
D0=D(-u,C,t)
k=K(-u,C,t)
n=t*(C+2*u)*k
j=D0*(3*k-e)-t*(C+2*u)*(C-u)*(e+k)
g=(C-u)*D0*(e-k)**2/(4*e)
eq(diff(g,u),(e-k)*j/(4*e))
eq(diff(g,e)/(2*e),D0**2*(k/e)*(1-(k/e)**2)/8)
eq(diff(j,u),-3+2*t*(C+2*u)*e+n*(2-n)-2*t*(C-u)*(e+k))
J=cancel((2*D0*j/C).subs({e:C/2,u:C*x,t:Z/C**2}))
eq(diff(J,Z,2)/2,x*(1+x)*(1-3*x*x))
eq(diff(J,Z).subs(Z,1),-2*(x-1)*(x+2)*(3*x*x-x-1))
eq(J.subs(Z,1),(1-x)**2*(4-7*x-3*x*x))
eq(r+s,1/(1-t*t*u*u*(1-u*u)/(4*(1-t*u*u))))
q0=F(9,16)
assert (q0*(1-q0*q0)/2+F(1,5000))**2>F(1,27)
assert (4-F(7,8)**2)*(1+F(9,16)**2)>4
assert F(7,64)+F(5,48)+F(9,4096)<F(216,1000)<F(1,4)-F(3,128)
assert (F(3,4)**4+2*F(3,4)**2+21)/128+F(1,5000)<F(45,256)
def cubic(u):return u*(2-u)*(4-u)/16
eq(sum(i*cubic(i) for i in ((1+u)/2,(1-u)/2)),(u**4+2*u*u+21)/128)

def likelihood(seq,stop=None,quota=4,active=None):
    # Integrate the two affine densities over the exact integer cut, starting
    # with masses 1,1. Cancel a common factor before each branching.
    if stop is None:stop=len(seq)
    def rec(i,a,b,y):
        if y==quota:return a
        if i-y==quota:return b
        if i==stop:return max(a,b)
        g=gcd(a,b)
        a,b=a//g,b//g
        n,r=seq[i].numerator,seq[i].denominator
        den,cut=n*(a+b),r*(b-a)
        if abs(cut)>=den:
            return g*rec(i+1,a,b,y+(cut<0))
        if active is not None:active.add(i)
        total=4*r*den*den
        p=(den-cut)*(2*r*den+n*(den+cut))
        q=(den-cut)*(2*r*den-n*(den+cut))
        lhs=rec(i+1,a*p,b*q,y+1)
        rhs=lhs if i==0 else rec(i+1,a*(total-p),b*(total-q),y)
        return F(g*(lhs+rhs),total)
    return rec(0,1,1,0)/2


def run(word,profile,start=0,**kw):
    return likelihood([profile[int(j)-start] for j in word],**kw)


five=[''.join(o) for o in permutations("23456")]
pool={o for o in five if o[2]=='6' or o[3]=='6'}
assert len(pool)==48
pool={o for o in pool if o[0]<max(o[1],o[3])}
assert len(pool)==40
uses={}
for word in pool:
    x,y,z,w,e=word
    if w=='6':
        case="inc" if x>y else "mid" if y>z else "last" if z<e else "keep"
    elif w>max(x,y) and e>min(x,y):case="third"
    elif y<x<w and e<y:case="pair"
    elif w<min(x,e) and x<y:case="tail"
    elif x<w<y and x<e:case="inner"
    else:case="keep"
    uses.setdefault(case,set()).add(word)
assert {k:len(v) for k,v in uses.items()}==dict(inc=12,mid=8,last=1,third=6,pair=1,
                                                 tail=3,inner=3,keep=6)
fixtures=[
    ("34562",(7,10,11,12,13),19,"24563",561305601,3404310049),
    ("24563",(2,3,4,5,6),60,"34562",22542265,222138689),
    ("23564",(5,14,15,16,17),510,"34652",23915,73411026),
    ("34652",(3,11,12,13,14),56,"34562",6453365,182266433),
    ("35642",(1,16,17,18,20),200,"24563",852316,6193008),
    ("45632",(1,249,250,254,316),948,"35642",686,13962)]
assert uses["keep"]=={row[0] for row in fixtures}
seven=[''.join(o) for o in permutations("0123456")]
for first,nums,den,second,D0,G0 in fixtures:
    A=[F(n,den) for n in nums]
    (B,j),(C,k),*_=sorted(((run(o,A,2),o) for o in five),reverse=True)
    assert (j,k)==(first,second) and five_orders(A)==((j,),B)
    G=B-max(run(o,A,2,stop=4) for o in five)
    assert D0<10**12*(B-C)<D0+1 and G0<10**12*G<G0+1
    B3=max(run(o,A,2,quota=3) for o in five)
    assert B-B3>F(5,10**10)*(F(1,2)+sum(F(3,8)/u for u in A))
    all7=[F(1,10**10),F(2,10**10)]+A
    expected={j+"01",j+"10"}
    if j=="34652":expected.update(("3465021","3465120"))
    if j in ("35642","45632"):expected={j[:4]+''.join(q) for q in permutations(j[-1]+"01")}
    seen=set()
    for o in seven:
        val=run(o,all7)
        assert val<=B
        if val==B:
            active=set()
            run(o,all7,active=active)
            assert {o[i] for i in active}==set("23456")
            seen.add(o)
    assert seen==expected
for nums,j in (((1,3,6,8,13),"34562"),((12,14,15,16,26),"24563")):
    A=[F(i,100) for i in nums]
    scores={o:run(o,A,2) for o in five}
    best=max(scores.values())
    assert [o for o in five if scores[o]==best]==[j]
    assert five_orders(A)==solve(A)==((j,),best)

# Fixed histories except rank 1. Follow both endpoints of its range together.
def profile(h):
    return [F(j,2000) for j in (1,h,59,93,97,99,187)]
orders=("3456210","3456120","2456310","2356410")
for i,o in enumerate(orders):
    low,high=profile(45),profile(50)
    live=[(0,F(0),F(0))]
    active=set()
    for k,l in enumerate(o):
        a,b=low[int(l)],high[int(l)]
        nxt=[]
        for j,L,R in live:
            if max(j,k-j)==4:continue
            if L>=b or R<=-b:
                nxt.append((j+(L>0),L,R))
            else:
                assert -a<L<=R<a
                active.add(l)
                nxt.extend(((j+1,K(L,a),K(R,b)),(j,-K(-L,b),-K(-R,a))))
        live=nxt
    assert active==set("23456" if i<2 else "123456")
for h,g1,g2 in ((45,-1867,-15954),(50,9283,-3449)):
    b,c,d,f=[run(o,profile(h)) for o in orders]
    assert b==c and g1<10**9*(d-b)<g1+1 and g2<10**9*(f-b)<g2+1
for k in range(2):
    A=profile(F(45844102358631+k,10**12))
    assert (2*k-1)*(run(orders[2],A)-run(orders[0],A))>0
print("[PASS] five-list identities, rank partition, eight 120-order and six 5040-order scans, mixed tie")
