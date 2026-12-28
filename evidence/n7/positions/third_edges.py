from fractions import Fraction as Q
from sys import path
from pathlib import Path
path.insert(0,str(Path(__file__).resolve().parents[2]))
path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from n7.five_last.witnesses import likelihood
if not __debug__:raise RuntimeError('assertions disabled')
from exact import scores,rho
from select_order import solve
count=0
for M in (Q(1,100),Q(999999,10**6)):
    for k in (-1,0,1):
        delta=Q(k,10**6)
        for x,r,w in ((Q(2,3)+delta,Q(7,8),Q(9,10)),(Q(3,4),Q(3,4)+delta,Q(7,8)),(Q(4,5),Q(11,12),Q(7,8)+delta)):
            for c,d,e in ((Q(13,16),Q(15,16),Q(1,9)),(Q(3,4)+delta,Q(5,6),Q(1,30))):
                a=tuple(sorted(M*h for h in (x,r*x,1,w,c,d,e)))
                if len(set(a))!=7:continue
                values=dict(scores(a,bits=90))
                high=max(values.values())
                exact={o:rho(a,o) for o,v in values.items() if v+35>high}
                v=max(exact.values())
                names=tuple(sorted(o for o,u in exact.items() if u==v))
                assert solve(a,bits=20)[:2]==(names,v),a
                assert all(likelihood(o,a)[0]==v for o in names)
                count+=1
print('[PASS]', count, 'third-place opening thresholds including high middle-tail order')
