from fractions import Fraction as Q
from itertools import product
from random import Random
from pathlib import Path
import sys
from subprocess import run
from functools import lru_cache
rng=Random(724)
S=2**26
def children(v,a,t):
    if v>=a:
        yield Q(1),v,1
    else:
        for i in (1,-1):
            # Recover mass and bias independently from unnormalized likelihoods.
            q=(a+i*v)/(2*a)
            k=(a*a-v*v)/(4*a)
            p=q+i*t*v*k
            m=i*v*q+k
            assert 0<=m<=p
            yield p,m/p,i
def gain(v,h,t):
    return (sum(p*u for p,u,i in children(v,h,t))-v)/2
def walk(first,t):
    states=[(Q(1),first[0]/2,1,True)]
    for a in first[1:]:
        states=[(w*p,u,i,agree and i==1) for w,v,_,agree in states for p,u,i in children(v,a,t)]
    return states
def exact(x,z,t,H,J,late):
    old=walk([x,Q(1),z],t)
    new=walk([*sorted([x,z,H]),Q(1)],t)
    diff=(sum(w*v for w,v,*_ in new)-sum(w*v for w,v,*_ in old))/2
    fifth=sum(w*gain(v,J,t) for w,v,i,_ in new if i==-1)
    @lru_cache(None)
    def value(v,seq):
        if not seq:return v/2
        return sum(p*value(u,seq[1:]) for p,u,_ in children(v,seq[0],t))
    extra=[]
    for idx in range(int(late),4):
        seq=tuple(H if i==idx else J for i in range(4))
        extra.append(sum(w*(value(v,seq)-v/2) for w,v,_,agree in old if not (late and agree)))
    return diff,fifth,max(extra)
def cases():
    for late in [0,1]:
        for x,z,t,J in product([Q(2,3),Q(3,4),Q(5,6),Q(1)],[Q(5,6),Q(7,8),Q(1)],[Q(0),Q(1),Q(1,2)],[Q(0),Q(1,4)]):
            for H in [Q(3,8),Q(1,2),Q(3,4),x]:
                if H<=x and (H>=Q(3,4) if late else H<=Q(3,4)):yield late,x,z,t,H,J
    for _ in range(300):
        late=rng.randrange(2)
        x=Q(rng.randint(90 if late else 80,120),120)
        z=Q(rng.randint(100,120),120)
        t=Q(rng.randrange(121),120)
        H=Q(rng.randint(90 if late else 45,int(x*120) if late else min(90,int(x*120))),120)
        J=Q(rng.randint(0,30),120)
        yield late,x,z,t,H,J
def test():
    jobs=[]
    for idx,(late,*args) in enumerate(cases()):
        chart=[(Q(2,3),1),(Q(5,6),1),(0,1),(Q(3,4),1) if late else (Q(3,8),Q(3,4)),(0,Q(1,4))]
        arr=[late]
        for v,(l,h) in zip(args,chart):
            d=rng.randint(0,S//5) if idx%2 else 0
            arr.extend([max(int(l*S),int(v*S)-d),min(int(h*S),-int(-v*S//1)+d)])
        jobs.append((arr,exact(*args,late)))
    data=''.join(' '.join(map(str,job[0]))+'\n' for job in jobs)
    proc=run([sys.argv[1]],input=data,text=True,capture_output=True,check=True)
    rows=proc.stdout.splitlines()
    assert len(rows)==len(jobs)
    for row,(arr,(a,b,c)) in zip(rows,jobs):
        A,B,C=[Q(int(n),S) for n in row.split()]
        assert A<=a and B<=b and C>=c
    print('[PASS]',len(jobs),'independent packet checks covering through-four, fifth dissent and unstopped tail extrema')
if __name__=='__main__':test()
