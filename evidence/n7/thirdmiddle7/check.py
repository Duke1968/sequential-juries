"""Conditional 3–4 exchange at a high fourth ability."""
from random import Random
from subprocess import check_output
from sys import argv
from n7.q2top.check import D, gap
from n7.thirdlate7.check import cases, require

def high(exe):
    rng = Random(614152)
    refs,rows = [],[]
    for i in range(420):
        m = 2*(i%2)
        a = rng.randrange(1495,3072) if m else rng.randrange(512,1820)
        w = 4095 if i%3==0 else rng.randrange(3584,4096)
        c = rng.randrange(2051,w)
        d = rng.randrange(2049,c)
        e = rng.randrange(1,d)
        j = 63 if i%5==0 else rng.randrange(1,64)
        b = [a,w,c,d,e,j*j]
        rows.append(' '.join(map(str,[m,0,1,*b])))
        refs.append(gap(b,j,m)*D/(D-w))
    out = check_output([exe],input='\n'.join(rows)+'\n',text=True).splitlines()
    require(len(out)==len(refs),'high rows')
    for i,(line,v) in enumerate(zip(out,refs)):
        s,k = map(int,line.split())
        require(k<=s*v,f'high {i}')
    print(f'[PASS] {len(rows)} exact conditional third–fourth secants')

if __name__=='__main__':
    cases('middle',argv[1])
    high(argv[2])
