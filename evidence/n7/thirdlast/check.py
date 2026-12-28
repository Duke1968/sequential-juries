"""Independent exact diagnostics for the fixed-prefix two-suffix theorem."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'core'))
from exact import abilities, root, advance, joint, rho


def check():
    if not __debug__:
        raise RuntimeError('enable assertions')
    rng = Random(231147)
    count = active = 0

    def test(row, denominator, example=0):
        nonlocal count, active
        a = tuple(Q(j, denominator) for j in sorted(row))
        pairs = abilities(a)
        idx = ''.join(str(a.index(Q(j, denominator))) for j in row)
        x,y,z,l,m,h,d = idx
        assert l < m < h and d == '6' and a[6] >= 2*a[5]
        prefix = x+y+z+d
        first = root(pairs[int(x)])
        for i,j in enumerate(prefix[1:],2):
            first, _ = advance(first, pairs[int(j)], i)
        tied = sorted((Q(abs(n),f),Q(weight*f,g)) for n,f,weight,g,v in first
                      if v==2 and Q(abs(n),f)<a[int(h)])
        assert len(tied)<=2
        if len(tied)==2:
            assert tied[0][1] >= tied[1][1]
        results = []
        for suffix in (l+h+m, m+h+l, h+m+l):
            o = prefix+suffix
            score = rho(a,o)
            if example:
                assert joint(a,o)==score
            results.append(score)
        A,B,D = results
        L,M,H = [a[int(q)] for q in (l,m,h)]
        if tied and tied[0][0]<L:
            active += 1
            r = tied[0][0]
            lam = max(0, Q(11,10)*(H-L)/(L-r)-1)
            assert (B-A)/(M-L)+lam*(D-A)/(H-L)>0
        else:
            assert not example and D>=A
        if example==1:
            assert B>A>D and A-D>Q(1,100000)
        if example==2:
            assert D>A>B and A-B>Q(2,100000)
        count += 1

    test((2,84,43,90,91,100,200), 2000, 1)
    test((3,91,96,65,71,100,200), 2000, 2)
    for i in range(640):
        x,y,z,l,m,h = rng.sample(range(1,1000),6)
        if i%2:
            x,y,z = rng.sample(range(2,840),3)
            l,m,h = rng.sample(range(840,1001),3)
        l,m,h = sorted((l,m,h))
        d = 2*max(x,y,z,h)+rng.choice((0,0,1,50,200))
        test((x,y,z,l,m,h,d),rng.choice((d+1,2*d,10*d,10**5)))
    print('[PASS]',count,'exact profiles,',active,'active tied comparisons, two joint-likelihood witnesses')


if __name__=='__main__':
    try:
        check()
    except Exception as exc:
        print('[FAIL]', type(exc).__name__, exc)
        sys.exit(1)
