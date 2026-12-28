"""Independent likelihood checks of the second-third exchange and copying joins."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood
S=1<<24

def moments(a):
    # Return the first and second moments of absolute bias after three.
    def walk(p,q,i):
        if i==3:
            return abs(p-q),(p-q)**2/(p+q)
        h=a[i]
        s=min(Q(1),max(Q(-1),(q-p)/((p+q)*h)))
        r=(1-s)/2
        l=h*(1-s*s)/4
        x,y=p*(r+l),q*(r-l)
        A=walk(x,y,i+1) if s<1 else (0,0)
        B=walk(p-x,q-y,i+1) if s>-1 else (0,0)
        return A[0]+B[0],A[1]+B[1]
    return walk(Q(1,2),Q(1,2),0)

def rows():
    rng=Random(42561)
    for i in range(960):
        M=Q(rng.randint(1,999),1000)
        x=Q(rng.randint(1,250),1000)
        if i%12==0:x=Q(1,4)
        if i%12==1:x=Q(1,2**31)
        v=x/2
        u=(1+v)/(2+M*M*v*(1-v))
        z=Q(rng.randint(834,999),1000)
        if i%12==2:z=1-Q(1,2**30)
        w=Q(rng.randint(490,999),1000)
        if i%12==3:w=Q(5,8)
        if i%12==4:w=(u+z)/(2+M*M*u*(z-u))
        if i%12==5:z,w=u+Q(1,16),Q(9,10)
        if i%12==6:z=Q(5,6)
        if i%12==7:w=(z-u)/(2-M*M*u*(z+u))
        if i%12==8:w=Q(5,8)+Q(1,2**31)
        c,d,e=[Q(j,1000) for j in rng.sample(range(1,1000),3)]
        if d<e:d,e=e,d
        if c<e or i%12==9:
            if d<c:c,d=d,c
            e=(7*c+8*d)/15-Q(1,10**11)
        if max(w,c,d)<=Q(3,8):c=Q(3,4)
        if i>=480:
            x,z,w=[Q(j,6000) for j in rng.sample(range(5000,6000),3)]
            if i%6==0:z=1-Q(1,2**30)
            if i%6==1:x=Q(5,6)
            if i%6==2:w=Q(5,6)
            if i%6==3:z=Q(5,6)
            if i%6==4:x=1-Q(1,2**30)
            if i%6==5:w=1-Q(1,2**30)
        yield (x,z,w,c,d,e,M),[0,1,65536,262144][(i//8)%4]

def check(exe):
    if not __debug__: raise RuntimeError('enable assertions')
    inputs=list(rows())
    cases=[]
    for (x,z,w,c,d,e,M),r in inputs:
        cases.append(" ".join(map(str,[0 if c>d else 1 if c>e else 2,r]+[int(S*v) for v in (x,z,w,c,d,e,M*M)])))
    got=run([exe],input="\n".join(cases)+"\n",text=True,capture_output=True,check=True)
    lines=got.stdout.splitlines()
    assert len(lines)==len(inputs)
    direct=swaps=three=four=0
    for ((x,z,w,c,d,e,M),r),line in zip(inputs,lines):
        ok,improves,m3,m4=map(int,line.split())
        a=tuple(v*M for v in (x,1,z,w,c,d,e))
        value=likelihood('0123456',a)[0]
        other=likelihood('0213456',a)[0]
        if ok:
            s=tuple(sorted(a))
            assert any(likelihood(u,s)[0]>value for u in ('3456','345621','346521','245631'))
            direct+=1
        if improves:
            assert other>value
            swaps+=1
        if m3 or m4:
            A,B=moments(a)
            C,D=moments((a[0],a[2],a[1]))
            assert Q(m3,S)<= (C-A)/(M*(1-z))
            three+=1
            if m4:
                assert Q(m4,S)<= (D-B)/(2*w*M*M*(1-z))
                four+=1
    assert min(direct,swaps,three,four)>0
    print('[PASS]',len(inputs),'rational profiles,',direct,'direct,',swaps,'swap,',three,'third and',four,'fourth moment checks')

if __name__=='__main__':check(sys.argv[1])
