from fractions import Fraction as F
from random import Random
import sympy as s
x,t,a=s.symbols('x t a',positive=True)
w=1-t*x*x
z=t*(a*a-x*x)/w
y=t*x*x
D=4-y*z
U=(a*a-x*x)*w/D
eq=lambda p: s.cancel(p)==0
raw=0
for i in (-1,1):
    d=2+i*t*x*(a-i*x)
    K=(a+i*x)/d
    p=(a+i*x)*d/(4*a)
    raw+=p*K*K
    assert eq(p*s.diff(K,x)-i*K*(2-2*t*a*a+t*(a+i*x)**2)/(4*a))
    assert eq(p*s.diff(K,a)-K*w/(2*a))
    assert eq(s.diff(p,x)-i*(2+t*(a*a-3*x*x))/(4*a))
    assert eq(s.diff(p,a)+i*x*(2-t*(a*a+x*x))/(4*a*a))
assert eq(U-raw+x*x)
assert eq(s.diff(U,a)/2-4*a*w/D**2)
assert eq(s.diff(U,x)/2+x*w*(4+z*(4-z*(1+y)))/D**2)
# Signed posterior and forward sensitivities, no quadratic centering
def visit(a,k,v,m,dv):
    if abs(m)+k>=10:
        assert v
        return abs(v), dv if v>0 else -dv
    h=a[k-4]
    dh=1 if k==4 else -1 if k==7 else 0
    if abs(v)>=h:
        return visit(a,k+1,v,m+(1 if v>0 else -1),dv)
    u=du=0
    for i in (-1,1):
        D=2+i*T*v*(h-i*v)
        dD=i*T*(dv*(h-i*v)+v*(dh-i*dv))
        p=(h+i*v)*D/(4*h)
        dp=((dh+i*dv)*D+(h+i*v)*dD)/(4*h)-p*dh/h
        nv=(v+i*h)/D
        ndv=(dv+i*dh-nv*dD)/D
        s,g=visit(a,k+1,nv,m+i,ndv)
        u+=p*s;du+=dp*s+p*g
    return u,du
rng=Random(9);count=0
for B,C,h,j in [(240,240,40,590),(248,160,48,640),(252,96,48,600)]:
    H,J=F(h,4096),F(j,4096)
    for z in range(30):
        f=lambda i:F(rng.randint(i,256),256)
        b=F(rng.randint(B,255),256)
        c=f(C);d=f(C);e=f(1)
        T=[F(0),F(1),f(1)][z%3]
        for m,maximum in ((0,192),(2,224),(-2,128),(4,240)):
            v=F(rng.randint(0,maximum),256)
            p=max(F(1,2),v)
            D=F(740 if d<=F(3,4) else 820,4096) if B==252 and v>F(1,4) else J
            threshold={0:-H,2:H,-2:-D,4:((1-p)*D+H)/p}[m]
            A=visit([b,c,d,F(1),e],4,v,m,0)[0]
            Bval=visit([F(1),c,d,b,e],4,v,m,0)[0]
            r=b+(1-b)*f(0)
            slope=visit([r,c,d,1+b-r,e],4,v,m,0)[1]
            assert slope>threshold and Bval-A>(1-b)*threshold
            count+=1
print('[PASS] 11 symbolic identities, %d rational signed derivative and secant comparisons'%count)
