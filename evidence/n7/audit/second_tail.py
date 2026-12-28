"""Exact derivative, sign and likelihood checks for second_c and second_d."""
from fractions import Fraction as F
from itertools import product
from sympy import symbols, diff, cancel

if not __debug__:
    raise RuntimeError("Run without -O")

v,w,b,c,y,u,C,t,B,A,L,H,z = symbols("v w b c y u C t B A L H z")
D=lambda a,h: 2+t*a*(h-a)
K=lambda a,h: (h+a)/D(a,h)
P=lambda a,h: (h+a)*D(a,h)/(4*h)
Kv=lambda a,h: (2+t*(2*a*a-(h-a)**2))/D(a,h)**2
Kb=lambda a,h: 2*(1-t*a*a)/D(a,h)**2
Pv=lambda a,h: (2+t*(h*h-3*a*a))/(4*h)
Pb=lambda a,h: -a*(2-t*(h*h+a*a))/(4*h*h)
n=0
def eq(l,r):
    global n
    assert cancel(l-r)==0,n
    n+=1

# Negative derivatives A,L,H of incoming mass, bias and ability.
cost=lambda f: A*diff(f,B)+L*diff(f,v)+H*diff(f,b)
m=(1-v/b)/2
eq(cost(B*(b-v)**2/(4*b)),m*(A*(b-v)/2+B*(H*(1-m)-L)))
eq(cost(B*(b-v)**2/(4*b)).subs(H,1),m*(A*(b-v)/2-B*L)+B*(1-v*v/b**2)/4)
for i in (-1,1):
    eq(cost(B*P(i*v,b)),A*P(i*v,b)+B*(H*Pb(i*v,b)+i*L*Pv(i*v,b)))
    eq(cost(K(i*v,b)),H*Kb(i*v,b)+i*L*Kv(i*v,b))
    eq(-diff(P(i*v,y),y)/P(i*v,y),i*(v/y)*(2-t*(y*y+v*v))/(y*(1+i*v/y)*D(i*v,y)))
    eq(Kb(i*w*y,y),Kb(i*w,1).subs(t,t*y*y))
    eq(Pb(i*w*y,y),Pb(i*w,1).subs(t,t*y*y)/y)

W=(C-u)*D(-u,C)
k=K(-u,C)
eq(-diff(W,u),2+t*(C*C-3*u*u))
eq(-diff(k,u),Kv(-u,C))
eq(W,k*D(-u,C)**2)
eq(W*Pb(-k,c),(k/c)**2*D(-u,C)**2*(2-t*(c*c+k*k))/4)
eq(Kv(v,b),F(1,2)+(t*(3*v*v-b*b)-t*t*v*v*(b-v)**2/2)/D(v,b)**2)
eq(2*C*sum(P(i*u,C)*K(i*u,C) for i in (-1,1))-C*C,u*u)

# Moment secant and the squared gap.
R,S=K(v,y)**2,K(-v,y)**2
eq(P(v,y)*diff(R,y)/(2*y),(1-t*v*v)*R/(2*y*y))
a,h=t*v*v,t*(y*y-v*v)
V=4*(1-a)-a*h
eq((v*y-R+S)*V**2,v*y*h*(8*(1-a)**2+a*a*h))
T=P(v,y)*R+P(-v,y)*S
eq(diff(T,y)/(2*y),4*(1-a)**3/V**2)
eq((3-t)*(1-t/4)/16-t*(1+F(9,16))/32-(F(3,16)-F(4,25)*t),
   t*(F(23,12800)+t/64))

# Small-y curvature of weighted vote five.
E=c*D(-u,C)-C+u
J=k*E**2/(4*c)
kp=diff(k,u)
eq(J,W*(c-k)**2/(4*c))
eq(diff(J,u,2),k*(diff(E,u)+E*kp/k)**2/(2*c)
   +(kp+t*k*k)*E*E/(2*c*k*D(-u,C))-t*k*E)
kap=t*(1-z)/(1-t*z)
ratio=(1-t*z)/(4-kap*t*z)
eq(diff(ratio,z),t*(kap-4+(1-t*z)*z*diff(kap,z))/(4-kap*t*z)**2)

