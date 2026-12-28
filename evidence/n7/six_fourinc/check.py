"""Likelihood checks independent of the interval traversals."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood
from n7.single.rule import _value

def K(v,h):
    return (v+h)/(2+v*(h-v))

def score(a):
    exact=likelihood("012345",a)[0]
    assert exact==_value(tuple(x.as_integer_ratio() for x in a),4)[0]
    return exact

def opening_moment(x,y,z):
    """Physical units. Compare independent exact branch sums to both lower bounds."""
    r,T=y/x,x*x
    def branches(v,h):
        if v>=h:
            return ((1,v),(0,Q(0)))
        def outcome(u):
            den=2+u*(h-u)
            return ((h+u)*den/(4*h),(h+u)/den)
        return outcome(v),outcome(-v)
    def H(v):
        return sum(p*u**2 for p,u in branches(v,z))
    def slope(v):
        if v>=z:
            return Q(1)
        b=v*v
        den=(2-b)**2-z*z*b
        num=(z*z-b)*(1-b)**2
        return 1-((1-b)**2+2*(z*z-b)*(1-b))/den+num*(4-2*b+z*z)/den**2
    old,new=branches(x/2,y),branches(y/2,x)
    def difference(fun):
        return (sum(p*fun(u) for p,u in new)-sum(p*fun(u) for p,u in old))/(1-r)
    (q,v),(_,f)=old
    (p,u),(_,a)=new
    assert q>=p and u>=v>=a>=f
    assert (q-p)/(1-r)==(1+1/r)*(8-T*(1+r*r))/32
    assert (u-v)/(1-r)==x*2*(8-T*(2*r*r+r+2))/((8+T*(2*r-r*r))*(8+T*(2*r-1)))
    assert (a-f)/(1-r)==x*2*(24-T*(2*r*r+7*r+2))/((8-T*r*(2+r))*(8-T*(2*r+1)))
    F=x*x*(1+r)/16*(1-T*(1+(1-T)*r*r)/4)
    assert difference(lambda b:b*b)>=F
    s,g=slope(v),slope(f)
    assert s>=g and difference(H)>=s*F-(s-g)*(1-q)*(a*a-f*f)/(1-r)

def main():
    rng=Random(645747)
    for chart in range(3):
        n=0
        for i in range(3000):
            M=Q(rng.choice([1,23,331,619,996]),997)
            c=M*Q(rng.randrange(500,1000),1000)
            z=M*rng.choice([Q(1,10**5),Q(99999,100000),Q(rng.randrange(1,1000),1000)])
            if chart==0:
                d=c*Q(rng.randrange(1,1000),1000)
                x=Q(2,3)*d*(1 if i%3==0 else Q(rng.randrange(1,1000),1000))
                y=x*Q(rng.randrange(1,1000),1000)
                assert 3*x<=2*d
            else:
                k=K(M/2,c)
                if k>=c:continue
                d=k+((c-k)*Q(rng.randrange(1,1000),1000) if i%2 else 0)
                x=2*d/3+(M-2*d/3)*(Q(rng.randrange(1,1000),1000) if i%3 else 0)
                f=Q(rng.randrange(1,500),1000)
                if chart==1:y=x*(f if i%2 else Q(1,2))
                else:y=x*rng.choice([1-f,Q(1,2),Q(999999,1000000)])
                assert k<=d<=3*x/2
            a=(x,y,z,M,c,d)
            if len(set(a))<6:continue
            old=score(a)
            if chart==2:
                opening_moment(x,y,z)
                assert 2*y>=x and score((y,x,z,M,c,d))>old,a
            else:
                if chart==1:
                    assert 2*y<=x
                    # Keep y last, in place of the zero cap used by the proof.
                    b=(y,)+tuple(sorted((x,z,M,c,d)))
                    assert old==score((x,x/3,z,M,c,d))
                else:
                    b=tuple(sorted(a))
                assert max(score(tuple(b[int(j)-1] for j in word))
                           for word in ('345621','346521','245631'))>old,a
            n+=1
            if n==90:break
        assert n==90
    # Sorting by itself can fail in the direct region.
    x,y,z,M,c,d=(Q(t,10**6) for t in (100,97,80000,100000,69909,10000))
    assert score((x,y,z,M,c,d))>score((y,x,z,M,c,d))
    print('[PASS] 270 exact decreasing openings, both knot surfaces and a failed local exchange')

if __name__=='__main__':
    try:main()
    except AssertionError as e:
        print('[FAIL] decreasing opening',e)
        sys.exit(1)
