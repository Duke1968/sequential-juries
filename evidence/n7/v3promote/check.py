"""Independent likelihood integrations for third–fifth exchanges."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.five_last.witnesses import likelihood

S=1<<26
rng=Random(742818)

def profiles():
    for j in range(200):
        d,x=sorted(Q(i,256) for i in rng.sample(range(1,129),2))
        y,z,h=sorted(Q(i,256) for i in rng.sample(range(129,256),3))
        if 13*h<8:
            h=Q(7,8)
        r=Q(rng.randrange(1,257),256) if j%5 else Q(1)
        t=Q(rng.randrange(1,256),256)
        yield x,y,z,h,d,r,t
    for i in range(48):
        x=Q(rng.randrange(3590,3901),8192)
        y=Q(rng.randrange(4250,4551),8192)
        z=Q(rng.randrange(5750,6060),8192)
        h=z+Q(1,8192)
        d=x-Q(1,8192)
        r=Q(rng.randrange(247,257),256)
        yield x,y,z,h,d,r,Q(1,32)

def main():
    lines=[]; refs=[]
    for x,y,z,h,d,r,m in profiles():
        a=tuple(m*u for u in (x,y,z,1,h,d,d*r))
        old=likelihood('0123456',a)[0]
        new=likelihood('0143256',a)[0]
        if new<=old:
            assert max(likelihood(word,a)[0] for word in ('1243056','0243156'))>old
        lines.append(' '.join(str(int(u*S)) for u in (x,y,z,h,d,r,m*m)))
        refs.append(4*(new-old)/(m*(h-z)))
    rows=run([argv[1]],input='\n'.join(lines)+'\n',capture_output=True,check=True,text=True).stdout.splitlines()
    assert len(rows)==len(refs)
    for row,ref in zip(rows,refs):
        values=[Q(int(x),S) for x in row.split()]
        assert len(values)==3 and max(values)<=ref
    print('[PASS] v3promote',len(refs),'likelihood comparisons,',3*len(refs),'secant tests')

if __name__=='__main__':
    main()
