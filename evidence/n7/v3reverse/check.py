"""Exact integration against conditional signal densities, independently of the verifier."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

rng=Random(2450193)
S=1<<26

def scores(p,mode):
    x,y,z,m,w,h=p
    a=tuple(m*i for i in (x,y,z,1,w,h,w))
    word=['021354','521340','251340','215340','021354'][mode]
    old=4*(likelihood('0123456',a)[0]-Q(1,2))/m-1
    new=4*(likelihood(word,a)[0]-Q(1,2))/m-1
    return old,new

def sample(mode):
    while True:
        y,z,h=(Q(i,256) for i in rng.sample(range(129,256),3))
        if y<z: y,z=z,y
        if 13*max(y,h)<8: continue
        x=Q(rng.randrange(1,128),256)
        m=Q(rng.randrange(8,256),256)
        w=Q(rng.randrange(33,129),256)
        if not mode:
            if y-z<Q(1,8): continue
        elif mode==4:
            if not (Q(1,16)<=y-z<=Q(1,8) and 4*x>=1 and 8*w<=7*h): continue
        else:
            if y-z>Q(1,8) or 4*x>1: continue
            if mode!=1+(h>z)+(h>y): continue
        def K(v,b):
            return (v+b)/(2+m*m*v*(b-v))
        if K(-K(K(-x/2,y),z),1)>w: continue
        return [x,y,z,m,w,h]

def grid(p):
    x,y,z,m,w,h=p
    return [int(S*i) for i in (x,y,z,m*m,w,h)]

def main():
    lines=[];expected=[];copied=0
    for i in range(181):
        mode=i%5
        p=sample(mode)
        if i==180:
            x,y,m=Q(7,16),Q(7,8),Q(1,2)
            v=(x/2+y)/(2+m*m*x/2*(y-x/2))
            z=Q(int(4096*v),4096)
            assert z<v<z+Q(1,4096)
            p=[x,y,z,m,Q(7,16),Q(3,4)]
        x,y,z,m,w,h=p
        copied+=(x/2+y)>=z*(2+m*m*(x/2)*(y-x/2))
        j=2 if i==180 else i%6
        old,new=scores(p,mode)
        assert new>old
        start=grid(p)
        p[j]+=Q(1,4096)
        step=grid(p)[j]-start[j]
        O,N=scores(p,mode)
        lines.append(' '.join(map(str,[mode,j,step,*start])))
        expected.append((S*old,S*new,S*S*((N-O)-(new-old))/step))
    rows=run([argv[1]],input='\n'.join(lines)+'\n',capture_output=True,text=True,check=True).stdout.splitlines()
    assert len(rows)==len(expected)
    for row,ref in zip(rows,expected):
        g=list(map(int,row.split()))
        assert len(g)==6 and all(g[2*j]<=ref[j]<=g[2*j+1] for j in range(3))
    print('[PASS] v3reverse',len(rows),'exact gaps and secants,',copied,'third copies on agreement')

if __name__=='__main__':
    main()
