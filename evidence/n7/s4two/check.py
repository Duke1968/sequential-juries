"""Compare interval lower bounds to independent rational likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S=1<<24

def points():
    rand=Random(734289)
    for j in range(240):
        x=Q(rand.randint(290,500),1000)
        r=Q(rand.randint(500,999),1000)
        z=Q(rand.randint(501,997),1000)
        c=Q(rand.randint(max(int(1000*z)+1,616),999),1000)
        d=Q(rand.randint(1,500),1000)
        e=d*Q(rand.randint(1,1000),1000)
        M=Q(rand.randint(1,999),1000)
        if j%9==1: x=Q(1,2)
        if j%9==2: e=d
        if j%9==3: r=Q(1,2)
        if j%9==4: r=1-Q(1,10**7)
        if j%9==5: c=Q(9999,10000)
        if j%9==6: M=Q(9999,10000)
        if j%9==7: M=Q(1,10**5)
        if j%9==8: d=e=Q(1,10**7)
        for a,b in [(z,c),(c,z)]:
            yield (0,64,2000,65536)[j%4],(x,r,a,b,d,e,M*M),M

def test():
    if not __debug__: raise RuntimeError("assertions required")
    rows=list(points())
    query=''.join(' '.join(map(str,[width,*[int(a*S) for a in b],int(b[2]>b[3])]))+'\n' for width,b,M in rows)
    out=run([argv[1]],input=query,text=True,capture_output=True,check=True).stdout.splitlines()
    assert len(rows)==len(out)
    wins=swaps=0
    for (_,b,M),ans in zip(rows,out):
        sec,win,*bounds=map(int,ans.split())
        assert all(lo<=a*S<=hi for a,lo,hi in zip(b,bounds[::2],bounds[1::2])),b
        x,r,z,c,d,e,t=b
        A=tuple(M*h for h in (x,x*r,z,1,c,d,e))
        old=likelihood('0123456',A)[0]
        new=likelihood('1023456',A)[0]
        assert new-old>=M*(1-r)*sec/(2*S),(b,sec)
        swaps+=sec>0
        if win:
            wins+=1
            rivals=[]
            for i in (0,1,5):
                tail=sorted((k for k in (0,1,5) if k!=i),key=A.__getitem__,reverse=True)
                order=[i,*sorted((2,4),key=A.__getitem__),3,*tail]
                rivals.append(likelihood(order,A)[0])
            assert old<max(rivals),b
    print('[PASS]',len(rows),'exact secant bounds,',swaps,'positive bounds,',wins,'direct decisions')

if __name__=='__main__': test()
