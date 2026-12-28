"""Check conditional margins with exact joint masses and signal integrals."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
import sys


def exact(M, a, m, voters):
    # The current favorite is positive. The lead m follows two votes.
    def recurse(i, margin, pos, neg):
        if i+2+abs(margin)>=8:
            return pos if margin>0 else neg
        h = M*voters[i]
        tau = (neg-pos)/((neg+pos)*h)
        if tau<=-1:
            return recurse(i+1,margin+1,pos,neg)
        if tau>=1:
            return recurse(i+1,margin-1,pos,neg)
        s = (1-tau)/2
        u = h*(1-tau*tau)/4
        p,q = pos*(s+u),neg*(s-u)
        return (recurse(i+1,margin+1,p,q)
                +recurse(i+1,margin-1,pos-p,neg-q))
    return recurse(0,m,(1+M*a)/2,(1-M*a)/2)


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    S = 1 << 24
    rng = Random(1365420)
    probes, expected = [], []
    switches = increasing = 0
    for i in range(480):
        m = 2*(i%2)
        M = (Q(1,100),Q(3,5),Q(999,1000))[i%3]
        t = M*M
        a = Q(rng.randrange(251,625) if m else rng.randrange(1,500),1000)
        w = Q(rng.randrange(813,1000),1000)
        if i%7==0:
            w = 1-Q(1,100000)
        if i%7==1:
            w = Q(13,16)
        c,d = [Q(j,1000) for j in rng.sample(range(501,1000),2)]
        e = Q(rng.randrange(1,501),1000)
        def K(v,h):
            return (h+v)/(2+t*v*(h-v))
        # Threshold on a live fourth confirmation.
        if i%5==0:
            r = K(K(-a,w),1)
            c = r
            switches += 1
        if i%5==1:
            r = K(-K(a,1),w)
            if r<c:
                v = K(r,c)
                if v>Q(1,2):
                    d = v
                    switches += 1
        old = exact(M,a,m,(1,w,c,d,e))
        new = exact(M,a,m,(w,1,c,d,e))
        increasing += c<d
        assert new>old
        expected.append(4*(new-old)/(M*(1-w)))
        probes.append(" ".join(str(j) for j in (m,*(int(S*v) for v in (a,w,c,d,t)))))
    proc = run([sys.argv[1]],input="\n".join(probes)+"\n",
               capture_output=True,text=True,check=True)
    results = [Q(v)/S for v in proc.stdout.splitlines()]
    assert len(results)==len(expected)
    assert all(r<=e for r,e in zip(results,expected))
    print(f"[PASS] q2 upper, {len(results)} conditional secants, "
          f"{switches} copying thresholds, {increasing} increasing pairs")


if __name__=="__main__":
    main()

