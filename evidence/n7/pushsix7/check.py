"""Check conditional values, integrated slopes and complete-order exchanges."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random
from subprocess import check_output
from sys import argv

from n7.five_last.witnesses import likelihood

S=1<<26


def score(row,lead,swap):
    v,z,h,c,e,M=row
    order=(h,1,c,z,e) if swap else (z,1,c,h,e)

    def walk(k,p,q,n):
        if n==4:
            return p
        if 2+k-n==4:
            return q
        a=M*order[k]
        s=max(-1,min(1,(q-p)/((p+q)*a)))
        m=(1-s)*Q(1,2)
        b=a*(1-s*s)/4
        return ((walk(k+1,p*(m+b),q*(m-b),n+1) if s<1 else 0)+
                (walk(k+1,p*(1-m-b),q*(1-m+b),n) if s>-1 else 0))
    prob=walk(0,(1+v*M)/2,(1-v*M)/2,1+lead//2)
    return 4*(prob-Q(1,2))/M-1-v*v


def cases():
    rng=Random(618762)
    for m in (0,2):
        for i in range(144):
            x,y,z,h=sorted(rng.sample(range(514,1022),4))
            if i%4==0:
                h=z+1
            c=rng.randrange(513,1023)
            e=rng.choice([1,512,min(c,h)-1,rng.randrange(1,min(c,h))])
            M=Q(rng.choice([1,1023,rng.randrange(1,1024)]),1024)
            x,y,z,h,c,e=(Q(j,1024) for j in (x,y,z,h,c,e))
            s=x/2 if m else -x/2
            v=(y+s)/(2+M*M*s*(y-s))
            row=(Q(int(S*v),S),z,h,c,e,M)
            yield m,row,tuple(a+Q(rng.randrange(1,4),8192) for a in row)


def main():
    assert __debug__
    pairs=list(cases())
    def scaled(r):
        return [int(S*a) for a in (*r[:-1],r[-1]**2)]
    data=''.join(f'{m} '+' '.join(str(v) for p in zip(scaled(l),scaled(h)) for v in p)+'\n'
                 for m,l,h in pairs)
    lines=check_output([argv[1]],input=data,text=True).splitlines()
    assert len(pairs)==len(lines)
    for (lead,l,h),line in zip(pairs,lines):
        a,b,c,d,L,H,dx=map(int,line.split())
        gaps=[]
        for row in (l,h):
            p=S*score(row,lead,False)
            q=S*score(row,lead,True)
            assert a<=p<=b and c<=q<=d
            gaps.append(q-p)
            assert q-p>=dx*(row[2]-row[1])
        assert L<=gaps[1]-gaps[0]<=H
    n=0
    for x,y,z,c,d,e in permutations(range(6)):
        if x<y<z<d and e<min(c,d):
            for weak in ([1,512,870] if e==0 else [870]):
                for M in (Q(1,1000),Q(2,3),Q(999,1000)):
                    v=tuple(M*(870+i if i else weak)/1024 for i in (x,y,z,c,d,e))
                    a=(*v[:3],M,*v[3:])
                    gap=likelihood('0153426',a)[0]-likelihood('0123456',a)[0]
                    assert 4*gap/M>(v[4]-v[2])/(1024*M)
                    n+=1
    print(f'[PASS] {len(pairs)} conditional derivative boxes, {n} exact complete exchanges')


if __name__=='__main__':
    main()
