"""Exact audit for the decreasing final triple."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S=1<<26


def cases():
    gen=Random(74737)
    for j in range(270):
        M=(Q(1,1000), Q(gen.randint(1,63),64), Q(999999,10**6))[j%3]
        a=Q(gen.randint(44,63),64)
        b=Q(gen.randint(35,43),64)
        if j%7==0:
            a,b=Q(63,64),Q(62,64)
        x,y=(a,b) if (j//3)%2 else (b,a)
        U=(x/2+y)/(2+M*M*x/2*(y-x/2))
        s=(1-U)/(2-M*M*U*(1+U))
        w=s+(Q(1,2)-s)*(0,1,Q(1,10**6),Q(7,13),Q(11,13))[j%5]
        c=(Q(1,2), Q(1,2)-Q(1,10**7), Q(1,2)+Q(1,10**7),
           Q(gen.randint(2,100),128), Q(999,1000), (1+U)/(2+M*M*U*(1-U)))[(j//5)%6]
        d=c*Q(gen.randint(7,99),100)
        e=d*Q(gen.randint(2,99),100)
        yield M,(x,y,1,w,c,d,e)


def test():
    if not __debug__:
        raise RuntimeError('assertions disabled')
    stream=[]
    tests=[]
    for M,order in cases():
        x,y,one,w,c,d,e=order
        actual=tuple(a*M for a in order)
        sorted_order=sorted(range(7),key=order.__getitem__)
        ado=''.join(str(sorted_order[int(v)]) for v in '3456210')
        first=likelihood('012',actual)[0]
        old=likelihood('0123456',actual)[0]
        alt=likelihood('3012456',actual)[0]
        best=likelihood(ado,actual)[0]
        for pad in (0,S//1024,S//64):
            box=[]
            for k,z in enumerate((x,y,w,c,d,e,M*M)):
                lo=max(1 if k==3 else 0,int(S*z)-pad)
                hi=min(S//2 if k==2 else S,-(-S*z//1)+pad)
                box.extend((lo,int(hi)))
            stream.append(' '.join(map(str,box)))
            tests.append((actual,4*c*(alt-old)/M,(best-first)/M,(old-first)/M))
    proc=run([argv[1]],input='\n'.join(stream)+'\n',text=True,capture_output=True,check=True)
    rows=proc.stdout.splitlines()
    assert len(rows)==len(tests)
    wins=[0,0]
    for row,(witness,ext,gain,pending) in zip(rows,tests):
        a,b,c=map(int,row.split())
        assert Q(a,S)<=ext and Q(b,S)<=gain and Q(c,S)>=pending, witness
        wins[0]+=a>0
        wins[1]+=b>c
    assert min(wins)>0
    print('[PASS]',len(rows),'ordered boxes and three likelihood bounds per box, strict insertions',*wins)


if __name__=='__main__':
    test()