# Ballot signs relative to the current favorite, fourth dissent fixed.
paths=[]
for i,j,l in product((-1,1),repeat=3):
    lead=1-l*j*(1+i)
    assert (abs(lead)<3)==(i==-1 or j==l)
    if abs(lead)==1:
        paths.append((i,j,l))
        assert 1+i*lead==0
assert len(paths)==6
assert F(".402")/4+F(11,32)*F(15,16)-F(".402")>0
assert F(11,32)*(1-F(1,16))>0
assert 3*F(".578")**2>1
assert 2*(1-F(1,4))/(2+F(1,16))**2>F(".35")
assert F(2)/(2-F(1,2))**2<F(".89")
assert F(".35")>F(".89")*F(".75")**2/2
assert 1-F(1,4)*(2+F(7,4))>0
assert F(7,8)*F(1,2)/F(9,16)<1
assert (3+F(1,4)*F(3,4)**2)/16<F(1,5)
assert F(1,4)*F(1,2)*F(3,8)*F(9,32)==F(27,2048)
assert F(2)/(2-F(3,16))**2<F(3,4)
assert F(3,2)-F(3,8)*(2+F(1,2))>0
assert F(".035")-F(".32")/4+F(".34")*F(".30")>0

# Small-second-voter constants in second_d.
s=F(111,160)
a=F(".30")
beta=F(11,16)
assert (2-F(1,2)-3*a/8)/2==s
assert (1+F(1,4))/2==F(5,8)
assert F(3,4)*(F(1,4)+F(3,16))==F(21,64)
term=s*(1-s)**2
U=(1+F(5,8)**2+F(5,8)**4)*term
gain=lambda j:s*(1-s)*(2-F(3,4)**(j-1)*(1+s))
for j in (2,3):
    assert all(2-4*r+F(3,4)**(j-1)*(3*r*r-1)<0 for r in (s,1))
assert U<gain(3)
assert beta**2*s*s/4>F(21,64)*a*a
assert (U+3*gain(3))/4<F(".192")<F(".199")<beta/4+beta**2*s*s/4-F(21,64)*a*a
assert term<gain(2)
assert (term+gain(2))/2<F(".111")<F(".132")<beta/4-(F(21,64)-beta**2/4)*(a/s)**2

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

def values(x,y,C,c,d,e):
    p=F(1,100)
    return tuple(p*F(i) for i in (x,y,1,C,c,d,e))

def exchange(seq,j):
    new=list(seq)
    new[1],new[j]=new[j],new[1]
    assert score(new)>score(seq)
    return new

def walk(seq,pattern):
    state=(F(1,2),F(1,2))
    for h,s in zip(seq,pattern):
        a,b=state
        u,v=posterior_inc(state,h)
        state=(u,v) if s=="+" else (a-u,b-v)
        assert sum(state)>0
    return state

def magnitude(state):
    return abs(state[0]-state[1])/sum(state)

# Exact threshold at the old fifth voter and d=x.
seq=values(".20",".40",2,".8",".20",".125")
k=magnitude(walk(seq,"+++-"))
assert seq[1]<k<seq[2]
exchange(seq[:4]+(k,)+seq[5:],4)
exchange(values(".10",".25",F(23,8),F(9,16),".09",".08"),4)
exchange(values(".11",".20",2,".98",".09",".04"),4)
# At the exchanged endpoint, the sixth voter copies and seventh observes.
new=exchange(values(".20",".30",2,".89",".95",".85"),5)
a=walk(new,"+++--")
assert new[5]<magnitude(a)<new[6]
assert walk(new,"+++---")==a
exchange(values(".21",".30","2.46",".82",".9",".6"),5)
exchange(values(".20",".4",2,".39",F(9,16),".3"),5)
# Small-second proof replaces the opening, retaining all seven ranks.
for c in (s,F(".6")):
    old=values(".1",".2",2,c,".94",".08")
    order=(4,5,2,3,0,1,6) if c>=s else (1,5,2,3,0,4,6)
    assert score(tuple(old[i] for i in order))>score(old)
print(f"[PASS] second_tail, {n} identities, 6 live sign triples, analytical constants, 8 exact profiles")
