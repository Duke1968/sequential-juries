"""Independent rational likelihood comparisons for the three conditional bounds."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

rng=Random(635544)
S=1<<26

def exact(h,b,e,w,n):
    def visit(p,q,a,j):
        if p+q==0 or a==4 or a==j:
            return p if a==4 else q
        r=(q-p)/(p+q)/order[j]
        cut=max(Q(-1),min(Q(1),r))
        s=(1-cut)/2
        u=order[j]*(1-cut**2)/4
        return visit(p*(s+u),q*(s-u),a+1,j+1)+visit(p*(1-s-u),q*(1-s+u),a,j+1)
    x=(1+w*h)/2
    order=[h,h*b,h*e]
    good=visit(x,1-x,n,0)
    order[0],order[1]=order[1],order[0]
    return 4*(good-visit(x,1-x,n,0))/(h*(1-b))

def conditional():
    data=[]; refs=[]
    for i in range(1280):
        h=Q(rng.randrange(32,256),256)
        cap=min(4095,int(2048/h))
        b=Q(rng.randrange(512,cap+1),4096)
        if h<=Q(1,2) and i%7==3:
            b=Q(65535,65536)
        e=b*Q(rng.randrange(1,513),512) if i%3 else b
        w=Q(rng.randrange(256,cap+1),4096) if i%5 else b
        def ends(x):
            r=0 if i%2 else rng.randrange(1,S//256)
            return (max(1,int(S*x)-r),min(S,int(S*x)+r))
        data.append(' '.join(map(str,ends(b)+ends(h*h)+ends(w))))
        refs.append(tuple(exact(h,b,e,w,n) for n in (1,3,2)))
    rows=run([argv[1]],input='\n'.join(data)+'\n',capture_output=True,text=True,check=True).stdout.splitlines()
    assert len(rows)==len(data)
    for row,expected in zip(rows,refs):
        got=[Q(int(v),S) for v in row.split()]
        assert len(got)==3 and all(l<=u for l,u in zip(got,expected)), (row,expected)
    return 3*len(data)

def complete():
    active=0
    for i in range(160):
        x=Q(rng.randrange(1,128),256)
        e,b=sorted(Q(j,256) for j in rng.sample(range(1,129),2))
        y,z,h=(Q(j,256) for j in rng.sample(range(129,256),3))
        y,z=sorted((y,z))
        if 13*max(y,z,h)<8:
            z=Q(7,8)
        m=Q(rng.randrange(1,256),256)
        a=tuple(m*u for u in (x,y,z,1,b,h,e))
        old,seen=likelihood('0123456',a)
        new,_=likelihood('0123546',a)
        assert new>=old
        if '4' in seen:
            active+=1
            assert new>old
    return active

if __name__=='__main__':
    print('[PASS] v3late',conditional(),'conditional bounds, 160 likelihood pairs,',complete(),'strict on activity')
