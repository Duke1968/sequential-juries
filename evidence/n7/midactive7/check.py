"""Check the active exchange independently by integrating chronological likelihoods."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random
from subprocess import check_output
from sys import argv

from n7.five_last.witnesses import likelihood

S = 1 << 24


def cases():
    # All 80 all-high rank patterns and the 40 with a weak terminal.
    for x,y,z,c,d,e in permutations(range(6)):
        if x<y and z<y and e<min(c,d):
            for b in (3990,0) if e==0 else (3990,):
                tail = 1 if b==0 else b+e
                h = [Q(3990+k,4096) for k in (x,y,z,c,d)]
                yield (*h,Q(tail,4096),Q(13+x,20))
    rng=Random(455281)
    for n in range(320):
        y=Q(rng.randrange(870,1024),1024)
        x=Q(rng.randrange(550,860),1024)
        c,d=(Q(v,1024) for v in rng.sample(range(514,1024),2))
        e=(Q(1,2),min(c,d)-Q(1,2**20),Q(1,2**20),Q(rng.randrange(1,510),1024))[n%4]
        m=(Q(1,1024),Q(1023,1024),Q(1,2),Q(rng.randrange(1,1024),1024))[n//4%4]
        k=(y+x/2)/(2+m*m*x/2*(y-x/2))
        z=(k,k+Q(1,2**19),y-Q(1,2**20),k+(y-k)*Q(rng.randrange(1,1024),1024))[n//16%4]
        yield x,y,z,c,d,e,m


def check():
    assert __debug__
    rows, refs = [], []
    ties=0
    for i,(x,y,z,c,d,e,M) in enumerate(cases()):
        k=(y+x/2)/(2+M*M*x/2*(y-x/2))
        assert Q(1,2)<x<y and Q(1,2)<z<y and e<min(c,d) and k<=z
        ties+=k==z
        a=tuple(M*h for h in (x,y,z,1,c,d,e))
        s=likelihood("0213456",a)[0]-likelihood("0123456",a)[0]
        assert s>0
        refs.append(2*s/(M*(1-z/y)))
        for_box=(x/(2*y),y,z/y,c,d,e,M*M)
        rows.append(' '.join(map(str,[0 if i%3 else S//8192,*[int(S*v) for v in for_box]])))
    lines=check_output([argv[1]],input='\n'.join(rows)+'\n',text=True).splitlines()
    assert len(lines)==len(refs)==440 and ties==80
    for line,r in zip(lines,refs):
        assert Q(int(line),S)<=r
    print(f'[PASS] {len(refs)} active exchanges with exact normalized bounds, {ties} clipping equalities')


if __name__=='__main__':
    check()
