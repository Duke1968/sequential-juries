"""Check the interval components against independent whole-path sums."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv
from n7.seven_lowfour.check import exact

def samples():
    rnd=Random(290)
    for k in range(1500):
        x=Q(rnd.randint(24,96),96) if k%4 else Q(1,4)
        z=Q(rnd.randint(80,96),96) if k%5 else Q(5,6)
        t=Q(rnd.randrange(97),96) if k%7 else Q(1)
        w=Q(rnd.randint(48,60),96) if k%3 else Q(5,8)
        c,d,e=sorted([Q(rnd.randrange(97),96) for _ in range(3)],reverse=True)
        if k%13==0:c=d=e=w
        if k%11==0:x=z=t=Q(1)
        if k%7==0:c,d,e=x,Q(1,4),Q(1,8)
        if k%2==0 and k%3==1:c,d=d,c
        if k%3==2:c,d,e=e,c,d
        if c<e and 15*e>7*c+8*d:e=(7*c+8*d)/15
        if k%17==0:w=Q(1,2)
        yield x,z,w,c,d,e,t

def main():
    S=2**24
    rng=Random(729)
    cases=[]
    for p in samples():
        x,z,w,c,d,e,t=p
        seq=0 if c>=d else 1 if c>=e else 2
        row=[seq]
        for v,(lo,hi) in zip(p,[(S//4,S),(5*S//6,S),(S//2,5*S//8)]+[(0,S)]*4):
            r=0 if rng.randrange(2) else S//rng.randint(10,80)
            row.extend([max(lo,int(v*S)-r),min(hi,-int(-v*S//1)+r)])
        cases.append((p,row))
    data=''.join(' '.join(map(str,row))+'\n' for p,row in cases)
    child=run([argv[1]],input=data,text=True,capture_output=True,check=True)
    rows=child.stdout.splitlines()
    assert len(rows)==len(cases)
    for (p,row),out in zip(cases,rows):
        assert out!='skip'
        x,z,w,c,d,e,t=p
        U=(1+x/2)/(2+t*x/2*(1-x/2))
        assert (z+U)/(2+t*U*(z-U))>=Q(205,324)>w
        a,old,cap,b=[Q(int(v),4*S) for v in out.split()]
        A,O,B=exact(*p)
        assert a<=A and O<=min(old,cap) and b<=B
    print('[PASS]',len(cases),'exact insertion and continuation comparisons')
if __name__=='__main__':main()
