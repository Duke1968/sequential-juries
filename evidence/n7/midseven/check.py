"""Exact seven-voter middle exchanges, independent of verify.cpp."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho, joint


def k(v, w):
    return (w+v)/(2+v*(w-v))


def limitation():
    a = tuple(Q(n,100000) for n in (7,14,15,500,800,1000,2005))
    x,z,y = a[:3]
    assert x<y and k(x/2,y)<z<y<11*a[5]/20 and a[6]>2*a[5]
    orders = ['0216543'] + ['0126'+''.join(s) for s in permutations('345')]
    values = [joint(a,o) for o in orders]
    assert values == [rho(a,o) for o in orders]
    best = max(values[1:])
    assert [o for o,v in zip(orders[1:],values[1:]) if v==best] == ['0126543']
    assert Q(27,10**10) < values[0]-best < Q(28,10**10)


def run():
    if not __debug__:
        raise RuntimeError('enable assertions')
    limitation()
    rng = Random(717503)
    count = sorts = retained = copy3 = copy5 = 0

    def test(x,y,z,C,c,d,e):
        nonlocal count, sorts, retained, copy3, copy5
        a = tuple(sorted((x,y,z,C,c,d,e)))
        p = a[5]
        assert 0<a[0] and a[-1]<1 and len(set(a))==7
        assert 2*p<=C<=5*p/2 and 20*y>=11*p
        assert x<y and k(x/2,y)<=z<y and d>e
        split = k(-x/2,y)
        assert split<z
        cut = k(-k(split,z),C)
        suffix = (c,d,e)
        do_sort = c<d and c<=cut
        chosen = tuple(sorted(suffix,reverse=True)) if do_sort else suffix

        def score(seq):
            order = ''.join(str(a.index(w)) for w in seq)
            result = joint(a,order)
            assert result==rho(a,order),order
            return result

        before = score((x,y,z,C)+suffix)
        base = score((x,y,z,C)+chosen) if do_sort else before
        after = score((x,z,y,C)+chosen)
        assert before<=base<after, (x,y,z,C,c,d,e,'middle exchange')
        count += 1
        sorts += do_sort
        retained += c<d and not do_sort
        copy3 += z==k(x/2,y)
        copy5 += c==cut

    # Both sides of the cut on the fifth ability, including exact equality.
    for p in (Q(1,20), Q(3,8)):
        x,y = p/4,9*p/10
        for z in (k(x/2,y), 3*p/4):
            cut = k(-k(k(-x/2,y),z),2*p)
            assert 0<cut<p
            for c in (cut-p/10**7,cut,cut+p/10**7):
                for e in (p/10, (cut+p)/2):
                    test(x,y,z,2*p,c,p,e)
    for i in range(280):
        ratio = rng.choice((Q(2),Q(5,2),Q(rng.randrange(200,251),100)))
        p = rng.choice((Q(1,10000), Q(1,20), Q(999,1000)/ratio, Q(rng.randrange(1,100),100)/ratio))
        y = p*rng.choice((Q(11,20),Q(1),Q(rng.randrange(551,1000),1000)))
        x = y*rng.choice((Q(1,10000),Q(9999,10000),Q(rng.randrange(1,999),1000)))
        lower = k(x/2,y)
        z = lower+(y-lower)*rng.choice((Q(0),Q(1,10000),Q(9999,10000),Q(rng.randrange(1,999),1000)))
        if x==z:
            continue
        while True:
            triple = [p*Q(n,10000) for n in rng.sample(range(1,10000),3)]
            if y<p:
                triple[rng.randrange(3)] = p
            if len(set(triple+[x,y,z]))==6:
                break
        c = triple.pop(0)
        d,e = sorted(triple,reverse=True)
        test(x,y,z,p*ratio,c,d,e)
    assert min(sorts,retained,copy3,copy5)>0
    print('[PASS]',count,'exact middle exchanges,',sorts,'suffix sorts,',retained,
          'retained inversions,',copy3,'third and',copy5,'fifth threshold equalities, six-completion limitation')


if __name__=='__main__':
    try:
        run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
