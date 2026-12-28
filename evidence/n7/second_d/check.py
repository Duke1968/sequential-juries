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


def derivative(x,y,C,c,d,e,t):
    def walk(u,a,b,seq):
        if max(a,b)>=4:
            return u/2 if a==4 else -u/2
        w=seq[0]
        if abs(u.x)==w.x:
            raise ArithmeticError('threshold')
        if abs(u.x)>w.x:
            return walk(u,a+(u.x>0),b+(u.x<0),seq[1:])
        result=0
        for i in (-1,1):
            r=i*u
            den=2+t*r*(w-r)
            result+=(w+r)*den/(4*w)*walk(i*(w+r)/den,a+(i==1),b+(i==-1),seq[1:])
        return result
    order=[Dual(y,1),Dual(1),Dual(C),Dual(c),Dual(d,-1),Dual(e)]
    return 4*C*walk(Dual(x/2),1,0,order).dx


def check():
    s=Q(111,160)
    beta=Q(11,16)
    U=(1+Q(5,8)**2+Q(5,8)**4)*s*(1-s)**2
    f=lambda n:s*(1-s)*(2-Q(3,4)**(n-1)*(1+s))
    assert (U+3*f(3))/4<Q('.192')<Q('.199')<beta/4+beta**2*s**2/4-Q(21,64)*Q('.3')**2
    assert (s*(1-s)**2+f(2))/2<Q('.111')<Q('.132')<beta/4-(Q(21,64)-beta**2/4)*(Q('.3')/s)**2
    rng=Random(651734)
    trials=high=0
    methods=[0,0,0]
    for j in range(180):
        y0=Q(rng.choice([1,100,290,300,301,500,850,980]),1000)
        C=rng.choice([Q(2),Q('2.46'),Q(rng.randrange(2000,2461),1000)])
        p=1/(C+Q(1,10000)) if j%5==0 else Q(1,rng.choice([4,10,10000]))
        d0=y0+(1-y0)*Q(rng.choice([1,500,995,999]),1000)
        c=d0*Q(rng.choice([1,740,930,997,999]),1000)
        e=c*Q(rng.choice([100,400,998,999]),1000)
        x=y0*Q(rng.choice([1,250,700,999]),1000)
        init=(x,y0,Q(1),C,c,d0,e)
        row=tuple(p*v for v in sorted(init))
        if len(set(row))<7:
            continue
        def name(order):
            return ''.join(str(row.index(p*v)) for v in order)
        if y0>=Q('.30') or d0<=s:
            alt=(x,d0,Q(1),C,c,y0,e)
            method=0
        elif c>=s:
            alt=(c,d0,Q(1),C,x,y0,e)
            method=1
        else:
            alt=(y0,d0,Q(1),C,x,c,e)
            method=2
        assert joint(row,name(alt))>joint(row,name(init)),(row,method)
        methods[method]+=1
        if y0<Q('.30') or d0<=Q(9,16):
            continue
        theta=Q(rng.choice([0,100,500,900,1000]),1000)
        y=y0+(d0-y0)*theta
        d=d0+y0-y
        try:
            actual=derivative(x,y,C,c,d,e,p*p)
        except ArithmeticError as exc:
            if str(exc)=='threshold':
                continue
            raise
        assert actual>Q('.34')*(y-d),(x,y,C,c,d,e,p)
        trials+=1
        high+=e>d
    assert min(methods)>0 and trials>=60 and high>0
    print('[PASS] scalar endpoints,',sum(methods),'exact order comparisons,',trials,
          'tree derivatives including',high,'with e>d')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
