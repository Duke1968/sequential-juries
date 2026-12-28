from sympy import symbols, cancel, factor, diff, Rational as q
u,z,x,t,y,w=symbols('u z x t y w')
D=2+u*(z-u)
E=2-u*(z+u)
r=(z+u)/D
s=(z-u)/E
P=(z+u)*D/(4*z)
Q=(z-u)*E/(4*z)
assert cancel(P*r**2+Q*s**2-u**2-(z**2-u**2)*(1-u**2)**2/(4-4*u**2-u**2*(z**2-u**2)))==0
assert cancel((r+s)-z-z*u**2*(z**2-u**2)/(D*E))==0
assert cancel((r-s)-u*(4-2*(z*z+u*u))/(D*E))==0
assert cancel(4*z*Q*(-s.diff(u))-(z-u)*(2-(z*z+2*z*u-u*u))/E)==0
A=8-t*(1+x*x)
F=8-t*x*(2+x)
G=8-t*(2*x+1)
a=2*(1+x+x*x)/((1+x)*A)
m=2*(2-x)/F
d=2*(2*x-1)/G
R=(2*x-1)*G/((1-x*x)*A)
J=(a-m)*(1+x)*A*F/2
assert cancel(J-(8-5*t)*(2*x*x-1)-t*(1-x)*(2*x**3+4*x*x-4*x-3))==0
assert cancel(m-d-2*(1-x)*(24-t*(2*x*x+7*x+2))/(F*G))==0
assert cancel(m+d-2*(1+x)/F-2*t*(2*x-1)*(1-x*x)/(F*G))==0
assert cancel((1+x)*(2*x-1)-2*(2-x)*(2*x*x-1)-(1-x)*(3+2*x-4*x*x))==0
assert cancel((a/m).subs(x,1)-1-(8-5*t)/(2*(8-2*t)))==0
print('[PASS] opening comparison identities and posterior variance')
