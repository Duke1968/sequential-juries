"""Independent rational checks of the interval exchange bound and fixed rivals."""
from fractions import Fraction as Q
from random import Random
from sys import argv
from subprocess import run
from n7.five_last.witnesses import likelihood

S=1<<24

def cases():
    rng=Random(572118)
    for j in range(330):
        M=Q(rng.randint(1,9999),10000)
        x=Q(rng.randint(10,999),1000)
        r=Q(rng.randint(501,999),1000)
        z=Q(rng.randint(616,999),1000)
        if j%11==0:r=Q(1,2)
        elif j%11==1:r=1-Q(1,2**38)
        elif j%11==2:z=Q(8,13)
        elif j%11==3:x=Q(1,4)
        elif j%11==4:x=Q(1,2)
        elif j%11==5:z=1-Q(1,2**37)
        elif j%11==6:x,z=Q(7,8),Q(7,8)*(1+2*r)/4/(1+M*M*Q(49,64)*(2*r-1)/8)
        a,b,c=sorted(Q(n,1000) for n in rng.sample(range(10,490),3))
        c=max(c,Q(1,4)+Q(1,100))
        if j%11==7:c=Q(1,2)
        b=min(b,(7*a+8*c)/15-Q(1,10000000))
        f,g,h=[(c,b,a),(b,c,a),(a,c,b)][j%3]
        if j%11==8:
            x=max(x,Q(3,4))
            if j%3==0:f=Q(5,8)
            else:g=Q(5,8)
        elif j%11==9 and j%3==1:
            x=max(x,Q(7,8))
            z=max(z,Q(3,4))
            g=Q(99,100)
        box=(x,r,z,f,g,h,M*M)
        yield j%3,(0,8,1000,48000)[j%4],box,M

def test():
    if not __debug__:raise RuntimeError("assertions required")
    rows=list(cases())
    query=''.join(' '.join(map(str,[k,width,*[int(a*S) for a in b]]))+'\n' for k,width,b,M in rows)
    reply=run([argv[1]],input=query,text=True,capture_output=True,check=True).stdout.splitlines()
    assert len(rows)==len(reply)
    direct=swap=0
    for (_,_,b,M),ans in zip(rows,reply):
        sec,win,*bounds=map(int,ans.split())
        assert all(lo<=u*S<=hi for u,lo,hi in zip(b,bounds[::2],bounds[1::2])),b
        x,r,z,c,d,e,t=b
        A=tuple(M*h for h in (x,x*r,z,1,c,d,e))
        old=likelihood('0123456',A)[0]
        new=likelihood('1023456',A)[0]
        assert new-old>=M*(1-r)*sec/(2*S),(b,sec)
        swap+=sec>0
        if win:
            B=sorted(A)
            assert old<max(likelihood(o,B)[0] for o in ('3456','345621','346521','245631')),b
            direct+=1
    print('[PASS]',len(rows),'rational secants and enclosures,',swap,'strict swaps,',direct,'fixed rivals')
    # Extend the six_fourinc obstruction to seven informative ballots.
    sample=tuple(Q(n,10**6) for n in (100,97,80000,100000,69909,10000,5000))
    old,I=likelihood('0123456',sample)
    new,J=likelihood('1023456',sample)
    ado=likelihood('3456210',sorted(sample))[0]
    assert len(I)==len(J)==7 and ado>old>new
    print('[PASS] exact seven-informative obstruction to unrestricted first-pair reversal')

if __name__=='__main__':test()
