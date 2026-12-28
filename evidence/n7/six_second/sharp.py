"""Six necessary ordered lists, independently integrated."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood
from n7.single.rule import six_orders

def check():
    for nums,den,word in (((13,14,104,105,106,118),1237,'356421'),
                          ((5,6,1076,1077,1088,1367),4222,'456321'),
                          ((12,24,83,91,94,100),1000,'346521'),
                          ((6,87,90,92,96,97),1100,'245631'),
                          ((8,9,13,14,15,16),25,'235641'),
                          ((6,7,10,11,12,13),19,'345621')):
        a=tuple(Q(v,den) for v in nums)
        first=likelihood(word,(0,)+a)[0]
        assert six_orders(a)==((word,),first)
        for p in permutations('123456'):
            if ''.join(p)!=word:
                assert likelihood(p,(0,)+a)[0]<first,p
    print('[PASS] six distinct strict winners by 6 x 720 likelihood scans')

if __name__=='__main__':
    try:
        check()
    except AssertionError as err:
        print('[FAIL] six-voter sharpness',err)
        sys.exit(1)
