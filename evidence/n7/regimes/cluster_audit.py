"""Exact point checks of cluster.py via state-weight recursion in a fixed orientation.

Weights M and N are the probability of a public history and the difference
of its two joint state masses divided by the common physical scale c.
No division by c is needed, so the test includes the limit t=c^2=0.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cluster import I, Jet, S, enclose


class D:
    """A + B e + C f + E e f with e^2 = f^2 = 0."""
    __slots__ = ('a','b','c','e')
    def __init__(self,a,b=0,c=0,e=0):
        self.a,self.b,self.c,self.e = Q(a),Q(b),Q(c),Q(e)
    def __add__(self,y):
        return D(self.a+y.a,self.b+y.b,self.c+y.c,self.e+y.e)
    def __sub__(self,y):
        return D(self.a-y.a,self.b-y.b,self.c-y.c,self.e-y.e)
    def __mul__(self,y):
        return D(self.a*y.a,self.a*y.b+self.b*y.a,self.a*y.c+self.c*y.a,
                 self.a*y.e+self.b*y.c+self.c*y.b+self.e*y.a)
    def inv(self):
        v=1/self.a
        return D(v,-self.b*v**2,-self.c*v**2,
                 2*self.b*self.c*v**3-self.e*v**2)


def independent(bs,t,j):
    voters=[D(x,int(i==j)) for i,x in enumerate(bs)]
    scale=D(t,0,1)
    half,quarter=D(Q(1,2)),D(Q(1,4))
    def visit(i,yes,M,N):
        if yes==4:return N*half
        if i-yes==4:return D(0)-N*half
        h=voters[i]
        v=N*M.inv()
        assert M.a>0 and abs(v.a)<h.a
        # Given the state, support for A has probability m +/- sqrt(t) l.
        ratio=v*h.inv()
        m=(D(1)+ratio)*half
        l=h*(D(1)-ratio*ratio)*quarter
        A,B=M*m+scale*N*l,N*m+M*l
        return visit(i+1,yes+1,A,B)+visit(i+1,yes,M-A,N-B)
    return visit(0,0,D(1),D(0))


def check():
    if not __debug__:raise RuntimeError('assertions required')
    cases=[
        ([Q(1)]*7,Q(0)),
        ([Q(1)]*7,Q(1)),
        ([Q(i,1500) for i in (1494,1500,1497,1498,1499,1495,1496)],Q(5,9)),
        ([Q(i,1000) for i in (1000,990,1000,990,990,1000,990)],Q(1,4)),
    ]
    for bs,t in cases:
        bounds=enclose([Jet(I.cover(b,b)) for b in bs],Jet(I.cover(t,t),I(S)))
        numbers=[independent(bs,t,j) for j in range(7)]
        for j,(y,g) in enumerate(zip(numbers,bounds)):
            assert g.v.l<=S*y.b<=g.v.h,(bs,t,j,'D')
            assert g.d.l<=S*y.e<=g.d.h,(bs,t,j,'mixed')
        assert numbers[0].e-numbers[4].e>Q(1,250) or min(bs)<Q(249,250)
        m=[y.b for y in numbers]
        assert m[3]>m[2]>m[1]>max(m[0],m[4])>=min(m[0],m[4])>m[5]>m[6]
    print('[PASS] Independent exact state weights, 28 derivatives and 28 mixed derivatives including t=0,1')


if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc))
        raise SystemExit(1)
