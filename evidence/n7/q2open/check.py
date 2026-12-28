"""Exact endpoint comparisons for q2open, including fourth-copy thresholds."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv

from n7.five_last.witnesses import likelihood


def profiles():
    rng = Random(7351)
    for axis in range(7):
        for _ in range(8):
            while True:
                x,y,w,c = (Q(i,64) for i in rng.sample(range(33,64),4))
                if x > y and max(x,w,c) > Q(2,3):
                    break
            d,e = sorted((Q(i,64) for i in rng.sample(range(1,32),2)), reverse=True)
            yield axis, (x,y,w,c,d,e,Q(rng.randrange(1,64),64))
    for k in range(1,9):
        x,y,c,M = Q(29,32),Q(21,32),Q(31,32),Q(k,9)
        def K(v,h):
            return (v+h)/(2+v*M*M*(h-v))
        # After +--, the fourth copies and the stronger fifth is still active.
        w = K(K(-x/2,y),1)
        assert Q(1,2)<w<c
        yield 2, (x,y,w,c,Q(3,8),Q(1,8),M)


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    S = 1<<26
    def bounds(v,w):
        return f"{int(min(v,w)*S)} {-int(-max(v,w)*S//1)}"
    data, refs = [], []
    for axis, p in profiles():
        a,b,f,h = sorted(range(4),key=p.__getitem__)
        ids = (b,f,h,a)
        q = list(p)
        q[axis] += Q(-1 if axis==2 else 1,2048)
        def coords(p):
            return (*p[:6], p[6]**2)
        l, r = coords(p), coords(q)
        row = " ".join(bounds(u,v) for u,v in zip(l,r))
        data.append(f"{axis} {row} "+" ".join(map(str,ids)))
        def scores(v):
            x,y,w,c,d,e,M = v
            aa = [M*u for u in (x,y,w,c,d,e,1)]
            fresh = f"{b}{f}{h}6{a}45"
            def F(order):
                return 4*(likelihood(order,aa)[0]-Q(1,2))/M
            return F("0162345"), F(fresh), F("1062345")
        left,right = scores(p), scores(q)
        swap = min((v[2]-v[0])/(2*(1-z[1]/z[0])) for v,z in ((left,p),(right,q)))
        slopes = [(right[i]-left[i])/(r[axis]-l[axis]) for i in (0,1)]
        refs.append((swap,left,right,slopes))
    out = run(argv[1:], input="\n".join(data)+"\n", text=True, stdout=-1, check=True)
    lines = out.stdout.splitlines()
    assert len(lines)==len(refs)
    for i,(line,(swap,left,right,slopes)) in enumerate(zip(lines,refs)):
        low,unit,*pairs = map(int,line.split())
        assert Q(low,unit)<=swap, i
        assert len(pairs)==12
        for v in (left,right):
            for j,z in enumerate([v[0],v[1],v[0],v[1],*slopes]):
                assert pairs[2*j]<=S*z<=pairs[2*j+1], (i,j)
    print(f"[PASS] q2open {len(lines)} exact secant boxes, {2*len(lines)} gradients, 8 fourth-copy switches")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        import traceback
        line = traceback.extract_tb(exc.__traceback__)[-1].lineno
        print(f"[FAIL] q2open {type(exc).__name__} at line {line}", str(exc)[:80])
        raise SystemExit(1) from None
