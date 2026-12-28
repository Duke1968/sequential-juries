"""Independent rational stopped-tree and likelihood comparisons."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from second_d.check import derivative
from exact import joint,rho


def run():
    rng=Random(717657)
    count=dual=late=active=0
    def test(x,y0,C,c,d0,e,p,l):
        nonlocal count,dual,late,active
        assert x<y0<d0<1 and e<c<d0 and y0>=Q(1,2) and C*p<1 and Q(7,4)<=C<=2
        seq=(x,y0,Q(1),C,c,d0,e)
        vals=tuple(sorted(v*p for v in seq))
        assert len(set(vals))==7
        def score(s):
            names=''.join(str(vals.index(seq[i]*p)) for i in s)
            v=joint(vals,names)
            assert v==rho(vals,names)
            return v
        delta=score((0,5,2,3,4,1,6))-score((0,1,2,3,4,5,6))
        assert delta>0,(seq,p)
        count+=1
        # Agreement, dissent, then confirmation by C leads to a tie.
        K=lambda v,w:(w+v)/(2+p*p*v*(w-v))
        k=K(K(-K(x/2,y0),1),C)
        active+=k<c
        y=y0+l*(d0-y0)
        d=d0+y0-y
        try:
            df=derivative(x,y,C,c,d,e,p*p)
        except ArithmeticError as exc:
            if str(exc)=='threshold':return delta
            raise
        assert df>Q('.34')*(y-d),(seq,p,l)
        dual+=1
        late+=e>d
        return delta
    assert test(Q('.8'),Q('.9'),Q('1.75'),Q('.98'),Q('.99'),Q('.97'),Q('.01'),Q('.8'))>Q(1,100000)
    for j in range(240):
        C=rng.choice([Q(7,4),Q(2),Q(15,8),Q(rng.randrange(1750,2001),1000)])
        p=rng.choice([Q(1,10**5),Q(1,4),Q(9999,10000)/C])
        y=Q(rng.choice([500,501,550,700,810,925,990]),1000)
        d=y+(1-y)*Q(rng.choice([1,20,500,995,999]),1000)
        x=y*Q(rng.choice([1,150,700,999]),1000)
        c=d*Q(rng.choice([10,650,780,930,998,999]),1000)
        e=c*Q(rng.choice([1,500,995,999]),1000)
        if len(set((x,y,c,d,e)))!=5:continue
        l=Q(rng.choice([0,1,300,500,990,1000]),1000)
        test(x,y,C,c,d,e,p,l)
    assert count>=230 and dual>=230 and late>0 and active>0
    print('[PASS] second-d-below',count,'exact swaps,',dual,'derivatives,',late,'with e>d,',active,'active after C confirmation')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
