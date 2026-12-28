"""Independent rational checks of the opening–sixth secant."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv

from n7.five_last.witnesses import likelihood


def samples():
    rng=Random(1107)
    for word in ("1256430", "1356420", "1456320"):
        for j in range(24):
            u=sorted(Q(i,256) for i in rng.sample(range(129,256),5))
            if j>=16:
                u[0]=u[1]-Q(1,2**30)
            v=[None,*u,Q(rng.randrange(1,128),128)]
            yield [v[int(i)] for i in word[:6]]
    for j in range(1,13):
        M=Q(j,13)
        def K(v,h):
            return (v+h)/(2+M*M*v*(h-v))
        x,y,z,d=map(lambda i:Q(i,128),(65,73,127,67))
        c=K(K(-K(x/2,y),z),1)
        assert d<c<z
        yield [x,y,z,M,c,d]
        c=Q(115,128)
        d=K(K(-K(K(x/2,y),z),1),c)
        assert x<d<c
        yield [x,y,z,M,c,d]


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    S=1<<26
    rows=[]
    tests=[]
    for i,r in enumerate(samples()):
        x,y,z,M,c,d=r
        def bounds(h):
            return f"{int(h*S)} {-int(-h*S//1)}"
        rows.append(f"{i} "+" ".join(map(bounds,(x,y,z,M*M,c,d))))
        assert Q(1,2)<x<d<c<z<1 and x<y<z
        for e in (x/32,x/3,2*x/3,x-Q(1,2**30)):
            a=[M*h for h in (x,y,z,1,c,d,e)]
            old=likelihood("0123456",a)[0]
            fresh=likelihood("5123406",a)[0]
            tests.append((i,4*(fresh-old)/(M*(d-x))))
    out=run(argv[1:],input="\n".join(rows)+"\n",text=True,stdout=-1,check=True)
    bounds=dict(tuple(map(int,row.split())) for row in out.stdout.splitlines())
    assert len(bounds)==len(rows)==96
    for index,value in tests:
        assert 0<bounds[index]<=S*value,index
    print("[PASS] firstlast7 six 384 exact secants, 24 constructed thresholds")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        import traceback
        line=traceback.extract_tb(exc.__traceback__)[-1].lineno
        print(f"[FAIL] firstlast7 {type(exc).__name__} at line {line}",str(exc)[:80])
        raise SystemExit(1) from None
