"""Local algebra for the separated-strongest lemma, not a premise."""
import sympy as s
from fractions import Fraction as Q
x,y,v,b,t,B=s.symbols('x y v b t B')
den=(2-t)**2-t*B
h=t+(B-t)*(1-t)**2/den
h0=sum((b+e*v)**3/(4*b*(2+e*v*(b-e*v))) for e in [1,-1])
d=(y+x/2)*(2+y*(x-y/2)/2)-(x+y/2)*(2+x*(y-x/2)/2)
checks=[h.subs({t:v*v,B:b*b})-h0,den**2*h.diff(B)-4*(1-t)**3,
 den**3*h.diff(t,2)-2*(16-8*B+B**3-(36-12*B+3*B**2)*t+(24+3*B)*t**2-(5+4*B)*t**3),
 d-(y-x)*(1-(x*x+y*y)/4-x*y/8)]
assert all(s.cancel(e)==0 for e in checks)
assert Q(3,4)-Q(5,144)>Q(71,100)
assert Q(71,100)*Q(22,100)*Q(5,9)>Q(3,40)
assert Q(1,2)-(Q(3,4))**6<Q(1,4)+Q(7,90)
assert (1-Q(73,75)**2+Q(8,9))/2<Q(71,100)**2
print('[PASS] Posterior second moment, derivatives, pair comparison and scalar margins')
