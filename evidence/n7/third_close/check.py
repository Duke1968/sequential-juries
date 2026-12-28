"""Independent rational order comparisons for the third-place exclusion."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho,joint,scores

def profiles():
    rng=Random(130826)
    for j,C in enumerate([Q(13,8),Q(13,8)+Q(1,100000),Q(27,16),Q(7,4)]):
        for n in range(7):
            # Near equality in several ranks, copying at the second vote,
            # and widely separated pairs. All entries are normalized.
            levels=[
                [1,4,7,9998,9999],
                [91,4238,4370,9998,9999],
                [9430,9471,9910,9998,9999],
                [10,1200,2400,5000,9600],
                [100,4900,4999,5000,5001],
                sorted(rng.sample(range(1,10000),5)),
                sorted(rng.sample(range(7500,10000),5)),
            ][n]
            p=[Q(1,10000),Q(4999,5000)/C,Q(2,5)][(n+j)%3]
            yield tuple(p*Q(v,10000) for v in levels)+(p,p*C)


def check():
    n=tests=0
    for a in profiles():
        assert 0<a[0]<a[1]<a[2]<a[3]<a[4]<a[5]<a[6]<1
        assert Q(13,8)<=a[6]/a[5]<=Q(7,4)
        vals=dict(scores(a,80))
        assert len(vals)==5040
        exact={}
        def value(u):
            if u not in exact:
                exact[u]=rho(a,u)
                assert exact[u]==joint(a,u)
            return exact[u]
        competitors=[s for s in vals if s[2]=='6']
        assert len(competitors)==720
        closest=None
        for s in competitors:
            u=''.join(sorted(s[:2]+max(s[3:])))+'6'+''.join(sorted(s[3:])[-2::-1])
            options=(u,'3456210','2456310')
            q=max(options,key=vals.get)
            margin=vals[q]-vals[s]
            if margin<=35:
                assert max(value(r) for r in options)>value(s),(a,s)
            if closest is None or margin<closest[0]:
                closest=margin,q,s
            n+=1
        _,q,s=closest
        assert value(q)>value(s)
        tests+=len(exact)
    # Below the present proof domain, ADO and the inserted order can coincide
    # and lose. This example motivates including the alternative fourth order.
    a=tuple(Q(i,10**8) for i in (96,4238,4370,9998,9999,10000,16000))
    names=('3456210','3465120','2456310')
    vals=[joint(a,s) for s in names]
    assert vals==[rho(a,s) for s in names] and vals[0]<vals[1]<vals[2]
    print('[PASS] third-close',n,'third-place comparisons,',tests+3,'joint-likelihood checks')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('assertions disabled')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
