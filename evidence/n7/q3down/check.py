"""Independent rational checks of the two strengthened moment bounds."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
import sys

from n7.five_last.witnesses import likelihood


def k(v, h, t):
    return (h+v)/(2+t*v*(h-v))


def p(v, h, t):
    return (h+v)*(2+t*v*(h-v))/(4*h)


def residual(v, H, t, c):
    # Conditional fifth gain including hypothetical unanimity, plus
    # the two residual corrections. Use the two signs at each vote.
    alpha = (3-t*H**2+t**2*H**4/4)/4
    out = ((c/2-Q(1,16))/2-alpha)*v**2
    for z in (v, -v):
        u = k(z,H,t)
        gain = sum(p(i,1,t)*max(0,c-k(i,1,t))**2/c for i in (u,-u))
        out += p(z,H,t)*(gain+u**2)
    return out


def moment(V,h,t):
    return V+(h*h-V)*(1-t*V)**2/((2-t*V)**2-t*t*V*h*h)


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    rng = Random(1456320)
    profiles, probes = [], []
    S = 1 << 24
    eps = Q(1, 1 << 20)
    for i in range(480):
        M = (Q(1,100),Q(3,5),Q(999,1000))[i%3]
        t = M*M
        H = Q(rng.randrange(617, 1000),1000)
        y,c = [Q(j,1000) for j in rng.sample(range(501,int(1000*H)),2)]
        d = (Q(1,4),Q(1,2),Q(rng.randrange(251,500),1000))[(i//3)%3]
        x,e = [d*Q(j,1000) for j in rng.sample(range(1,1000),2)]
        if i%5 == 0:
            x = d*Q(999999,1000000)
        switch = k(k(k(x/2,y,t),H,t),1,t)
        if i%5 == 1 and Q(1,2)<switch<H and switch!=y:
            c = switch
        if i < 4:
            # Here the exchange loses but a different opening wins.
            M = Q(1000,1005)
            t = M*M
            D = (250,255,264,275)[i]
            x,y,H,c,d,e = [Q(j,1000) for j in (18,554,990,970,D,D-6)]
            switch = k(k(k(x/2,y,t),H,t),1,t)
        profiles.append((M,x,y,H,c,d,e,switch))
        probes.append(" ".join(str(int(S*v)) for v in (x/d,y,c,d,t,H)))
    proc = run([sys.argv[1]], input="\n".join(probes)+"\n", text=True,
               capture_output=True, check=True)
    out = proc.stdout.splitlines()
    assert len(out)==len(profiles)
    exchange = direct = live = equal = 0
    for idx,(row,profile) in enumerate(zip(out,profiles)):
        M,x,y,H,c,d,e,switch = profile
        test,lp,lm,ls = map(int,row.split())
        t = M*M
        for v,lower in ((k(x/2,y,t),lp),(k(-x/2,y,t),lm)):
            assert Q(lower,S)*eps <= residual(v+eps,H,t,c)-residual(v,H,t,c)
        V = (x/2)**2
        assert Q(ls,S)*eps <= moment(V+eps,y,t)-moment(V,y,t)
        a = [M*u for u in (x,y,H,1,c,d,e)]
        old,active = likelihood("0123456",a)
        live += len(active)==7
        equal += switch==c
        if idx < 4:
            assert test==2 and likelihood("5123406",a)[0] < old
        if test==1:
            assert likelihood("5123406",a)[0]>old
            exchange += 1
        elif test in (2,3):
            other = "142350" if test==2 else "412350"
            assert likelihood(other,a)[0] > likelihood("0123456",a[:6]+[a[5]])[0] >= old
            direct += 1
        else:
            assert max(likelihood(o,a)[0] for o in ("5123406","142350","412350"))>old
    n = len(out)
    print(f"[PASS] q3down {n} profiles, {3*n} slope checks, {exchange} exchanges, "
          f"{direct} direct, {n-exchange-direct} other, {equal} switches, {live} fully informative")


if __name__=="__main__":
    main()

