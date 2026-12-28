"""Hand-bound checks and exact copying examples for late/quarter.md."""
from fractions import Fraction as F
from itertools import permutations
from sympy import symbols, cancel, diff

if not __debug__:
    raise RuntimeError("Run without -O")

x,y,v,u,T,B,C = symbols("x y v u T B C")
D = lambda v,w,t: 2+t*v*(w-v)
K = lambda v,w,t: (w+v)/D(v,w,t)
P = lambda v,w,t: (w+v)*D(v,w,t)/(4*w)
n=0

def eq(lhs,rhs):
    global n
    assert cancel(lhs-rhs)==0,n
    n+=1

# Physical score scaled by 4C/p. C is always active in fourth position.
eq(2*C*sum(P(i*u,C,T)*K(i*u,C,T) for i in (-1,1))-C*C,u*u)
eq(4*C*P(-u,C,T),K(-u,C,T)*D(-u,C,T)**2)
eq(-diff(K(-u,C,T),u),(1-T*K(-u,C,T)*(C+2*u))/D(-u,C,T))
eq(-diff(P(-u,C,T),u)/P(-u,C,T),1/(C-u)+T*(C+2*u)/D(-u,C,T))
eq(diff(K(v,y,T),y),2*(1-T*v*v)/D(v,y,T)**2)
eq(diff(K(v,y,T),v),(2+T*(2*v*v-(y-v)**2))/D(v,y,T)**2)
eq((diff(K(v,y,T),v)-F(1,2))*D(v,y,T)**2,T*(3*v*v-y*y-T*v*v*(y-v)**2/2))
eq(diff(P(v,y,T),y),v*(T*(y*y+v*v)-2)/(4*y*y))
eq(diff(P(v,y,T),v),(2+T*(y*y-3*v*v))/(4*y))
eq(P(x/2,y,T)-P(y/2,x,T),(x*x-y*y)*(8-T*(x*x+y*y))/(32*x*y))
eq(K(v,y,T)-v,(y-v)*(1-T*v*v)/D(v,y,T))
eq(diff((y-v)**2/(4*y),y),(1-v*v/y**2)/4)
eq(K(-v,1,T)-(1-v)/2,T*v*(1-v*v)/(2*D(-v,1,T)))
eq(K(-u,C,T)-(C-u)/2,T*u*(C+u)*(C-u)/(2*D(-u,C,T)))
eq((x+y)/2-K(x,y,T),T*x*(y-x)*(x+y)/(2*D(x,y,T)))

# H(B,v) in squared unit T, v denotes incoming squared normalized bias.
H=v+(B-v)*(1-T*v)**2/((2-T*v)**2-T*T*v*B)
eq(H.subs({B:y*y,v:x*x}),sum(P(i*x,y,T)*K(i*x,y,T)**2 for i in (-1,1)))
j=T*(B-v)/(1-T*v)
eq(diff(H,v,2),2*T*(j**3+16-8*j+4*T*v*(1-j))/(4-j*T*v)**3)
eq(diff(H,v).subs(v,0),1-(1+T*B-(T*B)**2/4)/4)
eq(diff(H,v).subs(v,B),1-(1-T*B)/4)
eq(diff(H,B),(1-T*v)*4/(4-j*T*v)**2)

# Exact decimal bounds, all operations rational.
q=F
t=q(".082")
l=q(".77")
w=q(7,8)
g=q(21,8)
h=q(23,8)
assert (w+2-g)/(w*(g+w))<t
assert (g-2)*g>w*w
assert 2*t*(17+4*t)/(4-t)**3<q(".048")
assert 1-(1+t)/4==q(".7295") and 1-(1-t)/4==q(".7705")
assert (1-t)/4==q(".2295") and (4-t)**2>=16*(1-t)
assert (2+t/2)/(2-t*q(3,4))**2<q(".55")
errx=q(".048")*q(".55")*q("1.25")*q(".5")*q(".275")/2
erry=q(".041")/(8*l)
assert errx<q(".0023")
assert q(".7295")**2/4>q(".133")
assert q(".7705")**2/4+q(".0023")<q(".151")
assert q(".7295")*q(".2295")-erry>q(".1607")
assert q(".7705")/4+erry<q(".1995")

