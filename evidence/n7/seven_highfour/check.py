"""Rational audit of exchange, truncation and box endpoints in the high sector."""
from random import Random
from subprocess import run
from fractions import Fraction as Q
from sys import argv
from n7.seven_adjacent.check import moments,likelihood,S

def cases():
    rng=Random(92793)
    for i in range(600):
        M=Q(rng.randint(1,999),1000)
        x=Q(rng.randint(250,999),1000)
        z=Q(rng.randint(5000,5999),6000)
        w=Q(rng.randint(3750,5999),6000)
        if i%9==0:z=Q(5,6)
        if i%9==1:z=1-Q(1,2**36)
        if i%9==2:w=Q(5,8)
        if i%9==3:x=Q(1,4)
        if i%9==4:x=1-Q(1,2**32)
        if i%9==5:
            u=(1+x/2)/(2+M*M*x/2*(1-x/2))
            w=max(Q(5,8),(z+u)/(2+M*M*u*(z-u)))
        if 6*min(x,w)>=5:
            if i%2:x=Q(5,6)-Q(1,10**10)
            else:w=Q(5,6)-Q(1,10**10)
        u,v,f=sorted(Q(n,1000) for n in rng.sample(range(1,1000),3))
        c,d,e=[(f,v,u),(v,f,u),(u,f,(7*u+8*f)/15-Q(1,10**10))][i%3]
        yield (i%3,(0,1,1<<14,1<<17)[i%4],(x,z,w,c,d,e,M*M),M)

def test():
    if not __debug__:raise RuntimeError('enable assertions')
    rows=list(cases())
    raw=''.join(' '.join(str(h) for h in [s,r,*[int(q*S) for q in b]])+'\n' for s,r,b,M in rows)
    result=run([argv[1]],input=raw,text=True,capture_output=True,check=True).stdout.splitlines()
    assert len(result)==len(rows)
    swaps=direct=0
    for (_,_,b,M),res in zip(rows,result):
        swap,rank,lower,*box=map(int,res.split())
        assert len(box)==14 and all(box[2*j]<=S*h<=box[2*j+1] for j,h in enumerate(b))
        x,z,w,c,d,e,_=b
        a=tuple(M*h for h in (x,1,z,w,c,d,e))
        v=likelihood('0123456',a)[0]
        if swap:
            assert likelihood('0213456',a)[0]>v
            swaps+=1
        if rank:
            ordered=tuple(sorted(a))
            assert any(likelihood(s,ordered)[0]>v for s in ('3456','345621','346521','245631'))
            direct+=1
        d2=moments((a[0],a[2],a[1]))[1]-moments(a)[1]
        assert 0<Q(lower,S)<=d2/(2*w*M*M*(1-z))
    assert min(swaps,direct)>0
    print('[PASS]',len(result),'moment and containment checks,',swaps,'exchanges,',direct,'prefix comparisons')

if __name__=='__main__':test()
