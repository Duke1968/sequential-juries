"""Independent symbolic audit of opening, four observations and early separation."""
from fractions import Fraction as F
from sympy import symbols, cancel, diff

if not __debug__:
    raise RuntimeError("Run without -O")

h,u,v,t,w,x,z,a,b,c,d = symbols("h u v t w x z a b c d")
D = lambda u,h,t=1: 2+t*u*(h-u)
P = lambda u,h,t=1: (h+u)*D(u,h,t)/(4*h)
K = lambda u,h,t=1: (h+u)/D(u,h,t)
n = 0
def eq(lhs,rhs):
    global n
    assert cancel(lhs-rhs)==0,n
    n+=1

# Use arbitrary squared scale t, physical abilities at t=1.
p,q = P(u,h,t),P(-u,h,t)
r,s = K(u,h,t),K(-u,h,t)
eq(p+q,1)
eq(p*r-q*s,u)
eq((p*r+q*s-u)/2,(h-u)**2/(4*h))
eq(diff(r,h),2*(1-t*u*u)/D(u,h,t)**2)
eq(diff(q,h),u*(2-t*(h*h+u*u))/(4*h*h))
eq(diff(r,u),(2-t*(h*h-2*h*u-u*u))/D(u,h,t)**2)
eq(diff(r,t),-r*u*(h-u)/D(u,h,t))
eq(diff(s,t),s*u*(h+u)/D(-u,h,t))
eq(r-u,(h-u)*(1-t*u*u)/D(u,h,t))
eq(h-r,(h-u)*(1+t*u*h)/D(u,h,t))
eq(h/2-s,u*(2-t*h*(h+u))/(2*D(-u,h,t)))
eq(diff(p*(a*r+c)+q*(b*s+d),u,2),(a+b+3*t*u*(d-c))/(2*h))
eq(p*(a*(r-h/2)+c)+q*(a*(s-h/2)+c),c+a*u*u/(2*h))
eq(p*r/2+q*w,u/2+q*(s/2+w))
eq((p*r).subs(u,h),h)
eq(q.subs(u,h),0)

# G=T_z T_w f0. Derivative bounds are used only on smooth open pieces.
p,q = P(u,z),P(-u,z)
r,s = K(u,z),K(-u,z)
eq(diff(p,u), (2+z*z-3*u*u)/(4*z))
eq(diff(p*r+q*s,u),u/z)
eq(r+s-z,z*u*u*(z*z-u*u)/(D(u,z)*D(-u,z)))
eq(4*z*q*(-diff(s,u)),(z-u)*(2-z*z-2*z*u+u*u)/D(-u,z))
eq(D(-u,z)-(2-z*z-2*z*u+u*u),(z-u)*(z+2*u))
eq(u/(z+u)-u/(2*z)-u*(z-u)/(4*z*(z+u)),u*(z-u)/(4*z*(z+u)))
A,C=z*z-v,1-v
V=A*C*C/(4*C-v*A)
eq(p*r*r+q*s*s-u*u,V.subs(v,u*u))
eq(diff(1/V,v),4*(A+C)/(A*A*C*C)-(1+v)/C**3)
eq(C*C/(4*C-v*A)-C/4,C*v*A/(4*(4*C-v*A)))
eq(F(1,4)-C*C/(4*C-v*A),v*(4-z*z-3*v)/(4*(4*C-v*A)))

# Opening Jensen weights. x is the weaker/stronger ratio, t the latter squared.
E,F0,D0 = 8-t*(1+x*x),8-t*x*(2+x),8-t*(2*x+1)
p,pd = P(x/2,1,t),P(F(1,2),x,t)
U,v0 = K(x/2,1,t),K(F(1,2),x,t)
m,d0 = K(-x/2,1,t),K(-F(1,2),x,t)
delta=(1-x*x)*E/(32*x)
alpha=2*(x*x+x+1)/((1+x)*E)
R=(2*x-1)*D0/((1-x*x)*E)
eq(pd-p,delta)
eq(pd*v0-p*U,delta*alpha)
eq(1-pd,delta*R)
eq(m-d0,2*(1-x)*(24-t*(2*x*x+7*x+2))/(F0*D0))
eq(m+d0,2*(1+x)/F0+2*t*(2*x-1)*(1-x*x)/(F0*D0))
J=(8-5*t)*(2*x*x-1)+t*(1-x)*(2*x**3+4*x*x-4*x-3)
eq((alpha-m)*(1+x)*E*F0,2*J)
eq((alpha/m).subs(x,1),1+(8-5*t)/(2*(8-2*t)))
eq(R*(m-d0)*2*(1+x)/F0/(m*(alpha-m)),
   (1+x)*(2*x-1)*(24-t*(2*x*x+7*x+2))/((2-x)*J))
