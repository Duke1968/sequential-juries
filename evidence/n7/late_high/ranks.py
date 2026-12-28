"""Exhaustive rank and likelihood audit when exactly three voters are weak."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores, rho, joint
from select_order import _opening_allowed, _tail_allowed, SEEDS, solve


def pool():
    # Enumerate by positions independently of the selector.
    for word in permutations('0123456'):
        x,y,z,w,c,d,e=map(int,word)
        if d<e:
            continue
        if z==6:
            if min(y,w)<3 or d>=3:
                continue
        elif w==6:
            if z<3 or max(x,y)<3 or c<e:
                continue
            if max(c,d)<3 and x>y:
                continue
        else:
            continue
        yield ''.join(word)


def profiles():
    for m in (Q(1,500),Q(3,5),Q(999,1000)):
        for i in (-1,0,1):
            for v in [(8,20,504+i,520+i,896+i,1020),
                      (1,440,512,513,832+i,903),
                      (64,311,510,515,896+i,1023),
                      (2,32,512,520,521,630+i),
                      (24,447,505,514,667,683+i),
                      (3,4,5,514,880,1021),
                      (210,425,509,588,600,642+i)]:
                yield tuple(m*Q(j,1024) for j in (*v,1024))


def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    names=set(pool())
    assert set(SEEDS)<=names
    assert len(names)==114 and sum(o[2]=='6' for o in names)==36
    assert sum(o[2]=='6' and o[0]<'3' for o in names)==18
    n=ties=unique=outside=0
    for a in profiles():
        n+=1
        table=dict(scores(a,bits=115))
        assert len(table)==5040
        best=max(table.values())
        exact={o:rho(a,o) for o,b in table.items() if b+35>best}
        peak=max(exact.values())
        win=sorted(o for o,b in exact.items() if b==peak)
        assert all(joint(a,o)==peak for o in win)
        assert set(win)&names
        outside+=len(set(win)-names)
        assert set(win)&set(SEEDS),(a,win)
        winners,value,_=solve(a)
        assert sorted(winners)==win and value==peak
        ties+=len(win)>1
        unique+=len(win)==1
        for o in table:
            if o[5]<o[6] or '6' not in o[2:4]:
                continue
            if _opening_allowed(a,o[:4],''.join(sorted(o[4:]))) and _tail_allowed(a,o[:4],o[4:]):
                assert o in names,(a,o)
    print(f'[PASS] {len(names)} ranks, {n} full scans, {ties} tied, {unique} unique, {outside} tied outsiders')


if __name__=='__main__':
    if sys.argv[1:]==['--list']:
        print(*sorted(pool()),sep='\n')
    else:
        check()
