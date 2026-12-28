"""Independent symbolic checks of the local identities used by stage7."""
import sympy as sy
x,t,c,a,b=sy.symbols("x t c a b",positive=True)
bad=[]
def check(i,p):
    if sy.cancel(p)!=0:
        bad.append(i)
P=(1-x)*(2-t*x*(1+x))/4
v=(1-x)/(2-t*x*(1+x))
W=(c**2+v**2)/(2*c)
K=(1+x)**2/4+P*W
check("curvature",K.diff(x,2)-sy.Rational(1,2)-v/(2*c)-P.diff(x,2)*(W-v**2/c)-P*v.diff(x)**2/c)
check("origin",K.diff(x).subs(x,0)-(1-1/(2*c))*(4-(2+t)*(c+sy.Rational(1,2)))/8)
check("copy",K.diff(x).subs(x,1)-(1-(1-t)*c/4))
def two(h):
    D=2+t*x*(h-x)
    p=(h+x)*D/(4*h)
    r=(h+x)/D
    return p*(h-r)**2/(2*h)
check("two",two(a)-(a-x)**2*(a+x)*(1+t*a*x)**2/(8*a**2*(2+t*x*(a-x))))
q=(1+t*a*x)**2/(2+t*x*(a-x))
check("increasing",q.diff(a)-t*x*(1+t*a*x)*(3+t*x*(a-2*x))/(2+t*x*(a-x))**2)
r=(1-b*x)/(2*b-t*x*(1+b*x))
p=(1-b*x)*(2-t*x*(1/b+x))/4
check("dissent",p-b*r*(1-t*x*(1/b+x)/2)**2)
if bad:
    print("[FAIL]",*bad)
    raise SystemExit(1)
print("[PASS] six local algebraic identities")
