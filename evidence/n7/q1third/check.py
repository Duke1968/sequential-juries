"""Check full scores and directional slopes using direct conditional likelihoods."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random
from subprocess import run
from sys import argv

from n7.five_last.witnesses import likelihood


def profiles():
    rng=Random(178)
    for roles in permutations(range(5)):
        if roles[3]<roles[4]:
            continue
        while True:
            vals=sorted(rng.sample(range(33,64),5))
            if vals[-1]*3>128:
                break
        y,w,c,d,e=(Q(vals[j],64) for j in roles)
        x=Q(rng.randrange(1,32),64)
        M=Q(rng.randrange(1,64),64)
        yield rng.randrange(7), (x,y,w,c,d,e,M)
    for k in range(1,9):
        M=Q(k,9)
        x,y,c,d,e=(Q(i,64) for i in (25,51,62,59,56))
        def K(v,h):
            return (v+h)/(2+M*M*v*(h-v))
        # Fourth equality after +--, with c>w.
        w=K(K(-x/2,y),1)
        assert Q(1,2)<w<c
        yield 2,(x,y,w,c,d,e,M)
        # Fifth equality after ++--, with d>e>c.
        w=Q(61,64)
        c=K(K(-K(x/2,y),1),w)
        assert Q(1,2)<c<e
        yield 3,(x,y,w,c,d,e,M)
        # The fourth approaches the strongest while the five other
        # abilities approach their common half-ability boundary.
        yield 2,(Q(511,1024),Q(516,1024),Q(1023,1024),
                 Q(515,1024),Q(514,1024),Q(513,1024),M)


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    S=1<<26
    def bounds(v,w):
        return f"{int(min(v,w)*S)} {-int(-max(v,w)*S//1)}"
    data,refs=[],[]
    for i,(axis,p) in enumerate(profiles()):
        a,h,c,d,e=sorted(range(1,6),key=p.__getitem__)
        ids=((c,d,e,h,a,0),(h,d,e,c,a,0),(h,c,e,d,a,0),(c,d,e,a,h,0))[i%4]
        q=list(p)
        q[axis]+=Q(1,2048)
        def coords(v):
            return (*v[:6],v[6]**2)
        l,r=coords(p),coords(q)
        row=" ".join(bounds(u,v) for u,v in zip(l,r))
        data.append(f"{axis} {row} "+" ".join(map(str,ids)))
        def scores(v):
            M=v[6]
            aa=[M*u for u in v[:6]]+[M]
            rival="".join(map(str,ids[:3]+(6,)+ids[3:]))
            def F(order):
                return 4*(likelihood(order,aa)[0]-Q(1,2))/M
            old=F("0162345")
            sec=(F("0126345")-old)/(1-v[2]) if v[2]>=Q(7,8) else None
            return old,F(rival),sec
        left,right=scores(p),scores(q)
        rates=[(right[j]-left[j])/(r[axis]-l[axis]) for j in (0,1)]
        refs.append((left,right,rates))
    out=run(argv[1:],input="\n".join(data)+"\n",text=True,stdout=-1,check=True)
    lines=out.stdout.splitlines()
    assert len(lines)==len(refs)==84
    rotations=wins=0
    for i,(line,(left,right,rates)) in enumerate(zip(lines,refs)):
        bound,*pairs=map(int,line.split())
        assert len(pairs)==12
        if left[2] is not None:
            assert Q(bound,S)<=min(left[2],right[2])
            rotations+=1
            wins+=bound>0
        for v in (left,right):
            for j,z in enumerate([*v[:2],*v[:2],*rates]):
                assert pairs[2*j]<=S*z<=pairs[2*j+1],(i,j)
    assert wins>=8
    print(f"[PASS] q1third 60 orders, 16 copying thresholds, 168 directional slopes, {rotations} swaps")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        import traceback
        line=traceback.extract_tb(exc.__traceback__)[-1].lineno
        print(f"[FAIL] q1third {type(exc).__name__} at line {line}",str(exc)[:80])
        raise SystemExit(1) from None
