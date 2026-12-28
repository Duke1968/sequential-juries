"""Test both assignment changes against conditional likelihoods."""
from fractions import Fraction as Q
from random import Random
from pathlib import Path
from subprocess import check_output
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho,joint

def rows():
    r=Random(3564120)
    for i in range(300):
        M=Q((1,181,512,890,1023)[(i//10)%5],1024)
        w=Q((833,845,863,864,865,895,896,928,995,1022)[i%10],1024)
        y=w+Q(r.randint(1,1023-int(1024*w)),1024)
        tail=sorted(r.sample(range(1,512),4))
        if i%4==0:tail[3]=512
        a,b,x,c=(Q(v,1024) for v in tail)
        if i%3:x,c=c,x
        for f,g in ((b,c),(c,b)):
            yield M,(x,y,Q(1),w,f,g,a)

def check(path):
    if not __debug__:raise RuntimeError('assertions disabled')
    points=[]
    sec=[]
    S=1<<24
    for M,old in rows():
        x,y,_,w,f,g,a=old
        if 32*w>=27:
            new=(x,w,Q(1),y,f,g,a)
            points.append([int(v*S) for v in (x,y,w,f,g,a,M*M)])
        else:
            new=(x,w,y,Q(1),max(f,g),min(f,g),a)
        table=sorted(old)
        ab=tuple(v*M for v in table)
        def value(seq):
            order=''.join(str(table.index(i)) for i in seq)
            z=rho(ab,order)
            assert joint(ab,order)==z
            return z
        d=value(new)-value(old)
        assert d>0
        if 32*w>=27:sec.append(2*d/(M*(y-w)))
    buf=''.join(' '.join(map(str,row))+'\n' for row in points)
    vals=[int(v) for v in check_output([path],input=buf,text=True).split()]
    assert len(vals)==len(sec) and all(Q(u,S)<=d for u,d in zip(vals,sec))
    print('[PASS] 600 paired likelihood checks including',len(vals),'secant bounds')
    a=tuple(Q(k,10**8) for k in (85953,85968,85975,499996,812501,812521,1000000))
    i,j,k='3564120','3465120','3456210'
    assert all(joint(a,o)==rho(a,o) for o in (i,j,k))
    assert rho(a,i)>rho(a,j)+Q(67,10**12)
    assert rho(a,k)>rho(a,i)+Q(18,10**6)
    print('[PASS] second-fourth swap failure below 27/32 with strict fourth-place improvement')

if __name__=='__main__':check(sys.argv[1])
