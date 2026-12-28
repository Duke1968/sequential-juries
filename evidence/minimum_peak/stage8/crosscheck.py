from fractions import Fraction as Q
from random import Random
from itertools import product
import sympy as s
x,b,t,z=s.symbols('x b t z')
K=(b+x)/(2+t*x*(b-x));L=(b-x)/(2-t*x*(b+x))
p=(b+x)*(2+t*x*(b-x))/(4*b)
w=1-t*z;r=b*b-z
U=r*w*w/(4*w-t*t*z*r)
eq=lambda y:s.cancel(y)==0
assert eq(p*K*K+(1-p)*L*L-x*x-U.subs(z,x*x))
assert eq(s.diff(U,z)-w*((t*r)**2*(1+t*z)-4*w*w-4*t*r*w)/(4*w-t*t*z*r)**2)
assert eq(s.diff(K,x)-(2-2*t*b*b+t*(b+x)**2)/(2+t*x*(b-x))**2)
assert eq(s.diff(L,x)+(2-2*t*b*b+t*(b-x)**2)/(2-t*x*(b+x))**2)
assert eq(s.diff(p,x)-(2+t*(b*b-3*x*x))/(4*b))
assert eq((K-x)*p/(1-p)-(b+x)*(1-t*x*x)/(2-t*x*(b+x)))
assert eq((b-K)*p/(1-p)-(b+x)*(1+t*b*x)/(2-t*x*(b+x)))
def score(v,m,a):
    if abs(m)>len(a):return abs(v)
    h=a[0]
    if abs(v)>=h:return score(v,m+(1 if v>0 else -1),a[1:])
    ans=0
    for i in (-1,1):
        D=2+i*T*v*(h-i*v)
        ans+=(h+i*v)*D/(4*h)*score((v+i*h)/D,m+i,a[1:])
    return ans
rng=Random(18423)
q=lambda a,b:Q(rng.randint(a,b),256)
n=0
for i in range(450):
    b=q(1,255);c=q(1,255)
    if i%3==0:b=q(1,96)
    elif i%3==1:c=q(1,96)
    else:
        h=rng.choice((112,128,144,160,176,192))
        b=q(h+(16 if h<192 else 32),256);c=q(1,h)
    T=rng.choice((Q(0),Q(1),q(1,255)))
    e=q(1,255)
    v=rng.choice((q(1,192),min(b,Q(3,4)),min(c,Q(3,4))))
    a,d=sorted((b,c))
    for m in (-3,-1,1,3):
        older=score(v,m,[b,c,Q(1),e])
        newer=score(v,m,[d,Q(1),max(a,e),min(a,e)])
        assert newer>=older
        n+=1
print('[PASS] seven identities and %d exact conditional comparisons'%n)
