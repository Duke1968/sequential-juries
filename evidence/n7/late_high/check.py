"""Compare conditional gains against independent joint likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
import sys
from n7.five_last.witnesses import likelihood

S=1<<26


def profiles():
    rng=Random(20571)
    for j in range(360):
        m=Q(rng.randrange(1,256),256)
        x,c,e=(Q(i,256) for i in rng.sample(range(4,128),3))
        d,y=(Q(i,256) for i in rng.sample(range(129,256),2))
        w=Q(rng.randrange(208,256),256)
        if j%5==0:
            x,c,w,d=Q(1,2),Q(1,64),Q(1023,1024),Q(513,1024)
        if j%5==1:
            x=Q(rng.randrange(1,4),256)
        if j%5==2:
            w=Q(13,16)
        if j%5==3:
            w=Q(7,8)
        yield x,y,w,m*m,c,d,e,m


def check():
    if not __debug__:raise RuntimeError("assertions disabled")
    profiles0=list(profiles())
    lines=[' '.join(str(int(S*v)) for v in row[:7]) for row in profiles0]
    out=run([sys.argv[1]],input='\n'.join(lines)+'\n',text=True,capture_output=True,check=True)
    data=out.stdout.splitlines()
    assert len(data)==len(lines)
    n=0
    for row,line in zip(profiles0,data):
        x,y,w,t,c,d,e,m=row
        a=[m*i for i in (x,y,1,w,c,d,e)]
        lead,lift,ok,*v=map(int,line.split())
        def score(o):return 4*(likelihood(o,a)[0]-Q(1,2))/m
        words=('0123456','0132456','5132406','51324')
        high=[score(o[:4]) for o in words]
        scores=[score(o) for o in words]
        assert high[1]-high[0]>=(1-w)*lead/S
        assert high[2]-high[1]>=(d*d-x*x)*lift/S
        for i,(h,g) in enumerate(zip(high,scores)):
            assert v[2*i]<=S*(g-h)<=v[2*i+1]
        assert scores[1]-scores[0]>=(1-w)*v[-1]/S
        if ok:
            n+=1
            assert max(scores[1],scores[2 if x>=Q(1,64) else 3])>scores[0]
    print(f'[PASS] {len(data)} profiles, {4*len(data)} continuations, {n} strict tests')


if __name__=='__main__':
    check()
