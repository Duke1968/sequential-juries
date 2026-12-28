"""Symbolic diagnostics for the hand calculations in README.md."""
import sympy as s
Q=s.Rational
t,B,k,A,h,d,q,v,b,z=s.symbols('t B k A h d q v b z')
D=(2-t)**2-B*t
H=(B-t)*(1-t)**2/D
W=4*H.diff(B)
sigma=t+k*(1-t)
J=1/(1-k*t/4)
def eq(a,b):
    assert s.cancel(a-b)==0
def check():
    if not __debug__:raise RuntimeError('enable assertions')
    eq(W.subs(B,sigma),(1-t)*J**2)
    eq(W.diff(t).subs(B,sigma),-16*(2-k)*(t+2)/(4-k*t)**3)
    eq(W.diff(t,2).subs(B,sigma),-32*(-3*k**2+2*k*t**2+4*k*t-3*t**2-8*t+8)/((1-t)*(4-k*t)**4))
    eq(H.diff(t,2).subs(B,sigma),2*(k**3-4*k*t-8*k+4*t+16)/(4-k*t)**3)
    eq((-4*H.diff(t)-(1-t)-3*(B-t)/4).subs(B,sigma),k*(1-t)*(16+32*t-16*k+8*k*t-4*k*t**2-3*k**2*t**2)/(4*(4-k*t)**2))
    r=(b+v)/(2+v*(b-v))
    m=(b-v)/(2-v*(b+v))
    p=(b+v)*(2+v*(b-v))/(4*b)
    kv=(b*b-v*v)/(1-v*v)
    j=1/(1-kv*v*v/4)
    eq(r+m,b*j)
    eq(r*m,kv*j/4)
    eq((r-m)/(r+m),v*(1-kv/2)/b)
    eq(p.diff(b)/(2*b),-v*(2-b*b-v*v)/(8*b**3))
    eq(-p.diff(b)*(r*r-m*m)/(2*b),(1-v*v)*j*j/4*((r-m)/(r+m))**2)
    eq(p*(r*r).diff(b)/(2*b),(1-v*v)*r*r/(2*b*b))
    eq((1-p)*(m*m).diff(b)/(2*b),(1-v*v)*m*m/(2*b*b))
    omega=sigma*J**2-k*J/2
    l=((1-sigma/2+omega/2)*(1-t)*k/J+
       2*(omega*t-t*t-k*k*J**2/16)/((1-t)*J**2)+t*t*k*k*(1+2/J)/4)
    mb=t+k*(1-t)**2*J/4
    eq(l, ((1-t)*J**2-1+(1-sigma/2)*mb+(omega*mb-(k*J/4)**2)/2)*4/((1-t)*J**2))
    eq((24*(4-k*t)*(Q(2,3)-l)).subs(k,1-d),12*t*t-13*t+4+d*(-6*t**3+21*t**2+43*t+24)
       +d**2*(6*t**3+21*t**2-63*t+36)+d**3*(6*t**3-57*t**2+33*t)+d**4*(-6*t**3+3*t**2))
    B0=k/(1-(1-k)*q*q)
    J0=1/(1-k*q*q*B0/4)
    eq(B0*J0**2, k*(1-(1-k)*q*q)/(1-(q*(1-k/2))**2)**2)
    poly=Q(3,2)-h/2+Q(17,2)*h*h+Q(9,10)*h**3
    expr=Q(4,3)-(1-d)*((1-d*q*q)*poly/(1-h*h)**2-Q(9,2)*q*q*(1+d*q*q))
    eq(expr.subs({h:Q(1,4),q:1/(2*(1+d))})*(36000*(1+d)**4),
       78656*d**5+264304*d**4+289148*d**3+99727*d**2+26321*d+9844)
    eq((expr.subs({h:(1+d)/3,q:Q(2,3)})*90*(d-2)**2*(d+4)**2).subs(d,z+Q(1,2)),
       -80*z**6-768*z**5-3793*z**4+3945*z**3+9288*z**2-Q(1161,4)*z+Q(9477,16))
    print('[PASS] three-observation hand proof identities')
if __name__=='__main__':
    try:check()
    except Exception as e:
        print('[FAIL] three-observation identity',type(e).__name__,str(e))
        raise SystemExit(1)
