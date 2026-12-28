"""Independent rational comparisons and a sharpness diagnostic."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'core'))
from exact import rho, joint


def corner():
    """Evaluate the limiting history bounds at y=c=d=x=1, C=7/4, t=0."""
    one = Q(1)
    C = Q(7,4)
    cost = slope = Q(0)
    for i in (-1, 1):
        v = (one + Q(i,2))/2
        for j in (-1, 1):
            u = (1+j*v)/2
            p = v*u
            dp = i*u/4 + v*i*j/8
            for n in (-1, 1):
                k = (C-n*u)/2
                if k >= 1:
                    continue
                dk = Q(-n*i*j,16)
                if i == 1:
                    slope += j*k*(1-k)**2/2 - n*j*u*(1-k)*(1-3*k)/4
                for l in (-1, 1):
                    if i == n and l != j:
                        continue
                    z = (1+l*k)/2
                    gamma = l*dk/2
                    m = p*k*z
                    f = -(dp*k*z + p*dk*z + p*k*gamma)
                    sixth = m*(1-z*z+2*gamma*(1-z)) + f*(1-z)**2
                    h = (1+i*n*z)/2
                    L = -i*n*(z+gamma)/2
                    R = Q(1,2)-Q(3,4)*abs(gamma)
                    seventh = (m*L+f*h)*(1-h)**2 - 2*m*h*R*(1-h)
                    cost += max(0, sixth+max(0,seventh))
    assert Q(9,32) < cost < Q(9,32) + Q(3,16)*slope, (cost, slope)
    return cost, slope


def checks():
    if not __debug__:
        raise RuntimeError("enable assertions")
    cost, slope = corner()
    rng = Random(717148)
    count = over = near = threshold = larger = 0

    def test(x,y,p,C,c,d,e,at=False):
        nonlocal count,over,near,threshold,larger
        seq = (x,y,p,C,c,d,e)
        a = tuple(sorted(seq))
        assert 0<a[0] and C<1 and len(set(a))==7
        assert x<y<p and p<=2*y and e<d<c<p and x<d and 7*p<=4*C<=8*p
        old = ''.join(str(a.index(h)) for h in seq)
        new = old[5]+old[1:5]+old[0]+old[6]
        before,after = joint(a,old),joint(a,new)
        assert rho(a,old)==before<after==rho(a,new), (a,old,new)
        count += 1
        over += e>x
        near += d-x<=p/10**7
        threshold += at
        larger += d>y

    for i in range(600):
        C = rng.choice([Q(2),Q(7,4),Q(rng.randrange(176,200),100)])
        p = rng.choice([Q(1,10**5),Q(1,4),Q(999,1000)/C])
        y = p*rng.choice([Q(1,2),Q(99999,100000),Q(rng.randrange(501,999),1000)])
        c = p*rng.choice([Q(9999,10000),Q(rng.randrange(5010,9990),10000)])
        d = c*rng.choice([Q(9999999,10**7),Q(1,10**6),Q(rng.randrange(1,999),1000)])
        x = min(d,y)*rng.choice([1-Q(1,10**10),Q(1,100000),Q(rng.randrange(1,999),1000)])
        e = d*rng.choice([Q(999999,10**6),Q(rng.randrange(1,999),1000)])
        if len(set((x,y,c,d,e)))==5:
            test(x,y,p,p*C,c,d,e)

    def k(v,h):
        return (v+h)/(2+v*(h-v))

    for p in (Q(1,10**5), Q(1,4), Q(1,2)):
        C = 7*p/4
        y = 91*p/100
        x = 18*p/25
        for n in (-1, 1):
            u = k(-k(x/2,y),p)
            r = k(n*u,C)
            assert x<r<p
            c = (p+r)/2
            d = k(r,c)
            for s in (-1,0,1):
                eps = s*p/10**11
                test(x,y,p,C,r+eps,(x+r)/2,p/8,not s)
                if n > 0:
                    test(x,y,p,C,c,d+eps,x/2,not s)
    assert near and over and larger and threshold==9
    print('[PASS]',count,'exact comparisons,',over,'e>x,',larger,'d>y,',
          near,'near equality,',threshold,'copying equalities')
    print('[PASS] limiting cost',cost,'> 9/32, tangent slope',slope)


if __name__=='__main__':
    try:
        checks()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
