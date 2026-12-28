"""Independent likelihood checks of the opening comparisons and copying joins."""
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
    rng=Random(8936)
    for i in range(384):
        M=Q(rng.randint(1,999),1000)
        x=Q(rng.randint(500,999),1000)
        if i%16==0:x=Q(1,2)
        if i%16==1:x=1-Q(1,2**28)
        z=Q(rng.randint(750 if i%4 else 10,999),1000)
        if i%16==2:z=Q(3,4)
        w=Q(rng.randint(625 if i%3 else 1,999),1000)
        if i%16==3:w=Q(5,8)
        if i%16==4:
            v=(1+x/2)/(2+M*M*x/2*(1-x/2))
            w=(v+z)/(2+M*M*v*(z-v))
        c,d,e=[Q(j,1000) for j in rng.sample(range(1,1000),3)]
        if d<e:d,e=e,d
        yield (x,z,w,c,d,e,M),[0,1,65536,262144][(i//8)%4]

def check(exe):
    if not __debug__: raise RuntimeError('enable assertions')
    inputs=list(rows())
    cases=[]
    for (x,z,w,c,d,e,M),r in inputs:
        cases.append(" ".join(map(str,[r]+[int(S*v) for v in (x,z,w,c,d,e,M*M)])))
    got=run([exe],input="\n".join(cases)+"\n",text=True,capture_output=True,check=True)
    lines=got.stdout.splitlines()
    assert len(lines)==len(inputs)
    direct=swaps=three=four=lost=0
    for ((x,z,w,c,d,e,M),r),line in zip(inputs,lines):
        ok,improves,m3,m4=map(int,line.split())
        a=tuple(v*M for v in (1,x,z,w,c,d,e))
        value=likelihood('0123456',a)[0]
        other=likelihood('1023456',a)[0]
        if other<value: lost+=1
        if ok:
            s=tuple(sorted(a))
            assert any(likelihood(u,s)[0]>value for u in ('3456','34562','345621','34652','346521','245631','235641'))
            direct+=1
        if improves:
            assert other>value
            swaps+=1
        if m3:
            A,B=moments(a)
            C,D=moments((a[1],a[0],a[2]))
            assert Q(m3,S)<= (C-A)/(M*(1-x))
            three+=1
            if m4:
                assert Q(m4,S)<= (D-B)/(2*w*M*M*(1-x))
                four+=1
    assert min(direct,swaps,three,four)>0
    print('[PASS]',len(inputs),'rational profiles,',direct,'direct,',swaps,'swap,',three,'third and',four,'fourth moment checks')
    a=tuple(Q(v,11000) for v in (1000,991,262,275,314,672,270))
    q,r=likelihood('0123456',a)
    u,t=likelihood('1023456',a)
    assert len(r)==len(t)==7 and q-u>Q(15337,10**9)
    assert likelihood('3456210',tuple(sorted(a)))[0]-q>Q(1911,10**6)
    print('[PASS] fully informative obstruction to a uniform opening exchange')
    eps=Q(1,10**11)
    c,d,e=Q(1,2)-eps,1-eps,Q(23,30)-2*eps
    for z in (Q(2,5),Q(17,20)):
        a=tuple(v/2 for v in (Q(1),Q(19,20),z,Q(23,25),c,d,e))
        assert len(likelihood('0123456',a)[1])==7 and 15*e<7*c+8*d
        for scale in (S,4*S):
            assert 23*scale//30<e*scale<23*scale//30+1
    print('[PASS] both rounding regression profiles at both dyadic precisions')

if __name__=='__main__':check(sys.argv[1])
