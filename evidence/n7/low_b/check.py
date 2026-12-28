"""Direct state-likelihood checks for the ratio cut and tie equality."""
from fractions import Fraction as Q
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint,rho

def check():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(7456)
    count=live=boundary=opening=0
    def test(a,b,x,c,y,p,C):
        nonlocal count,live,boundary,opening
        row=a,b,x,c,y,p,C
        assert 0<a<b<x<c<y<p<C<1 and C>=2*p and 20*b<=17*c
        K=lambda v,h:(v+h)/(2+v*(h-v))
        r=K(-K(K(-x/2,y),p),C)
        vals=[joint(row,o) for o in ('2456310','2456130')]
        assert vals==[rho(row,o) for o in ('2456310','2456130')]
        assert vals[0]>=vals[1] and (b<=r or vals[0]>vals[1]),row
        count+=1
        live+=b>r
        boundary+=20*b==17*c
        opening+=b==r

    for _ in range(230):
        p=rng.choice([Q(1,10**5),Q(1,10),Q(2,5)])
        c=rng.choice([Q(7,8),Q(99,100),Q(999,1000)])*p
        y=(c+p)/2
        b=rng.choice([Q(17,20),Q(17,20),Q(17,20)-Q(1,10**7),Q(4,5),Q(1,8)])*c
        a=b*Q(rng.choice([1,900,999]),1000)
        x=b+(c-b)*Q(rng.choice([1,500,999]),1000)
        C=p*rng.choice([Q(2),Q(2),Q(21,10),Q(239,100)])
        test(a,b,x,c,y,p,C)
    for p in (Q(1,10000),Q(1,8),Q(1,4)):
        x,c,y=9*p/10,19*p/20,99*p/100
        K=lambda v,h:(v+h)/(2+v*(h-v))
        r=K(-K(K(-x/2,y),p),2*p)
        for j in (-1,0,1):
            b=r+p*j/10**8
            test(b/3,b,x,c,y,p,2*p)
    assert live and boundary and opening==3
    print('[PASS]',count,'exact low-ratio comparisons,',live,'live in a tie,',boundary,'on 17/20 and',opening,'at the copying cut')

if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
