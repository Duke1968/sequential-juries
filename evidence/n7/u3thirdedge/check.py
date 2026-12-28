"""Joint-likelihood checks of both secants and limits on broader exchanges."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S=1<<24

def score(A,order='0123456'):
    return likelihood(order,A)[0]

def witness():
    A=tuple(Q(v,50000) for v in (4300,5001,10000,9999,5002,2880,2870))
    assert min(score(A)-score(A,p) for p in ('4123056','1423056','1432056'))>Q(8,10**5)
    assert score(A,'0132456')-score(A)>Q(5,10**7)
    B=tuple(Q(v,1000) for v in (2,99,100,51,52,29,14))
    assert score(B)-score(B,'0132456')>Q(5,10**4)
    assert score(B,'4123056')-score(B)>Q(5,10**4)

def cases():
    rng=Random(55691)
    for i in range(320):
        x=rng.randint(2016,2048)
        y=rng.randint(2048,4095)
        c=rng.randint(2049,2080)
        w=rng.randint(3584,4095)
        d=rng.randint(2,2048)
        e=rng.randint(1,d-1)
        m=rng.randint(1,4095)
        if i%9==1:x,c=2048,2049
        if i%9==2:w=4095
        if i%9==3:y=4095
        if i%9==4:m=1
        if i%9==5:d=e=2048
        if i%9==6:e=d=1
        if i%9==7:m=4095
        if i%9==8:y=2048
        M=Q(m,4096)
        A=tuple(Q(v,4096)*M for v in (x,y,4096,w,c,d,e))
        pad=(0,50,1024,16384)[i%4]
        yield A,[v*4096 for v in (x,y,w,c,d,e)]+[m*m,pad]

def main():
    if not __debug__:raise RuntimeError('assertions required')
    witness()
    rows=list(cases())
    data=''.join(' '.join(map(str,row))+'\n' for _,row in rows)
    ans=run([argv[1]],input=data,text=True,capture_output=True,check=True).stdout.splitlines()
    assert len(ans)==len(rows)
    for (A,_),line in zip(rows,ans):
        f,m=map(int,line.split())
        old=score(A)
        s=score(A,'4123056')-old
        g=score(A,'0132456')-old
        assert 4*S*s>=(A[4]-A[0])*f,A
        assert 2*S*S*g>=(A[2]-A[3])*m,A
        assert max(s,g)>0,A
    print('[PASS]',2*len(rows),'independent secants and two broader exchange obstructions')

if __name__=='__main__':main()
