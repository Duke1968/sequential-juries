"""Exact switching points in physical units when a7/a6 >= 2.46."""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from select_order import k,solve
from exact import rho

@dataclass(frozen=True)
class Root:
    """The exact number offset + sign * sqrt(square)."""
    offset: Q
    sign: int
    square: Q

    def cmp(self,value):
        """Sign of root minus a rational value."""
        u=self.offset-value
        s=(u>0)-(u<0)
        if not self.sign:return s
        if s*self.sign>=0:return self.sign
        return s*((u*u>self.square)-(u*u<self.square))

    def bracket(self,bits=120):
        scale=1<<bits
        a=isqrt((self.square.numerator*scale**2)//self.square.denominator)
        x=self.offset+self.sign*Q(a,scale)
        y=self.offset+self.sign*Q(a+1,scale)
        return min(x,y),max(x,y)


def pieces(strong):
    """Yield (left,right,A,B,D) with a1 * (ADO-alt)=A*a1^2+B*a1+D."""
    strong=tuple(map(Q,strong))
    if len(strong)!=6 or not all(x<y for x,y in zip((0,)+strong,strong+(1,))):
        raise ValueError('six increasing abilities in (0,1) required')
    b,c,X,Y,p,top=strong
    if 50*top<123*p:
        raise ValueError('ratio below proved range')
    l=k(-k(k(-X/2,Y),p),top)
    if l>=b or top>=Q('2.465197359983933847')*p:
        return
    h=k(-k(k(X/2,Y),p),top)
    z1,z=k(k(h,c),b),k(k(h,b),c)
    assert c/2<z1<z
    cuts=[c/2]+[v for v in (z1,z) if v<b]+[b]
    def f(a):return a*(rho((a,)+strong,'3456210')-rho((a,)+strong,'3456120'))
    for lo,hi in zip(cuts,cuts[1:]):
        m=(lo+hi)/2
        d=(hi-lo)/4
        a,v,u=f(m-d),f(m),f(m+d)
        A=(a+u-2*v)/(2*d*d)
        B=(u-a)/(2*d)-2*m*A
        yield lo,hi,A,B,v-m*(A*m+B)


def roots(strong):
    """Two roots delimit the open interval of ADO failure. Zero or one means none."""
    out=[]
    for lo,hi,A,B,D in pieces(strong):
        if A:
            center=-B/(2*A)
            v=center*center-D/A
            if v<0:continue
            candidates=[Root(center,sign,v) for sign in ([-1,1] if v else [0])]
        elif B:
            candidates=[Root(-D/B,0,Q(0))]
        else:
            if not D:raise ArithmeticError('unexpected zero polynomial')
            continue
        # Half-open pieces count a threshold root exactly once.
        out.extend(r for r in candidates if r.cmp(lo)>=0 and r.cmp(hi)<0)
    if len(out)>2:raise ArithmeticError('too many crossings')
    return tuple(out)

def check():
    if not __debug__:raise RuntimeError('enable assertions')
    strong=tuple(Q(x,13111) for x in (3796,3797,3798,3799,3800,9348))
    witness=Q(3697,13111)
    left,right=roots(strong)
    assert left.cmp(witness)<0<right.cmp(witness)
    ranges=[r.bracket(80) for r in (left,right)]
    for o,point in zip(('3456210','3456120','3456120','3456210'),sum(ranges,())):
        assert solve((point,)+strong)[0]==(o,)
    count=0
    for s in [strong,tuple(Q(x,5000) for x in (94,97,98,99,100,246))]:
        for lo,hi,A,B,D in pieces(s):
            for i in (1,3,5):
                point=lo+(hi-lo)*i/6
                a=(point,)+s
                assert (A*point+B)*point+D==point*(rho(a,'3456210')-rho(a,'3456120'))
                count+=1
    assert count>=9
    print('[PASS] algebraic endpoints, exact winners on both sides and',count,'interpolation checks')

if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
