"""Exact diagnostics of split continuations, compared with the stopped oracle."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import advance


def oracle(p,row,v):
    n,l=(p*v).as_integer_ratio()
    states=[(n,l,1,l,1)]
    value=abs(v)/2
    for i,b in enumerate(row,3):
        states,add=advance(states,(p*b).as_integer_ratio(),i)
        value+=add/p
    C=row[1]
    return 4*C*(value-C/4)


def split(p,row):
    z,C,c,d,e=row
    t=p*p
    def branch(b,v):
        D=2+t*v*(b-v)
        return (v+b)/D,(v+b)*D/(4*b)
    def M(w):
        if w>=d:return w/2
        s,q=branch(d,-w)
        return w/2+q*(s+max(0,e-s)**2/(4*e))
    def T(b,f):
        def call(w):
            if w>=b:return f(w)
            r,p=branch(b,w)
            s,q=branch(b,-w)
            return p*f(r)+q*f(s)
        return call
    V=T(c,M)
    def F(u):
        D=2-t*u*(C+u)
        k=(C-u)/D
        return u*u+(C-u)*D*(V(k)-k/2)
    return T(z,F),F


def profiles():
    r=Random(77061)
    tiny=Q(1,10**7)
    unit=Q(1)
    for j in range(144):
        C=r.choice([Q(2),2+tiny,Q(11,5),Q(5,2)])
        p=r.choice([tiny,Q(1,3),(1-tiny)/C])
        v=r.choice([Q(1,4),Q(2,5),Q(r.randint(1,399),1000)])
        z=r.choice([v,v+tiny,v-tiny,tiny,unit,unit-tiny])
        u=max(v,(z+v)/(2+p*p*v*(z-v))) if z>=v else v
        k=(C-u)/(2-p*p*u*(C+u))
        c=min(unit,r.choice([k,k+tiny,k-tiny,tiny,unit,unit-2*tiny]))
        d=min(unit,r.choice([k,k+tiny,k-tiny,unit,unit-tiny,c+tiny]))
        e=r.choice([d-tiny,d/3,d-d*tiny])
        yield p,(z,C,c,d,e),v,u


def check():
    n=0
    for p,row,v,u in profiles():
        z,C,c,d,e=row
        E,F=split(p,row)
        assert 0<e<d<=1 and 0<z<=1 and 0<c<=1 and 0<p*C<1
        assert E(v)==oracle(p,row,v)==oracle(p,row,-v),(p,row,v)
        xs=sorted(set([Q(0),Q(1,10**6),v/2,v,Q(2,5),Q(1,2),min(z,Q(1,2))]))
        ys=list(map(E,xs))
        slopes=[]
        for x,y,a,b in zip(xs,xs[1:],ys,ys[1:]):
            assert b>a and (y>Q(2,5) or b-a>=Q(5,8)*(y*y-x*x)),(row,x,y)
            slopes.append((b-a)/(y-x))
        assert slopes==sorted(slopes),(row,v)
        step=Q(1,10**8)
        if step<u<Q('.7')-step:
            # F=u^2+H, and H''>=-(1-2t).
            assert F(u+step)+F(u-step)-2*F(u)>=(1+2*p*p)*step**2,(row,u)
        n+=1
    print('[PASS]',n,'exact seven-vote split recursions, both signs, convexity and 5/8 slopes')


if __name__=='__main__':
    try:
        if not __debug__: raise RuntimeError('enable assertions')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
