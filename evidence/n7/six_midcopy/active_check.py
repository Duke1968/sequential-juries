"""Rational branch and score checks for the active third-voter exchange."""
from fractions import Fraction as Q
from random import Random
from check import score

def opening(j,r,T):
    delta=1-r
    def D(v,h):
        return 2+T*v*(h-v)
    def K(v,h):
        return (h+v)/D(v,h)
    def P(v,h):
        return (h+v)*D(v,h)/(4*h)
    old=new=0
    assert (P(j,1)-P(j,r))/delta==-j*(2-T*(r+j*j))/(4*r)
    for e in (-1,1):
        V,U=K(e*j,1),K(e*j,r)
        du=-2*(1-T*j*j)/(D(e*j,1)*D(e*j,r))
        assert du==(U-V)/delta
        dq=(du*(2+T*(1-V**2-V*U-U**2))-V/r*(2-T*(r+V*V)))/4
        assert dq==(P(U,1)-P(V,r))/delta
        for i in (-1,1):
            a,b=K(i*V,r),K(i*U,1)
            dD=T*(i*(V+U+(1+r)*du)/2-(V+U)*du)
            dv=(2+2*i*du-(a+b)*dD)/(D(i*V,r)+D(i*U,1))
            assert dv==(b-a)/delta
            old+=P(e*j,1)*P(i*V,r)*a**2
            new+=P(e*j,r)*P(i*U,1)*b**2
    assert 16*(new-old)/(1-r*r)>=1-T*(2-T+(10-4*T)*j*j)/4

def check():
    rng=Random(754161)
    n=hi=0
    for i in range(240):
        M=Q(rng.choice((1,107,529,974,996)),997)
        y=M*Q(rng.choice((2,79,901,999,rng.randrange(1,999))),1000)
        j=Q(rng.randrange(1,999),2000)
        T=y*y
        U=(1+j)/(2+T*j*(1-j))
        r=(U,U+(1-U)*Q(rng.randrange(1,999),1000),1-Q(1,10**8))[i%3]
        c=M*Q(rng.randrange(1,999),1000)
        d=c*Q(rng.randrange(1,999),1000)
        x,z=2*j*y,r*y
        if len({x,y,z,M,c,d})<6:
            continue
        opening(j,r,T)
        assert score((x,z,y,M,c,d))>score((x,y,z,M,c,d))
        n+=1
        hi+=d>z
    assert n>=235 and hi>=40 and n-hi>=40
    print(f"[PASS] {n} exact active profiles including {hi} with d>z")

if __name__=="__main__":
    check()
