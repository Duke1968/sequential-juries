"""Exact equality and below-boundary tests at fixed ratios."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import permutations
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho,winners
from select_order import solve


def verify():
    six=tuple('3456'+''.join(q) for q in permutations('012'))
    n=0
    for j in range(12,19):
        h=Q(j,19)
        for gap in (0,Q(1,100)):
            C=(4+19*h)/8-gap
            if C<2: continue
            p=Q(1,10000)
            a=tuple((h-i*Q(1,100000))*p for i in range(4,-1,-1))+(p,C*p)
            names,v=winners(a)
            assert solve(a)[:2]==(names,v),(a,names)
            if gap:
                assert rho(a,'3456021')>rho(a,'3456012') and names!=six,(a,names)
            else:
                assert names==six and solve(a)[2]['scored']==1,(a,names)
            n+=1
    print('[PASS]',n,'full-order scans on and below 8a7=4a6+19a5')


if __name__=='__main__':
    try:verify()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
