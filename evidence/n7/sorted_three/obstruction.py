"""Check an obstruction to excluding every strongest-first order by truncation."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(root),str(root/'n7/core')]
from n7.five_last.witnesses import likelihood
from n7.single.rule import six_orders
from exact import joint, winners

def check():
    if not __debug__: raise RuntimeError('enable assertions')
    a=tuple(Q(x,10000) for x in (810,820,840,850,998,999,1000))
    p,s=likelihood('6354210',a)
    q=joint(a,'3654210')
    assert len(s)==7 and p==joint(a,'6354210')
    B=max(likelihood(order,a)[0] for order in permutations('123456'))
    assert B==six_orders(a[1:])[1]
    assert Q(2411,10**9)<p-B<Q(2412,10**9)
    assert Q(27816,10**8)<q-p<Q(27817,10**8)
    print('[PASS] strongest-first beats B6 and loses by opening exchange')
    all6=max(likelihood(order,a)[0] for order in permutations('0123456',6))
    W,V=winners(a,64)
    assert B==all6 and p>all6 and V>=q and W==('2456310',)
    print('[PASS] 5040 arbitrary six-lists and 5040 seven-voter orders, unique winner',W[0])

if __name__=='__main__': check()
