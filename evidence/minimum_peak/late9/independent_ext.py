"""Exact rational checks on the signed posterior and ordered last pair."""
from fractions import Fraction as F
from random import Random
import sympy as s
x,y,r,z=s.symbols("x y r z")
D=lambda x:2+r*(x-r)
Px=lambda x:(x+r)*D(x)/(4*x)
K=lambda x:(x+r)/D(x)
Q=lambda x,y:Px(x)*(y+K(x))**2/(4*y)
H=(x*x+y*y)*(2-r*r)+2*x*y*(1-r*r)-(x+y)*r*(2-r*r-x*y)-2*r*r
assert s.cancel(Q(x,y)-Q(y,x)-(x-y)*(1-r*r)**2*H/(16*x*y*D(x)*D(y)))==0
assert s.expand(H-((x*(x-r)+y*(y-r))*(2-r*r)+2*(1-r*r)*(x*y-r*r)+r*(x*y*(x+y)-2*r**3)))==0
A=(y*(2-r*r)-r)/(1-r*y)
assert s.cancel(K(A)-y)==0
E=16*z*y*D(y)/(y-r)*((z+r)**2/(4*z)-Q(y,z))
assert s.cancel(s.diff(E,z)-2*D(y)*(z*(2-r*r-y*r)-y+r))==0
assert s.expand(y*(2-r*r-y*r)-y+r-(y+r)*(1-y*r))==0
def score(v,m,a,t):
    if abs(m)>=len(a)+1:return abs(v)
    if not a:return abs(v)
    h=a[0]
    if abs(v)>=h:return score(v,m+(1 if v>0 else -1),a[1:],t)
    w=F(0)
    for e in (1,-1):
        D=2+e*t*v*(h-e*v)
        p=(h+e*v)*D/(4*h)
        w+=p*score((v+e*h)/D,m+e,a[1:],t)
    return w
rng=Random(25775)
n=0
for cap,C,start,H0 in [(128,192,0,76),(176,192,128,30),(192,192,176,16)]:
 for it in range(35):
    u=lambda b:F(rng.randrange(1,b+1),256)
    t=[F(0),F(1),u(256)][it%3]
    b,c,d,e=F(rng.randrange(start+1,cap+1),256),u(C),u(C),u(C)
    if not start:b=min(b,F(1,2))
    z=u(192)
    old=[b,c,d,F(1),e]; new=[F(1),c,d,max(b,e),min(b,e)]
    for m in (0,2,3):
       v=u(192)
       o=([z] if m==3 else [])+old
       w=([z] if m==3 else [])+new
       assert score(v,m,w,t)-score(v,m,o,t)>F(-H0 if m==0 else H0,4096)
       n+=1
    if it<3:
       a=[u(256),u(256),u(256),z]
       assert score(F(0),0,a+new,t)>score(F(0),0,a+old,t)>=score(F(0),0,a+old[:3]+[e,F(1)],t)
print("[PASS] ordered-pair identities, %d exact conditional and 9 complete signed-tree comparisons"%n)
