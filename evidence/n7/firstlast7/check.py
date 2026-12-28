"""Independent exact likelihoods for the first–last comparison."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv

from n7.five_last.witnesses import likelihood


def profiles():
    rng=Random(116)
    words=("0156342","0156432","0256341","0256431",
           "0356241","0356421","0456231","0456321",
           "0146532","0246531","0346521")
    for word in words:
        for j in range(10):
            v=sorted(Q(i,128) for i in rng.sample(range(65,128),6))
            if j>=7 and word[6]=="1":
                v[0]=v[1]-Q(1,4096)
            v.append(Q(rng.randrange(1,64),64))
            yield j%7, [v[int(i)] for i in word]
    for k in range(1,9):
        M=Q(k,9)
        x,y,z,d,e=(Q(i,64) for i in (34,39,62,52,35))
        def K(v,h):
            return (v+h)/(2+M*M*v*(h-v))
        c=K(K(-K(x/2,y),z),1)
        assert e<c<z
        yield 4,[x,y,z,M,c,d,e]


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    S=1<<26
    def bounds(v,w):
        return f"{int(min(v,w)*S)} {-int(-max(v,w)*S//1)}"
    data,refs=[],[]
    for i,(axis,p) in enumerate(profiles()):
        side=int(p[2]<p[4])
        a,b,c,d,e=sorted((1,2,4,5,6),key=p.__getitem__)
        ids=((c,d,e,3,b,a,0),(b,d,e,3,c,a,0),(b,c,e,3,d,a,0),(c,d,e,3,a,b,0))[i%(4-side)]
        q=list(p)
        q[axis]+=Q(1,16384)
        def coords(v):
            return (*v[:3],v[3]**2,*v[4:])
        l,r=coords(p),coords(q)
        row=" ".join(bounds(u,v) for u,v in zip(l,r))
        data.append(f"{side} {axis} {row} "+" ".join(map(str,ids)))
        def scores(v):
            M=v[3]
            aa=[M*(u if j!=3 else 1) for j,u in enumerate(v)]
            def F(order):
                return 4*(likelihood(order,aa)[0]-Q(1,2))/M
            old=F("0123456")
            assert v[6]>v[0]
            return old,F("".join(map(str,ids))),(F("6123450")-old)/(v[6]-v[0])
        left,right=scores(p),scores(q)
        rates=[(right[j]-left[j])/(r[axis]-l[axis]) for j in (0,1)]
        refs.append((left,right,rates))
    out=run(argv[1:],input="\n".join(data)+"\n",text=True,stdout=-1,check=True)
    lines=out.stdout.splitlines()
    assert len(lines)==len(refs)==118
    for i,(line,(left,right,rates)) in enumerate(zip(lines,refs)):
        low,*pairs=map(int,line.split())
        assert len(pairs)==12 and Q(low,S)<=min(left[2],right[2]),i
        for v in (left,right):
            for j,z in enumerate([*v[:2],*v[:2],*rates]):
                assert pairs[2*j]<=S*z<=pairs[2*j+1],(i,j)
    print("[PASS] firstlast7 118 exchange bounds, 236 directional slopes, 8 fifth thresholds")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        import traceback
        line=traceback.extract_tb(exc.__traceback__)[-1].lineno
        print(f"[FAIL] firstlast7 {type(exc).__name__} at line {line}",str(exc)[:80])
        raise SystemExit(1) from None
