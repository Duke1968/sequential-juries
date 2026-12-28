"""Boundary audit of the two full seven-voter opening restrictions."""
from pathlib import Path
import sys
from fractions import Fraction as Q
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores, rho, joint
from select_order import strongest_positions, solve

def profiles():
    for M in (Q(1,80),Q(99,100)):
        for i in (-1,0,1):
            delta=Q(i,10000)
            yield M,(Q(1,4)+delta,1,Q(19,20),Q(4,5),Q(3,5),Q(1,3),Q(1,5))
            for r in range(3):
                x,z,w=(Q(5,6)+delta if j==r else h for j,h in enumerate((Q(94,100),Q(93,100),Q(89,100))))
                yield M,(x,1,z,w,Q(3,5),Q(2,5),Q(1,5))
            yield M,(Q(19,20),1,Q(9,10),Q(3,4)+delta,Q(1,4),Q(1,5),Q(1,6))
            yield M,(Q(19,20),1,Q(9,10),Q(1,4)+delta,Q(4,5),Q(1,5),Q(1,6))
            yield M,(Q(3,5),1,Q(8,9)+delta,Q(1,2),Q(2,5),Q(1,4),Q(1,5))
            yield M,(Q(1,5),Q(3,10),Q(7,10),Q(9,16)+delta,1,Q(47,50),Q(2,5))
            yield M,(Q(1,5),Q(3,10),Q(7,20),Q(3,4)+delta,1,Q(47,50),Q(2,5))
            yield M,(Q(1,5),Q(3,10),Q(3,8)+delta,Q(17,25),1,Q(47,50),Q(2,5))
            x=Q(1,8)
            v=x/2
            y=(Q(1,2)-v-M*M*v*v/4)/(1-M*M*v/4)
            yield M,(x,y+delta,Q(7,10),Q(4,5),1,Q(47,50),Q(2,5))
            yield M,(x,y+delta,Q(7,10),Q(11,16),1,Q(47,50),Q(2,5))
            yield M,(Q(8,9)+delta,1,Q(4,5),Q(3,5),Q(2,5),Q(1,4),Q(1,5))
            yield M,(Q(8,9)+delta,1,Q(17,20),Q(3,5),Q(2,5),Q(1,4),Q(1,5))
            t=M*M
            x=Q(4,5)
            u=(1+x/2)/(2+t*x/2*(1-x/2))
            yield M,(x,1,u+Q(1,16)+delta,Q(9,10),Q(3,5),Q(1,3),Q(1,4))
            z=Q(9,10)
            v=(z-u)/(2-t*u*(z+u))
            yield M,(x,1,z,v+delta,Q(3,5),Q(1,3),Q(1,4))
            yield M,(x,1,z,Q(1,2)+delta,Q(3,5),Q(1,3),Q(1,4))
            yield M,(Q(7,8),1,Q(5,6)+delta,Q(3,8),Q(1,3),Q(1,4),Q(1,5))
            yield M,(Q(91,100),1,Q(5,6)+delta,Q(3,8),Q(1,3),Q(1,4),Q(1,5))
            yield M,(Q(91,100),1,Q(5,6)+delta,Q(7,10),Q(1,3),Q(1,4),Q(1,5))
            yield M,(Q(3,5),1,Q(4,5),Q(5,6)+delta,Q(1,3),Q(1,4),Q(1,5))
            yield M,(Q(91,100),1,Q(4,5),Q(7,8)+delta,Q(1,3),Q(1,4),Q(1,5))
            yield M,(x,1,z,Q(3,8)+delta,Q(1,3),Q(1,4),Q(1,5))

def check():
    total=0
    for M,r in profiles():
        seq=tuple(M*h for h in r)
        a=tuple(sorted(seq))
        assert len(set(a))==7
        o=''.join(str(a.index(x)) for x in seq)
        assert o.index('6')+1 not in strongest_positions(a)
        rows=dict(scores(a,bits=100))
        assert len(rows)==5040
        f=max(rows.values())
        high={name:rho(a,name) for name,s in rows.items() if s+35>f}
        best=max(high.values())
        winners=tuple(sorted(k for k,v in high.items() if v==best))
        assert solve(a,bits=32)[:2]==(winners,best)
        assert joint(a,o)<best and not any(w.startswith(o[:4]) for w in winners)
        total+=1
    print('[PASS]',total,'full scans around C=9/8, agreement, fourth-voter and tail thresholds')

if __name__=='__main__':
    try:
        check()
    except AssertionError as err:
        print('[FAIL] boundary audit',err)
        sys.exit(1)
