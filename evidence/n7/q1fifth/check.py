"""Independent exact checks with three high voters after ballot two."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv

from n7.q2sixlow import check as low
from n7.v3b1.check import coords, S
from n7.five_last.witnesses import likelihood


def boxes(rng):
    for i in range(98):
        k=i%7
        e=rng.randrange(513,710)
        a=rng.choice([1,64,470,510])
        row=[rng.randrange(513,1022),rng.randrange(513,1022),rng.randrange(513,895),
             a,rng.randrange(e+2,1023),e,rng.randrange(1,1023)]
        other=row[:]
        other[k]+=1
        data=[k,1,0]+[v for pair in zip(coords(row),coords(other)) for v in pair]
        data+=[0,1,2,4,5,3]
        yield [Q(z,1024) for z in row],[Q(z,1024) for z in other],data


def upper(rng):
    rows=[]
    for i in range(96):
        c=rng.randrange(514,1024)
        row=[rng.randrange(513,1024),rng.randrange(513,1024),rng.randrange(896,1024),
             rng.randrange(65,513),c,rng.randrange(513,c),rng.randrange(1,1024)]
        if i<8:
            row=[513+i,529+i,1023,510-i,541+i,524+i,1+i]
        rows.append(row)
    data=''.join(' '.join(str(v) for v in coords(r) for _ in range(2))+'\n' for r in rows)
    lines=check_output([argv[2]],input=data,text=True).splitlines()
    assert len(lines)==len(rows)
    sorts=swaps=0
    for r,line in zip(rows,lines):
        l,h,j,k,_,_,s,g=map(int,line.split())
        m=Q(r[-1],1024)
        a=tuple(m*z/1024 for z in [*r[:-1],1024])
        def score(o):
            return S*(4*(likelihood(o,a)[0]-Q(1,2))/m-1)
        old=score('0162345')
        assert l<=old<=h and j<=score('1246035')<=k
        if s:
            assert score('0162453')>old
            sorts+=1
        if g:
            assert score('0126345')>old
            swaps+=1
    assert sorts and swaps
    print(f'[PASS] {len(rows)} exact upper profiles, {sorts} suffix and {swaps} middle exchanges')


if __name__=='__main__':
    rng=Random(65071)
    low.cases=lambda:boxes(rng)
    low.main()
    upper(rng)
