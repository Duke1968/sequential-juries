"""Exact first–sixth comparisons by two independent rational stopped trees."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint,rho

zero,one=Q(0),Q(1)
high=Q(17,20)
lo=Q(13,8)


def bias(x,y,C,p,i=-1,j=1,e=-1):
    def step(v,b):
        assert abs(v)<b
        return (b+v)/(2+p*p*v*(b-v))
    return step(e*step(j*step(i*x/2,y),one),C)


def check():
    rng=Random(175584)
    # Domain, initial tie crossing, new tie equality, C-confirmation
    # old copy, old equality, new equality, transition, and ratio endpoint.
    counts=[[0]*8 for _ in range(2)]
    def test(x,y,C,b,c,a,p):
        group=int(b<x)
        assert 0<a<b<c<y<1 and 0<x<c and (x<b or b>=high*c)
        assert lo<=C<=Q(7,4) and 0<p<1/C and b>bias(x,y,C,p)
        seq=(x,y,one,C,b,c,a)
        row=tuple(sorted(p*v for v in seq))
        assert len(set(row))==7
        def score(s):
            order=''.join(str(row.index(seq[i]*p)) for i in s)
            val=joint(row,order)
            assert val==rho(row,order)
            return val
        delta=score((5,1,2,3,4,0,6))-score((0,1,2,3,4,5,6))
        assert delta>0,(seq,p)
        k1=bias(c,y,C,p)
        # Votes 2,3,4 are confirmation, dissent, confirmation.
        v=bias(x,y,C,p,1,-1,1)
        w=bias(c,y,C,p,1,-1,1)
        tests=(True,b<k1,b==k1,b<=v,b==v,b==w,w<b<=v,b==high*c)
        for idx,ok in enumerate(tests):
            counts[group][idx]+=ok

    # Rational ties and near-ties on dissent by C after a split.
    # In each domain b hits the new threshold while exceeding the old one.
    for x,y,c in [(Q('.30'),Q('.96'),Q('.86')),(Q('.55'),Q('.73'),Q('.59'))]:
        for p in (Q(1,10000),Q(1,20)):
            k=bias(x,y,lo,p)
            k1=bias(c,y,lo,p)
            assert k1>k
            for b in ((k1+k)/2,k1,k1+Q(1,10**10)):
                test(x,y,lo,b,c,b*Q(2,3),p)

    # C confirms at a tie. Choose b at either exact copying threshold,
    # between the two thresholds, and on the common copying side.
    for x,y,c in [(Q('.865'),Q('.99'),Q('.98')),(Q('.94'),Q('.995'),Q('.99'))]:
        for p in (Q(1,10000),Q(1,10)):
            k=bias(x,y,lo,p,1,-1,1)
            k1=bias(c,y,lo,p,1,-1,1)
            assert k1<k
            for b in (k,k1,(k1+k)/2,k1-Q(1,10**10)):
                test(x,y,lo,b,c,b*Q(7,10),p)

    # Confirmation by C on a 3-1 history also permits an active fifth vote.
    x,y,c,p=Q('.001'),Q('.999'),Q('.995'),Q('.565')
    k=bias(x,y,lo,p,-1,-1,1)
    assert k<Q('.99')
    for b in (k,Q('.99')):
        test(x,y,lo,b,c,b*Q('.999'),p)

    for group in range(2):
        for idx in range(420):
            y=Q(rng.choice([765,830,955,990,999]),1000)
            c=y*Q(rng.choice([835,970,990,999]),1000)
            beta=Q(rng.choice([850,850,880,930,990,999]),1000)
            b=c*beta
            z=Q(rng.choice([1,50,875,999]),1000)
            x=b+(c-b)*z if group else b*z
            a=b*Q(rng.choice([1,351,785,998]),1000)
            C=rng.choice([lo,Q(7,4),Q(17,10),Q(rng.randrange(1626,1749),1000)])
            p=rng.choice([Q(1,10000),Q(1,3),Q('.9999')/C])
            if b<=bias(x,y,C,p) or len(set((a,b,c,x)))<4:continue
            test(x,y,C,b,c,a,p)
            if counts[group][0]>=110:break
        assert counts[group][0]>=110 and min(counts[group])>0,counts
    n=sum(row[0] for row in counts)
    eq=sum(row[2]+row[4]+row[5] for row in counts)
    print('[PASS] first-b-close',n,'exact exchanges,',eq,'fifth-vote threshold equalities,',
          counts[1][7],'high-ratio endpoints')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        check()
    except Exception as err:
        print('[FAIL]',type(err).__name__,err)
        sys.exit(1)
