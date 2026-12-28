"""Six suffix scores, including exact tied and trailer copying boundaries."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho, joint

def histories(prefix):
    def walk(i,u,path):
        if i==4:
            if abs(sum(path))<4:
                yield path,abs(u)
            return
        w=prefix[i]
        if abs(u)>=w:
            yield from walk(i+1,u,path+((1 if u>0 else -1),))
        else:
            for j in (1,-1):
                yield from walk(i+1,(j*w+u)/(2+j*u*(w-j*u)),path+(j,))
    return dict(walk(1,prefix[0]/2,(1,)))

keys=((1,1,1,-1),(1,-1,-1,1),(1,-1,1,-1),(1,1,-1,-1))
def profiles():
    for p in (F(1,10000),F(1,20),F(1,2),F(57,100)):
        for x,y in ((30,937),(465,754),(920,955)):
            prefix=(p*x/1000,p*y/1000,p,7*p/4)
            b,c=p*F(988,1000),p*F(999,1000)
            for u in histories(prefix).values():
                if u>=b: continue
                for step in (-1,0,1):
                    a=u+step*p/10**12
                    if a not in prefix: yield prefix+(a,b,c)
    rng=Random(795317)
    for _ in range(370):
        a,b,c,x,y=rng.sample(range(rng.choice([1,4300,6550,9200]),10000),5)
        C=rng.choice([17500,17501,17750,18200,18749,18750])
        den=rng.choice([C+1,20000,100000,10**8])
        yield tuple(F(w,den) for w in sorted((x,y))+[10000,C]+sorted((a,b,c)))

def check():
    if not __debug__:raise ArithmeticError
    n=active=direct=0
    crossings=[0]*len(keys)
    for row in profiles():
        q=tuple(sorted(row))
        order=''.join(str(q.index(v)) for v in row)
        assert len(set(order))==7 and order[2:4]=='56' and row[0]<row[1]
        assert 14*q[5]<=8*q[6]<=15*q[5] and row[4]<row[5]<row[6]
        prefix=order[:4]
        a,b,c=order[4:]
        table={s:rho(q,prefix+s) for s in map(''.join,permutations(order[4:]))}
        best=max(table[c+b+a],table[b+c+a])
        assert max(table.values())==best,(row,table)
        hs=histories(row[:4])
        if min(hs.values())<row[4]:
            assert table[a+c+b]<best,(row,table)
            active+=1
        for i,key in enumerate(keys):
            crossings[i]+=hs[key]==row[4]
        if row[4] in hs.values() or n%23==0:
            for suffix,val in table.items():
                assert val==joint(q,prefix+suffix)
                direct+=1
        n+=1
    assert min(crossings)>0
    print('[PASS]',n,'orders,',active,'informative acb,',sum(crossings),'exact copying thresholds,',direct,'independent scores')

if __name__=='__main__':
    try:check()
    except Exception as err:
        print('[FAIL]',type(err).__name__,str(err)[:480])
        sys.exit(1)
