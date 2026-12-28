"""Exact agreement/split exchanges, using direct likelihoods and stopped gains."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint,rho


def run():
    rng=Random(718332)
    total=split=small=threshold=sorted_first=0
    for j in range(240):
        X=Q(rng.choice([500001,650000,880000,999999]),1000000)
        C=rng.choice([Q(13,8),Q(27,16),Q(7,4)])
        p=rng.choice([Q(1,10**5),Q(1,4),Q('.99999')/C])
        K=lambda v,w:(v+w)/(2+p*p*v*(w-v))
        Y=Q(1) if j%2 else Q(rng.choice([1,399,437,438,999]),1000)
        V=K(Y/2,X*Y)
        z=Q(1) if Y!=1 else V+(1-V)*rng.choice([Q(0),Q('.00001'),Q('.8')])
        f=K(-Y/2,Y*X)
        cut=K(-K(f,z),C)
        c=Q(rng.choice([3,750,900,998]),1000)
        d=Q(rng.choice([15,812,950,997]),1000)
        if j%3==0:c=cut
        if Y<Q(7,16):
            c=min(c,C/2)
            d=min(d,C/2-Q('.0001'))
        e=d*rng.choice([Q('.012'),Q('.55'),Q('.9999')])
        seq=(Y,Y*X,z,C,c,d,e)
        if len(set(seq))<7:continue
        row=tuple(sorted(p*a for a in seq))
        def score(r):
            name=''.join(str(row.index(p*v)) for v in r)
            val=rho(row,name)
            assert val==joint(row,name)
            return val
        suff=tuple(sorted((c,d,e),reverse=True)) if c<d and c<=cut else (c,d,e)
        old=score(seq)
        if suff!=seq[4:]:
            assert score(seq[:4]+suff)>=old
            sorted_first+=1
        assert score((Y*X,Y,z,C)+suff)>old,(seq,p)
        total+=1
        split+=z==V
        threshold+=c==cut
        small+=Y<Q(7,16)
    assert total>180 and min(split,small,threshold,sorted_first)>0
    print('[PASS] pair-close',total,'exact swaps,',split,'third-vote equalities,',threshold,
          'suffix equalities,',small,'small openings,',sorted_first,'sorted suffixes')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        run()
    except Exception as err:
        print('[FAIL]',type(err).__name__,err)
        sys.exit(1)
