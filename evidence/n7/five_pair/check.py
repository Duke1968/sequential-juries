"""Direct state likelihood tests for both values of every eligible exchange."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'five'))
from verify import terms,joint_five

def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    n=copied=late=above=0
    for v in [(1,2,3,4,5),(10,11,12,13,14),(1,2,3,999,1000),
              (4999,5000,5001,8000,10000),(8,9,153,154,304)]:
        for denom in (v[-1]+1,10**7):
            for row in permutations(Q(k,denom) for k in v):
                if row[0]<max(row[1],row[3]):continue
                rev=(row[1],row[0])+row[2:]
                x,g=terms(row)
                y,h=terms(rev)
                assert x<y and h<=g and x-g<y-h,row
                assert (x-g,y-h)==(joint_five(row,True),joint_five(rev,True)),row
                assert (x,y)==(joint_five(row),joint_five(rev)),row
                n+=1
                copied+=row[0]>=2*row[1]
                late+=row[4]==max(row)
                above+=row[2]>row[0]
    assert n==400 and copied and late==80 and above==100
    print('[PASS]',n,'exact stopped and unstopped exchanges,',copied,
          'opening copies,',late,'strongest fifth,',above,'third above opener')

if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)

