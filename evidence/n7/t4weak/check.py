"""Test secant enclosures and individual direct decisions with rational likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S=1<<26

def cases():
    rng=Random(31779)
    for j in range(144):
        M=Q(rng.randint(1,999),1000)
        a=Q(rng.randint(141,498),1000)
        b=Q(rng.randint(int(1000*a)+1,500),1000)
        if j%12==0: b=Q(1,2)
        x=Q(rng.randint(1,999),1000)*a
        h=Q(rng.randint(616,999),1000)
        l=Q(rng.randint(501,int(h*1000)-1),1000)
        if j%12==1: x=a-Q(1,10**9)
        if j%12==2: b=a+Q(1,10**9)
        if j%12==3: l=h-Q(1,10**9)
        if j%12==4: x=Q(1,8)
        if j%12==5: x=Q(1,10**9)
        if j%12==6: a,b,x=Q(9,64),Q(1,2),Q(1,16)
        for f in range(4):
            y,d=(a,b) if f&2 else (b,a)
            z,c=(h,l) if f&1 else (l,h)
            e=d if j%5==1 else d*Q(rng.randint(1,999),1000)
            yield f,(0,100,25000,500000)[j%4],(x,y,z,c,d,e,M*M),M

def test():
    if not __debug__:raise RuntimeError('assertions required')
    rows=list(cases())
    inp=''.join(' '.join(map(str,[f,w,*[int(a*S) for a in b]]))+'\n' for f,w,b,_ in rows)
    out=run([argv[1]],input=inp,capture_output=True,text=True,check=True).stdout.splitlines()
    assert len(rows)==len(out)
    wins=swaps=centers=0
    for (f,_,b,M),line in zip(rows,out):
        sec,win,skip,center,*boxes=map(int,line.split())
        assert not skip and all(lo<=a*S<=hi for a,lo,hi in zip(b,boxes[::2],boxes[1::2]))
        x,y,z,c,d,e,t=b
        A=tuple(M*v for v in (x,y,z,1,c,d,e))
        i=int(bool(f&2))
        order=list(range(7))
        old=likelihood(order,A)[0]
        order[i],order[5]=order[5],order[i]
        new=likelihood(order,A)[0]
        assert new-old>=(A[5]-A[i])*sec/(4*S),(b,sec)
        swaps+=sec>0
        if win or center:
            wins+=win
            centers+=center
            hi=sorted((2,4),key=A.__getitem__)
            def rival(k):
                tail=sorted({0,1,5}-{k},key=A.__getitem__,reverse=True)
                return likelihood([k,*hi,3,*tail],A)[0]
            assert max(map(rival,(0,1,5)))>old,b
            if center:assert rival(1)>old,b
    A=tuple(Q(i,1000) for i in (1,100,141,142,501,998,999))
    val=lambda o:likelihood(o,A)[0]
    old=val('0346521')
    assert old>max(map(val,['2346501','2346510']))+Q(47,10000)
    assert val('3456210')>old+Q(89,10000)
    print('[PASS]',len(rows),'secants,',swaps,'positive,',wins,'direct,',centers,'centered and exact swap obstruction')

if __name__=='__main__':test()
