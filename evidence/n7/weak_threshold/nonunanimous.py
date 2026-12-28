"""Exact nonunanimous threshold checks. No assumption of four-list optimality."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint


def K(v,h):
    return (h+v)/(2+v*(h-v))


def P(v,h):
    return (h+v)*(2+v*(h-v))/(4*h)


def derivative(v,h):
    return (2-h*h+2*h*v+v*v)/(2+v*(h-v))**2


def five(u,T):
    if not T:return (1+u)/2
    h,*rest=T
    if u>=h:return five(u,rest)
    return sum(P(r,h)*five(K(r,h),rest) for r in (u,-u))


def gain(h,v):
    return max(0,h-v)**2/(4*h)


def verify():
    if not __debug__:raise RuntimeError('enable assertions')
    count=active=inactive=0
    for row in combinations((1,3,5,7,10,11),3):
        x,y,z=(Q(n,12) for n in row)
        r=K(-x/2,y)
        b=K(r,z)
        T=(x,y,z,b)
        if len(set(T))<4:continue
        assert z/2<b<K(K(x/2,y),z)
        L=derivative(0,x)*derivative(-x/2,y)*derivative(r,z)/2
        assert 0<L<=Q(1,16)
        H0=five(0,T)
        for pattern in ((1,4,7),(1,2,10**7),(1,10**5,10**6),(999998,999999,1000000)):
            low=tuple(Q(n,pattern[-1]*10**9) for n in pattern)
            a=low+tuple(sorted(T))
            e=low[-1]
            values=[]
            for w in low:
                p,q=(h for h in low[::-1] if h!=w)
                word=''.join(str(a.index(h)) for h in (w,)+T+(p,q))
                V=joint(a,word)
                H=five(w/2,T)
                assert 2048*b*(H-H0)>=9*w*w
                i=K(w/2,x)
                j=K(-i,y)
                m=K(j,z)
                assert m<b<K(K(-K(-w/2,x),y),z)
                R=P(w/2,x)*P(-i,y)*P(j,z)*P(-m,b)
                v=K(-m,b)
                if v<p:
                    active+=1
                    G=gain(p,v)+P(-v,p)*gain(q,K(-v,p))
                else:
                    inactive+=1
                    G=0
                assert V==H+R*G
                values.append(V)
            for w,V in zip(low[:2],values):
                assert 4096*b*(values[-1]-V)>8*e*(e-w)
                count+=1
    assert active and inactive
    print('[PASS]',count,'opener exchanges,',active,'active and',inactive,
          'copying sixth votes on the emerging branch')


if __name__=='__main__':
    verify()
