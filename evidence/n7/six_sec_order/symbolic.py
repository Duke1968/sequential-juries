"""Optional exact checks of the moment, slope and paired path identities."""
import sympy as s
t, X, h, z, a, T, k, u, v = s.symbols('t X h z a T k u v')
N=0

def eq(y):
 global N
 assert s.cancel(y)==0
 N+=1


def D(a,h):return 2+t*a*(h-a)
def K(a,h):return (h+a)/D(a,h)
def P(a,h):return (h+a)*D(a,h)/(4*h)
def H(X,h):return X+(h*h-X)*(1-t*X)**2/((2-t*X)**2-t*t*h*h*X)
def L(X):return 4*(1-t*X)**3/(((2-t*X)**2-t*t*X)*((2-t*X)**2-t*t*z*z*X))


eq(H(X,1)-H(X,z)-(1-z*z)*L(X))
V=1-(1-T)*(1+k)/(4-k*T)+k*(1-T)*(k-T)/(4-k*T)**2
eq(s.diff(H(X,z),X)-V.subs({T:t*X,k:t*(z*z-X)/(1-t*X)}))
eq(s.diff(V,T)*(4-k*T)**3-2*(2*T*k*(1-k)+k**3+4*k*(1-k)+8))
eq(s.diff(V,k)*(4-k*T)**3+4*(1-T)*(T+2)*(2-k))


for i in [1,-1]:
 eq((K(i*a,z)-K(i*a,1))/(1-z)+2*(1-t*a*a)/(D(i*a,1)*D(i*a,z)))
 eq((P(i*a,z)-P(i*a,1))/(1-z)-i*a*(2-t*a*a-t*z)/(4*z))
 dr=(v-u)/(1-z)
 E=(u+v)/2
 Y=(K(i*u,z)+K(i*v,1))/2
 B=(D(i*u,z)+D(i*v,1))/2
 eq((K(i*v,1)-K(i*u,z))/(1-z)-(1-Y*t*i*E+i*(1-Y*t*((1+z)/2-2*i*E))*dr)/B)
 eq(4*i*(P(i*v,1)-P(i*u,z))/(1-z)-((t+(2-t*(u*u+u*v+v*v))/z)*(1+z)/2*dr+t*E-(u*(2-t*u*u)+v*(2-t*v*v))/(2*z)))
 Y=(K(i*u,h)+K(i*v,h))/2
 B=(D(i*u,h)+D(i*v,h))/2
 eq((K(i*v,h)-K(i*u,h))/(1-z)-i*(1-Y*t*(h-i*(u+v)))*dr/B)
 eq((P(i*v,h)-P(i*u,h))/(1-z)-i*(2+t*(h*h-u*u-u*v-v*v))*dr/(4*h))


print('[PASS]',N,'symbolic identities')
