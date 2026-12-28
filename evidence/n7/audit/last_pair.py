"""Exact normalized identities for both last-pair continuations."""
import sympy as sp

u,T,r,d,s,t,e,w,C,F=sp.symbols('u T r d s t e w C F')
n=0

def check(a,b,label):
    global n
    if sp.cancel(a-b)!=0:
        raise SystemExit("[FAIL] "+label)
    n+=1

for i in (-1,1):
    a=1+i*u
    D=2+i*T*u*(1-i*u)
    k=a/D
    p=a*D/4
    A=p*(r-k)**2/r
    H=1+u*u+A
    z=i*a*D.diff(u)/D
    bracket=6-6*z+2*z*z+2*T*a*a/D
    check(bracket,2*(z-sp.Rational(3,2))**2+sp.Rational(3,2)+2*T*a*a/D,'positive curvature bracket')
    check(A,a*(r*D-a)**2/(4*r*D),'weighted last gain')
    check(H.diff(u,2),1-3*i*T*r*u/2+a*bracket/(4*r*D),'active curvature')
    check(k.diff(u),i*(1-T*k*(1-2*i*u))/D,'posterior slope')
    check(p.diff(u),i*(2+T*(1-3*u*u))/4,'mass slope')
    b=1-1/(2*r)
    check(H.diff(u).subs(u,0),i*((2+T)*r*b*b-(2-T)*b)/4,'origin right slope')
    if i<0:
        check(A.diff(u).subs(u,1),-r*(1-T)/2,'left derivative at copy')
        check(sp.cancel(A.subs(T,1)),(1-u)**2*(r*(2+u)-1)**2/(4*r*(2+u)),'corner')
    else:
        check(A.diff(u).subs({r:1,u:1}),0,'left derivative at copy')
        check(1-k,(1-u)*(1+T*u)/D,'confirmation slack')
    # d varies while physical inputs s,t,e remain fixed.
    P=p.subs({u:s/d,T:t*d*d})
    K=d*k.subs({u:s/d,T:t*d*d})
    den=2+i*t*s*(d-i*s)
    check(P.diff(d),-i*s*(2-t*(d*d+s*s))/(4*d*d),'mass ability slope')
    check(K.diff(d),2*(1-t*s*s)/den**2,'posterior ability slope')
    J=(1-u)**2+A
    B=1-k/r
    check(C*J+F*J.diff(u),
          (1-u)*(C*(1-u)-2*F)
          +(C*p+F*p.diff(u))*r*B**2-i*F*a*(1-T*k*(1-2*i*u))*B/2,
          'high-chart tangent')
check((1-u*u)/2-(u*(1-u)**2/2+(1+u)*(1-u*u)/4),(1-u)**3/4,'ability slack')
check((1+u)*(2-T*u*(1+u))-2*(1-T*u*u),u*(2-T*(1+u*u)),'dissent slack')
# For C,F positive, q=k. The exact optimum is bounded below without radicals.
q=sp.symbols('q')
check((C*q*w*w-F*w*(1-w))*(4*C*q+F)+F**2*(1-w),
      ((2*C*q+F)*w-F)**2+C*q*F*w**2,'tangent slack')
print(f"[PASS] {n} last-pair identities, both signs, copying joins and full-scale corner")
