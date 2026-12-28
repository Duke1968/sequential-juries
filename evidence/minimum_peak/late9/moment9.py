import sympy as s
v,t,a=s.symbols('v t a')
P=2+t*v*(a-v)
D=2-t*v*(a+v)
p=(a+v)*P/(4*a)
q=(a-v)*D/(4*a)
assert s.expand(p+q)==1
assert s.cancel(p*((a+v)/P)**2 + q*((a-v)/D)**2 - v*v - (a*a-v*v)*(1-t*v*v)**2/(P*D))==0
assert s.expand(P*D-4*(1-t*v*v)**2-t*v*v*(4-t*(3*v*v+a*a)))==0
assert (1-(s.Rational(3,4))**4)/2==s.Rational(175,512)
margin=s.Rational(31,32)/50-s.Rational(175,512*32)-s.Rational(76,4096*3)
assert margin>0
print('[PASS] second moment identity and excess',margin)

