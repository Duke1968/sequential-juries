"""Check the two active-case identities of n7/core/order.md."""
import sympy as s
x,y,z,r,u=s.symbols("x y z r u")
def D(a):
    return 2+r*(a-r)

def Q(a,b):
    return (a+r)*D(a)*(b+(a+r)/D(a))**2/(16*a*b)

p=(x*x+y*y)*(2-r*r)+2*x*y*(1-r*r)-(x+y)*r*(2-r*r-x*y)-2*r*r
R=16*x*y*D(x)*D(y)*(Q(x,y)-Q(y,x))/((x-y)*(1-r*r)**2)
q=(x*(x-u)+y*(y-u))*(2-u*u)+2*(1-u*u)*(x*y-u*u)+u*(x*y*(x+y)-2*u**3)
switch=(y*(2-r*r)-r)/(1-r*y)
F=16*z*y*D(y)/(y-r)*((z+r)**2/(4*z)-Q(y,z))
checks=[R-p,p.subs(r,u)-q,(switch+r)/D(switch)-y,
        s.diff(F,z)-2*D(y)*(z*(2-r*r-y*r)-y+r)]
for i,expression in enumerate(checks):
    if s.cancel(expression)!=0:
        print("[FAIL] symbolic identity",i)
        raise SystemExit(1)
print("[PASS] last-pair identities",len(checks))
