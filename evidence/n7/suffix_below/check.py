"""Independent rational checks for the suffix comparison below two."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho, joint


def profiles():
    for x,y,z in [(990,1000,850),(1000,450,580),(100,1000,998),
                  (1000,990,996),(1000,200,300),(990,1000,740)]:
        for a in (540,615,711,811,915,970):
            for C in (1875,1920,1999):
                row=(x,y,z,C,a,976,984)
                for den in (2000,10**5):
                    yield tuple(F(w,den) for w in row)
    # The extra tied history ++-- at its exact copying boundary and neighbors.
    for p in (F(1,5000),F(1,20)):
        x,y,z,C=p*F(99,100),p,p*F(17,20),p*F(15,8)
        K=lambda v,w:(v+w)/(2+v*(w-v))
        u=K(K(-K(x/2,y),z),C)
        for shift in (-1,0,1):
            yield x,y,z,C,u+p*shift/10**10,p*F(97,100),p*F(49,50)
    rnd=Random(781532)
    for _ in range(230):
        weak=rnd.sample(range(rnd.choice([1,4400,7200,9200]),10000),5)+[10000]
        rnd.shuffle(weak)
        C=rnd.choice([18750,18751,19000,19999])
        den=rnd.choice([C+1,25000,10**7])
        yield tuple(F(w,den) for w in weak[:3]+[C]+sorted(weak[3:]))


def inputs(row):
    # Mark tied inputs by the signs of the first four votes.
    def walk(i,u,path):
        if i==4:
            if abs(sum(path))<4:
                yield path, abs(u)
            return
        w=row[i]
        if abs(u)>=w:
            yield from walk(i+1,u,path+((1 if u>0 else -1),))
        else:
            for j in (1,-1):
                yield from walk(i+1,(j*w+u)/(2+j*u*(w-j*u)),path+(j,))
    return dict(walk(1,row[0]/2,(1,)))


def check():
    if not __debug__:raise ArithmeticError('assertions disabled')
    count=direct=active=extra=boundary=split=0
    for row in profiles():
        order=''.join(str(sorted(row).index(w)) for w in row)
        assert len(set(order))==7 and order[3]=='6'
        q=tuple(sorted(row))
        assert 15*q[5]<=8*q[6]<=16*q[5] and row[4]<row[5]<row[6]
        x,y,z=order[4:]
        table={s:rho(q,order[:4]+s) for s in map(''.join,permutations(order[4:]))}
        best=max(table[z+y+x],table[y+z+x])
        assert max(table.values())==best,(row,table)
        histories=inputs(row)
        if min(histories.values())<row[4]:
            active+=1
            assert table[x+z+y]<best,(row,table)
        J=histories.get((1,1,-1,-1),1)
        extra+=J<row[4]
        boundary+=J==row[4]
        split+=histories.get((1,-1,-1,1),1)<row[4]
        if count%21==0 or J==row[4]:
            for suffix,val in table.items():
                assert joint(q,order[:4]+suffix)==val
                direct+=1
        count+=1
    assert min(active,extra,boundary,split)>0
    print('[PASS]',count,'profiles,',active,'informative acb,',extra,
          'active ++--,',boundary,'++-- equalities,',split,
          'active +--+,',direct,'direct likelihood scores')


if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)

