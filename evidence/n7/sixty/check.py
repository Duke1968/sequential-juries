"""Independently enumerate the 60 remaining rank patterns and test exact profiles."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,rho,joint
from select_order import solve, SEEDS, _opening_allowed, _tail_allowed
from copy_slots import informative

def pool():
    for i in '0123':
        for mid in ('465','564','456'):
            yield from complete(i+mid)
        for j in '0123':
            if i!=j:
                yield from complete(i+j+'56')
                yield from complete(i+j+'46',False)

def complete(prefix,two=True):
    a,b,c=[k for k in '0123456' if k not in prefix]
    yield prefix+c+b+a
    if two:yield prefix+b+c+a

def profiles():
    for M in (Q(1,10000),Q(1,2),Q(99999,100000)):
        for u,v in [(501,616),(625,750),(812,875),(844,968),(900,970)]:
            for weak in [(1,10,100,300),(120,200,280,500),(496,497,498,499)]:
                yield tuple(M*i/1000 for i in weak+(u,v,1000))
    for H in (Q(2,3),Q(8,13),Q(27,32),Q(7,8)):
        for j in (-1,0,1):
            h=H+Q(j,10**7)
            other=h-Q(1,32)
            yield tuple(v/2 for v in (Q(1,10),Q(1,8),Q(3,8),Q(1,2),other,h,Q(1)))
    yield tuple(Q(x,28) for x in (1,2,3,4,10,12,14))

def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    words=set(pool())
    assert len(words)==60 and sum(o[3]=='6' for o in words)==44
    assert words.intersection(SEEDS)==set(SEEDS)-{'4563210'}
    n=tied=0
    for a in profiles():
        assert 2*a[3]<=a[6]<2*a[4]
        n+=1
        raw=dict(scores(a,106))
        assert len(raw)==5040
        floor=max(raw.values())
        exact={o:rho(a,o) for o,b in raw.items() if b+35>floor}
        best=max(exact.values())
        win={o for o,b in exact.items() if b==best}
        assert win & words and all(joint(a,o)==best for o in win)
        assert all(o in words or len(informative(a,o))<7 for o in win)
        names,value,counts=solve(a,32)
        assert set(names)==win and value==best,(a,win,names)
        assert counts['scored']<=(44 if 2*a[6]>=3*a[5] else 60)
        for o in raw:
            if o[5]<o[6] or o.index('6') not in (2,3):continue
            pref,tail=o[:4],o[4:]
            if _opening_allowed(a,pref,''.join(sorted(tail))) and _tail_allowed(a,pref,tail):
                assert o in words,(a,o)
        tied+=len(win)>1
    print('[PASS]',n,'unrestricted scans against 60 ranks including',tied,'tied profiles')

if __name__=='__main__':
    check()
