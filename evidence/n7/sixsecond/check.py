"""Exact comparisons at adversarial profiles, separate from the covering argument."""
from fractions import Fraction as F
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'single'))
from rule import _value


def verify():
    rng=Random(25025)
    def value(order):
        return _value(tuple(profile[int(i)-1] for i in order),4)[0]
    for i in range(512):
        nums=sorted(rng.sample(range(1,10000) if i%3 else range(9990,10000),4))
        if i%4==1:
            nums=sorted(rng.sample(range(7400,8001),2)+rng.sample(range(9200,9701),2))
        if i%4==2:
            nums=sorted(rng.sample(range(1,30),3))+[rng.randrange(9000,10000)]
        nums+=[10000,rng.choice([20000,20001,rng.randrange(20000,28751)])]
        denom=nums[-1]+rng.choice([1,2,10**5,10**9])
        profile=[F(n,denom).as_integer_ratio() for n in nums]
        assert value('245631')>value('235641'),(nums,denom)
    print('[PASS] 512 exact second-fifth exchanges, including small and clustered abilities')


if __name__=='__main__':
    try:verify()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
