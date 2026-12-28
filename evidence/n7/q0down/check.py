"""Rational checks against independent conditional signal probabilities."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random
from subprocess import run
from sys import argv

from n7.five_last.witnesses import likelihood


def profiles():
    rng=Random(567)
    for roles in permutations(range(6)):
        if roles[0]<roles[1] or roles[4]<roles[5]:
            continue
        vals=sorted(rng.sample(range(33,64),6))
        M=Q(rng.randrange(1,64),64)
        yield rng.randrange(7), (*(Q(vals[j],64) for j in roles), M)
    for k in range(1,9):
        M=Q(k,9)
        x,y,c,d,e=(Q(i,64) for i in (52,49,62,59,56))
        def K(v,h):
            return (v+h)/(2+M*M*v*(h-v))
        # Fourth threshold after +--.
        w=K(K(-x/2,y),1)
        assert Q(1,2)<w<c
        yield 2,(x,y,w,c,d,e,M)
        # Near-equal opening pair, fifth threshold after ++--.
        w=Q(61,64)
        x=y+Q(1,4096)
        c=K(K(-K(x/2,y),1),w)
        assert Q(1,2)<c<e
        yield 3,(x,y,w,c,d,e,M)


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    S=1<<26
    def bounds(v,w):
        return f"{int(min(v,w)*S)} {-int(-max(v,w)*S//1)}"
    data,refs=[],[]
    for i,(axis,p) in enumerate(profiles()):
        f,a,h,c,d,e=sorted(range(6),key=p.__getitem__)
        ids=((c,d,e,h,a,f),(h,d,e,c,a,f),(h,c,e,d,a,f),(c,d,e,a,h,f))[i%4]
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
            assert v[0]>v[1]
            return old,F(rival),(F("1062345")-old)/(2*(1-v[1]/v[0]))
        left,right=scores(p),scores(q)
        rates=[(right[j]-left[j])/(r[axis]-l[axis]) for j in (0,1)]
        refs.append((left,right,rates))
    out=run(argv[1:],input="\n".join(data)+"\n",text=True,stdout=-1,check=True)
    lines=out.stdout.splitlines()
    assert len(lines)==len(refs)==196
    for i,(line,(left,right,rates)) in enumerate(zip(lines,refs)):
        low,unit,*pairs=map(int,line.split())
        assert len(pairs)==12
        assert Q(low,unit)<=min(left[2],right[2]),i
        for v in (left,right):
            for j,z in enumerate([*v[:2],*v[:2],*rates]):
                assert pairs[2*j]<=S*z<=pairs[2*j+1],(i,j)
    print("[PASS] q0down 180 words, 16 copying thresholds, 196 reversal bounds, 392 directional slopes")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        import traceback
        line=traceback.extract_tb(exc.__traceback__)[-1].lineno
        print(f"[FAIL] q0down {type(exc).__name__} at line {line}",str(exc)[:80])
        raise SystemExit(1) from None
