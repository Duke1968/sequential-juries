"""Independent identities and threshold metadata. Run with -B."""
import sympy as s
from fractions import Fraction as Q
from pathlib import Path
import sys
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p))
import regions
x,a,t,c=s.symbols('x a t c',positive=True)
Kp=(a+x)/(2+t*x*(a-x))
Km=(a-x)/(2-t*x*(a+x))
Pp=(a+x)*(2+t*x*(a-x))/(4*a)
Pm=(a-x)*(2-t*x*(a+x))/(4*a)
eq=lambda q: s.cancel(q)==0
assert eq(Pp+Pm-1)
assert eq(Pp*Kp+Pm*Km-(a*a+x*x)/(2*a))
assert eq(Kp-Km-2*x*(2-t*(a*a+x*x))/((2+t*x*(a-x))*(2-t*x*(a+x))))
def inv(q):return q.subs(a,1)
z=4*(1-t*x*x)-t*t*x*x*(1-x*x)
assert eq(inv(Pp*Kp**2+Pm*Km**2)-x*x-(1-x*x)*(1-t*x*x)**2/z)
assert eq(x*x+(1-x*x)*(1-t*x*x)/4-s.Rational(1,4)-x*x*(3-t)/4-t*x**4/4)
# Affine recurrence for omitted value after repeated equal ballots
f=lambda u:a-c*(a*a-u*u)/a
r1=(a+x)/2;r2=(a-x)/2
assert eq((r1*f(r1)+r2*f(r2))/a-(a-s.Rational(3,4)*c*(a*a-x*x)/a))
assert eq(f(x).subs(c,s.Rational(1,2))-(a*a+x*x)/(2*a))
# Quarter upper chord
M=Q(5,4)
def E(v):
    r=(1-v)/2
    assert 0<=r<=Q(1,4)
    return 2*r*r+r*(Q(1,4)-r)
def F(u):
    vals=[(M+u)/2,(M-u)/2]
    return u*u/2+sum(v*E(v) for v in vals)
assert F(Q(0))==Q(105,1024)
assert F(Q(1,4))==Q(132,1024)
assert Q(59,400)*Q(1,4)-Q(108,1024)<0
assert Q(1,8)+Q(59,800*16)-F(Q(1,4))==Q(9,12800)
# Parse only the displayed table, no dependence on exact script loops
rows={}
with (p/'regions.md').open() as f:
    for i,line in enumerate(f):
        if i>10:break
        if line.startswith('| $n$'):
            cols=[int(c.strip().strip('$').split('=')[-1]) for c in line.split('|')[2:-1]]
        if len(line)>1 and line[0]=='|' and line[1].isdigit():
            cells=line.split('|')
            k=(int(cells[1])-1)//2
            rows[k]=[(b,int(j)) for b,j in zip(cols,cells[2:-1],strict=True) if j.strip()]
assert rows==regions.TABLE
for k,row in rows.items():
    for B,H in row:
        m=Q(100,B);h=Q(H,100)
        assert m>=1+h and m>=3*h and h<=Q(3,4) and m-(1+h)/2>=h
print('[PASS] exact ballot moments and zero-scale recursion, quarter margin 9/12800, 30 displayed entries and side conditions')
