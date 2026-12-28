"""Rational likelihood tests for the enclosed exchange quotient."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv

from n7.five_last.witnesses import likelihood


def profiles():
    rng = Random(7246738)
    for i in range(160):
        w = rng.choice([896,1021,rng.randrange(897,1018)])
        x = rng.randrange(513,w)
        c = rng.randrange(x+1,1024)
        d = rng.choice([2,8,512,rng.randrange(3,512)])
        y = rng.randrange(w+1,1024)
        m = rng.choice([1,1023,rng.randrange(2,1023)])
        yield x,y,w,c,d,rng.randrange(1,d),m


def check():
    assert __debug__
    pairs = []
    for row in profiles():
        other = list(row)
        if row[2]<1021:
            other[2] += 1
        if row[-1]<1023:
            other[-1] += 1
        pairs.append((row,other))
    def units(row):
        return [*(z*2**14 for z in row[:6]), row[-1]**2*16]
    data = ''.join(' '.join(str(h) for pair in zip(units(l),units(u)) for h in pair)+'\n'
                   for l,u in pairs)
    lines = check_output([argv[1]],text=True,input=data).splitlines()
    assert len(lines)==len(pairs)
    for pair,line in zip(pairs,lines):
        for row in pair:
            x,y,w,c,d,e,m = (Q(v,1024) for v in row)
            a = tuple(m*v for v in (x,y,w,c,d,e,1))
            gain = likelihood('0126345',a)[0]-likelihood('0162345',a)[0]
            assert gain>0 and int(line)*m*(1-w)<=2**25*gain
    print(f'[PASS] {2*len(lines)} exact exchanges and normalized lower bounds')


if __name__=='__main__':
    check()