# Conditional gains and weak-opening exclusion.
assert (1-t)/(2+t/4)>q(".45")
assert (1+q(".55")**2+q(".55")**4)/64<q(".0218")
assert q(1,2)/(2*(2-t*q(3,4)))<q(".2")
assert q(5,8)*g*(g-w)/4>q(".05")
assert 2-q(9,16)*3>0 and 2-q(9,16)*2<q(".91")
assert q(".91")/32<q(".031")*15/16
assert q(".133")*(w*w-l*l)>q(".0218")
for a in (0,l):
    assert q(".133")*(q(15,16)**2-a*a)>q(".0218")+q(".031")*(1-a)

# Derivative comparison for J and three opening exchanges.
assert 3*w*w-1>t*(1-w)**2/2
assert (2+2*t)/4<q(".55")
assert 2/(4*w)/((1+w)/2)<q(".64")
assert q(".64")*(1+q(".55"))-2*q(".5")**2/(1-w)<-3
assert (1-t*(h+2*w))/2>q(".31")
assert 1/(g-w)+t*(h+2*w)/(2-t*w*(h+w))<q(".80")
assert 3*q(".31")>q(".80")
assert 2*(1-t*q(3,4)**2)/(2+t/4)**2>q(".45")
assert (1+q(".5")/l)*(1+t/8)/2<q(".84")
assert w*(1-w*w)<q(".206")
assert 1/(4*l*l)<q(".422")
assert q(".0218")*q(".422")<q(".1607")-q(".151")
assert (2+t)/(4*q(".75"))/2+q(".75")/(2*q(".75")**2)<q("1.1")
assert q("1.1")*q(".0218")<(q(".2295")-q(".1995"))*2*l
assert 2*q(".133")*l-q(".84")*q(".206")>q(".031")

# Full seven-ballot integration in physical units. No posterior formula is reused.
def value(seq,p=F(1,2),q=F(1,2),yes=0):
    if yes==4 or not p+q:
        return p
    if 7-len(seq)-yes==4:
        return q
    h=seq[0]
    cut=max(F(-1),min(F(1),(q-p)/(h*(p+q))))
    base=(1-cut)/2
    tilt=h*(1-cut*cut)/4
    a,b=p*(base+tilt),q*(base-tilt)
    return value(seq[1:],a,b,yes+1)+value(seq[1:],p-a,q-b,yes)

def score(row,order):
    return value(tuple(row[int(i)] for i in order))

suffixes={"".join(s) for s in permutations("012")}
def check(row,expected):
    assert 0<row[0] and row[-1]<1 and all(x<y for x,y in zip(row,row[1:]))
    vals={s:score(row,"3456"+s) for s in suffixes}
    assert {s for s in suffixes if vals[s]==max(vals.values())}==expected

# Every row occurs. Use exact boundary ties k=b, k=a and K(k,c)=a.
for ratio in (g,h-q(1,1000)):
    p=(h-ratio)/32
    t=p*p
    x,y=1-2*p,1-p
    u=K(K(x/2,y,t),1,t)
    k=K(-u,ratio,t)
    c=(x+k)/2
    r=K(k,c,t)
    assert 0<k<r<c<x
    for a,b,expect in ((k/2,k,suffixes),(k,(k+c)/2,{"021","201","210"}),
                       (r,(r+c)/2,{"201","210"}),((r+c)/2,(r+3*c)/4,{"210"})):
        check(tuple(p*i for i in (a,b,c,x,y,1,ratio)),expect)
check(tuple(i*q(1,16) for i in (q(1,8),q(2,8),q(3,8),q(4,8),q(5,8),1,h)),suffixes)
# Uniform family on the lower side of 21/8.
for ratio in (q(5,2),g-q(1,1000)):
    p=(g-ratio)/32
    t=p*p
    x,y=1-2*p,1-p
    u=K(K(-x/2,y,t),1,t)
    assert K(-u,ratio,t)<1-5*p
# Constants for both one-sided constructions.
assert q(1,32)*(h-g)<q(1,16)
assert 4*3/(2*(2-4*q(1,16)))<4
assert 16>5+q(1,4)+5*q(1,16)
row=tuple(F(i,13111) for i in (3697,3796,3797,3798,3799,3800,9348))
assert row[-1]/row[-2]==q(123,50)
assert score(row,"3456120")-score(row,"3456210")>q(48897975958317062,2**90)
print(f"[PASS] quarter, {n} identities, strict constants, 54 suffix scores, tied thresholds, 123/50 witness")
