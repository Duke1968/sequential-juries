"""Symbolic identities, hand constants and exact six-voter comparisons."""
import sys
from pathlib import Path
from itertools import combinations
from fractions import Fraction as Q
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'single'))
from rule import _value

def scalar():
    u,C,c,d,t,b=sp.symbols('u C c d t b')
    D=2-t*u*(C+u)
    k=(C-u)/D
    e=c*D-C+u
    J=k*e**2/(4*c)
    Jdd=k*(sp.diff(e,u)+e*sp.diff(k,u)/k)**2/(2*c)+(sp.diff(k,u)+t*k**2)*e**2/(2*c*k*D)-t*k*e
    assert sp.factor(sp.diff(J,u,2)-Jdd)==0
    m=1-Q(23,8)*t
    alpha=(Q('.171')*m*m+Q(7,8)*t*m)/2
    p=sp.Poly(((1-alpha)*(3-t)**2/32-Q('.2274')).subs(t,Q(1,4)-b),b)
    assert min(p.all_coeffs())>0
    # Normalized derivative formula for an informative sixth ballot.
    p,r,s,A,w,L,G,cAx,B,Y=sp.symbols('p r s A w L G cAx B Y')
    z=Y/B
    T=c*A*w*c*B*(1-z)**2
    change=sp.diff(T,A)*cAx/c+sp.diff(T,w)*G*L/c+sp.diff(T,Y)*r*L/c-sp.diff(T,B)/c
    cost=A*w/B*(1-z**2+2*(1-z)*r*L)-(cAx*w+A*G*L)*(1-z)**2
    assert sp.cancel(change/(c*B)+cost)==0
    a=Q(21,32)
    R=a*(c-a)**2/c+a*(c-a)*(d-(c-a)/2)**2/(2*c*d)
    assert sp.cancel(sp.diff(R,c,2)-a*(1-a*(2*d-a)**2/c**3)/(4*d))==0
    full=R+a*(c+a)*(d-(c+a)/2)**2/(2*c*d)
    assert sp.cancel(sp.diff(full,c)-a*c/(2*d))==0
    for i in (a,1):
        for j in (Q(1,2),a):
            assert j/2+(1-j/a)*(i-a)>Q('.29')*i
    for j,T in [(Q(1,2),R),(Q(1),full)]:
        assert T.subs({c:1,d:j})<Q('.145')*Q(3,4)+Q('.118')*(j*j-Q(1,4))
    print('[PASS] fifth-gain curvature, sixth-gain derivative and low-ability endpoints')

def orders():
    count=0
    for row in [(5,6,7,8,9,18),(1,2,3,4,8,16),(2,3,4,8,10,21),
                (4,7,8,11,12,29),(96,97,98,99,100,200),
                (47,48,50,51,100,200),(43,44,46,98,100,233)]:
        for den in (row[-1]+1,10**4):
            A=tuple(Q(v,den) for v in row)
            def V(o):return _value(tuple(A[i].as_integer_ratio() for i in o),4)[0]
            for i,j in combinations(range(1,5),2):
                c,d=sorted(set(range(5))-{0,i,j},reverse=True)
                T=(0,i,j,5,c,d)
                if 2*A[i]>=A[4] or A[c]<=A[i]:
                    S=(d,i,j,5,c,0)
                    margin=Q('.0002')*(A[d]**2-A[0]**2)/(4*A[5])
                    assert V(S)-V(T)>margin,(row,den,S,T)
                else:
                    S=tuple(sorted((i,j,c,d,0))[2:])+(5,1,0)
                    assert V(S)>V(T),(row,den,S,T)
                count+=1
    print('[PASS]',count,'rational first-sixth comparisons, including C=2, small scale and equality at y=1/2')
if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        scalar();orders()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
