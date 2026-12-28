"""Exact first-sixth exchanges and copying thresholds for weak tails."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho,joint


def profiles():
    y=Q(1,2)
    for M in (Q(1,1000),Q(1,2),Q(99,100)):
        def K(v,d):
            return (d+v)/(2+M*M*v*(d-v))
        for H in (Q(8,13),Q(7,10),Q(9,10),Q(999,1000)):
            for c in (Q(33,100),Q(2,5),Q(499,1000)):
                for X in (Q(1,20),Q(2,3),Q(9,10),Q(999999,1000000)):
                    x=X*c
                    r=K(-K(K(-x/2,y),H),1)
                    for b in (Q(3,4)*c,Q(4,5)*c,Q(17,20)*c,Q(99,100)*c,
                              r,r+Q(1,10**7),r-Q(1,10**7)):
                        if b>=c or x==b or (x>b and 5*b<4*c):continue
                        a=b*Q(999,1000)
                        if a!=x:
                            yield tuple(d*M for d in (x,y,H,1,b,c,a)),b,r


def check():
    if not __debug__:raise RuntimeError('enable assertions')
    n=above=edge=below=promotion=high=0
    for row,b,r in profiles():
        ordered=tuple(sorted(row))
        def score(term):
            order=''.join(str(ordered.index(row[int(i)])) for i in term)
            val=rho(ordered,order)
            assert joint(ordered,order)==val
            return val
        old=score('0123456')
        if b>r:
            assert score('5123406')>old
            promotion+=1
            high+=row[0]>row[4]
            above+=b-r==Q(1,10**7)
        else:
            assert score('0123546')>=old
            edge+=b==r
            below+=r-b==Q(1,10**7)
        n+=1
    assert above and edge and below and 0<high<promotion<n
    print('[PASS]',n,'exact comparisons,',promotion,'strict exchanges,',
          high,'with x>b,',edge,'copy equalities,',above+below,'adjacent inputs')


if __name__=='__main__':
    check()
