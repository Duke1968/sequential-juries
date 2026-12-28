"""Exact derivative diagnostics by dual arithmetic on the whole stopped tree."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint

class Dual:
    def __init__(self,x,dx=0):
        self.x,self.dx=Q(x),Q(dx)
    def __neg__(self):
        return Dual(-self.x,-self.dx)
    def __add__(self,b):
        b=dual(b)
        return Dual(self.x+b.x,self.dx+b.dx)
    __radd__=__add__
    def __sub__(self,b):
        return self+(-b)
    def __rsub__(self,b):
        return b+(-self)
    def __mul__(self,b):
        b=dual(b)
        return Dual(self.x*b.x,self.x*b.dx+self.dx*b.x)
    __rmul__=__mul__
    def __truediv__(self,b):
        b=dual(b)
        return Dual(self.x/b.x,(self.dx*b.x-self.x*b.dx)/(b.x*b.x))


def dual(x):
    return x if isinstance(x,Dual) else Dual(x)


def scaled(v,z,C,c,d,e,t,agree):
    # At split the second vote supported the positive side by reflection.
    def walk(u,a,b,seq):
        if max(a,b)>=4:
            return u/2 if a==4 else -u/2
        w=seq[0]
        if abs(u.x)==w.x:
            raise ArithmeticError("threshold")
        if abs(u.x)>w.x:
            return walk(u,a+(u.x>0),b+(u.x<0),seq[1:])
        val=0
        for sign in (1,-1):
            r=sign*u
            D=2+t*r*(w-r)
            val+=(w+r)*D/(4*w)*walk(sign*(w+r)/D,a+(sign==1),b+(sign==-1),seq[1:])
        return val
    scalars=(Dual(z,1),Dual(C),Dual(c),Dual(d,-1),Dual(e))
    return 4*C*walk(Dual(v),1+agree,1-agree,scalars)-C*C


def checks():
    rng=Random(771195)
    counts=[0,0]
    n=0
    for j in range(120):
        z0=rng.choice([Q('.55'),Q('.999'),Q(rng.randrange(551,999),1000)])
        C=Q(2) if j%3 else Q(5,2)
        p=1/(C+Q(1,1000)) if j%4==0 else Q(1,rng.choice([4,10,10000]))
        c=rng.choice([Q('.9999'),Q('.75'),Q(rng.randrange(1,990),1000)])
        e=c*rng.choice([Q('.99999'),Q('.5'),Q('.25')])
        a=(Q(0),Q(1,2),Q(1),Q(rng.randrange(1001),1000))[j%4]
        z=z0+(1-z0)*a
        d=1+z0-z
        for agree in (0,1):
            bound=Q(2+agree,4)*z0
            v=bound*rng.choice([Q(0),Q('.01'),Q('.5'),Q('.9999'),Q(1)])
            try:
                value=scaled(v,z,C,c,d,e,p*p,agree)
            except ArithmeticError as exc:
                if str(exc)=='threshold':continue
                raise
            assert value.dx>Q('.42')*(z-d),(v,z,C,c,d,e,p,agree)
            counts[0]+=1
            counts[1]+=e>d
        y=z0*Q(rng.randrange(800,1000),1000)
        x=y*Q(rng.randrange(1,1000),1000)
        raw=(x,y,z0,C,c,Q(1),e)
        if len(set(raw))==7:
            row=tuple(p*h for h in sorted(raw))
            old=''.join(str(row.index(p*h)) for h in raw)
            new=old[:2]+old[5]+old[3:5]+old[2]+old[6]
            assert joint(row,new)>joint(row,old), (row,new,old)
            n+=1
    assert counts[0]>=230 and counts[1]>10 and n>=100
    print('[PASS]',counts[0],'rational tree derivatives including',counts[1],
          'with e>d and',n,'exact seven-voter exchanges')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        checks()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