eq((1+x)*(2*x-1)-2*(2-x)*(2*x*x-1),(1-x)*(3+2*x-4*x*x))
eq(2*(24-11*t)-6*(8-5*t),8*t)
eq(2*x**3+4*x*x-4*x-3,2*x-3+(x-1)*(2*x*x+6*x))
assert 6>2*(1+F(3,2))

# Late/early. W after dissent, equal-ability continuation and savings.
lam,beta=F(3,4),F(11,16)
Rj=lambda j,v: v*(2*(1-v)-lam**(j-1)*(1-v*v))
eq(Rj(3,v),v*(1-v)*(23-9*v)/16)
eq(diff(v*(2*(1-v)-t*(1-v*v)),v),(1-v)*(1-3*v)-(1-t)*(3*v*v-1))
eq(1-(1+v)**2/4-(1-v*v)/2,(1-v)**2/4)
eq((1-v*v)/2-(1-w*w)/2,(w-v)*(w+v)/2)
eq(4*c*P(-u,c), (c-u)*(2-u*(c+u)))
eq(2*K(-u,c)-(c-u), (c-u)*u*(c+u)/D(-u,c))
eq(v+(z*z-v)*(1-v)/4-z*z/4-beta*v,v*(F(1,4)-z*z+v)/4)
assert F(1,2)-lam**3/4<F(2,5)
assert lam*(1-lam)**2==F(3,64)
assert F(4,5)*lam*(1-lam)==F(3,20)
assert F(3,64)+F(3,40)<beta/4 and F(3,40)<beta**2/4
assert lam**2*(1-lam**2)/2>lam**4/4 and lam**4<beta**2
slack=(beta+beta**2*lam**2)/4-Rj(5,lam)+lam**4*(1-lam**2)/4
assert slack>0
assert (F(5,2)-F(1,2))/2==1
assert (F(5,2)-F(7,10))/2==F(9,10)
assert (F(5,2)-F(3,4))/2==F(7,8)
assert Rj(4,F(9,10))<beta**2/4
assert F(7,9)*F(33,32)*Rj(4,F(7,8))<beta**2/4
assert (F(23,8)-F(7,8))/2==1

# Independent likelihood integrals, with and without the fourth-vote stopping rule.
def value(seq,stop=True,p=F(1,2),q=F(1,2),yes=0):
    if not p+q:
        return F(0)
    if stop and yes==4:
        return p
    if stop and 7-len(seq)-yes==4:
        return q
    if not seq:
        assert not stop
        return max(p,q)
    h=seq[0]
    cut=max(F(-1),min(F(1),(q-p)/(h*(p+q))))
    base=(1-cut)/2
    tilt=h*(1-cut*cut)/4
    left,right=p*(base+tilt),q*(base-tilt)
    return (value(seq[1:],stop,left,right,yes+1)+
            value(seq[1:],stop,p-left,q-right,yes))

def swap(seq):
    return (seq[1],seq[0])+seq[2:]

for row,lb in [((19,1,18,2,13,12,11),461),((24,14,78,97,38,96,88),867)]:
    seq=tuple(F(i,100) for i in row)
    gap=(value(seq)-value(swap(seq)))*10**6
    assert lb<gap<lb+1
    assert value(seq[:4],False)<value(swap(seq[:4]),False)
row=tuple(F(i,100) for i in (89,91,9,52,28,34,77))
for j in (4,5,6,7):
    moved=row[:2]+row[3:j]+(row[2],)+row[j:]
    assert (value(moved)-value(row))*(1 if j==7 else -1)>0

# x=1/2 belongs to the descending copier branch. Check exact joins from both sides.
for num in (49,50,51):
    seq=(F(num,125),F(4,5),F(1,3),F(5,7))
    assert value(seq,False)>value(swap(seq),False)
    desc=swap(seq)
    assert (value(desc,False)==value(desc[:1]+desc[2:],False))==(num<=50)
for u in (F(0),F(3,8),F(3,4)):
    v=F(3,4)
    p,q=(1+u)/2,(1-u)/2
    for j in (1,2,3,4,5):
        gain=value((v,)*j,False,p,q)-p
        assert 0<=4*u*gain<=v*v*Rj(j,u/v)
print(f"[PASS] observation, {n} identities, second-position slack {slack}, likelihood and threshold checks")
