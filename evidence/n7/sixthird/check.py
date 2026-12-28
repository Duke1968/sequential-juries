"""Direct stopped-value cross-checks independent of the derivative proof."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'single'))
from rule import _value


def verify():
    rng=Random(61239)
    cases=[v for v in permutations(range(5)) if max(v[:2])<v[2]<v[3] and v[3]>v[4]]
    assert len(cases)==8
    def value(x,y,z,c,d):
        return _value(tuple(a.as_integer_ratio() for a in (x,y,z,b,c,d)),4)[0]
    n=0
    for i in range(128):
        t=sorted(rng.sample(range(1,10001) if i%3 else range(9990,10001),5))
        last=2*t[-1]+rng.choice([0,0,1,rng.randrange(4500)])
        den=last+rng.choice([1,1000,10**6])
        b=F(last,den)
        for order in cases:
            x,y,z,c,d=(F(t[j],den) for j in order)
            assert value(x,y,c,max(z,d),min(z,d))>value(x,y,z,c,d), (x,y,z,b,c,d)
            n+=1
    w=[F(j,10000) for j in (595,706,746,997,1000,2000)]
    def stopped(order):
        return _value(tuple(w[int(i)-1].as_integer_ratio() for i in order),4)[0]
    assert 10630399 < 10**12*(stopped('452631')-stopped('453621')) < 10630400
    assert stopped('345621')>stopped('452631')
    print('[PASS] unsorted third-fifth reversal and strict loss to 345621')
    print('[PASS]',n,'exact third-fifth exchanges, both final ranks and both opening directions')

if __name__=='__main__':
    try: verify()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
