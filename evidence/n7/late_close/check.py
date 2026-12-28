"""Independent exact checks near the boundary. Not part of the interval proof."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import abilities,root,advance,rho,joint

def through(a,ballots=5):
    b=abilities(a)
    states=root(b[3])
    score=F(1,2)+a[3]/4
    for j,index in enumerate([4,5,6,2][:ballots-1],2):
        states,g=advance(states,b[index],j)
        score+=g
    return score

def test():
    if not __debug__:raise ArithmeticError
    witness=tuple(F(n,1000) for n in (95,96,97,98,99,100,125))
    for name in ('2345610','1234560'):
        assert through(witness,4)<joint(witness,name)<through(witness,5)
    profiles=[
       [99995,99996,99997,99998,99999,100000,125000,10**8],
       [99995,99996,99997,99998,99999,100000,125000,125001],
       [99995,99996,99997,99998,99999,100000,125001,230000],
       [17,23,918,974,986,1000,1250,40000],
       [4,5,7,8,9,32,40,41],
       [3,5,11,13,17,20,25,26],
       [2,4,7,12,15,16,20,100],
       [10,11,14,15,17,20,26,52],
       [9,15,16,17,18,20,27,28],
       [120,131,135,136,139,140,195,218],
    ]
    count=checked=0
    for row in profiles:
        a=tuple(F(u,row[-1]) for u in row[:-1])
        assert F(5,4)<=a[-1]/a[-2]<=F(3,2)
        lower=through(a)
        assert lower<=joint(a,'3456210')
        for j in (4,5,6):
            best=F(0)
            for order in permutations('012345'):
                s=''.join(order[:j])+'6'+''.join(order[j:])
                value=rho(a,s)
                if value>best:best,winner=value,s
                assert value<lower,(a,s,value,lower)
                count+=1
            assert best==joint(a,winner)
            checked+=1
    print('[PASS]',count,'exact late comparisons,',checked,'likelihood checks and two strict four-ballot obstructions')
if __name__=='__main__':
    try:test()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:420])
        sys.exit(1)
