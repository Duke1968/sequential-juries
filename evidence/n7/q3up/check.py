"""Rational likelihood checks for a high fifth voter with weak first and sixth."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.five_last.witnesses import likelihood

S=1<<26

def gain(a,word):
    return likelihood(word,a)[0]

def obstruction():
    a=tuple(Q(k,10000) for k in (400,501,502,1000,999,401,285))
    old=gain(a,'0123456')
    assert gain(a,'5123406')+Q(1,5000000)<old
    assert max(gain(a,k) for k in ('0143256','1243506'))>old+Q(9,10000)

def profiles():
    rng=Random(6635814)
    for j in range(320):
        y,z,c=sorted(rng.sample(range(513,1024),3))
        if 13*c<8192:
            c=896
        d=rng.randrange(257,513)
        x,e=rng.sample(range(1,d),2)
        if j%4==0:
            x=d-1
            e=rng.randrange(1,x)
        if j%4==1:
            e=d-1
            x=rng.randrange(1,e)
        m=Q(rng.randrange(1,1024),1024)
        yield x,y,z,c,d,e,m

def main():
    if not __debug__:
        raise RuntimeError('enable assertions')
    obstruction()
    rows=[];expected=[];weaker=0
    for x,y,z,c,d,e,m in profiles():
        a=tuple(m*v/1024 for v in (x,y,z,1024,c,d,e))
        weaker+=x<e
        old=gain(a,'0123456')
        assert any(gain(a,k)>old for k in ('0143256','1243506','0243156','5243106','5123406'))
        r=Q((S*e)//d,S)
        a=(*a[:6],r*a[5])
        p=gain(a,'0123456')
        promo=4*(gain(a,'0143256')-p)/(a[4]-a[2])
        first=4*(gain(a,'5123406')-p)/(a[5]-a[0])
        rows.append(' '.join(map(str,[*(i*(S//1024) for i in (x,y,z,c,d)),int(S*r),int(S*m*m)])))
        expected.append((promo,first,x))
    results=check_output([argv[1]],input='\n'.join(rows)+'\n',text=True).splitlines()
    assert len(results)==len(expected)
    for line,(promo,_,_) in zip(results,expected):
        values=[Q(int(i),S) for i in line.split()]
        assert len(values)==3 and max(values)<=promo
    n=0
    if len(argv)>2:
        results=check_output([argv[2]],input='\n'.join(rows)+'\n',text=True).splitlines()
        assert len(results)==len(expected)
        for line,(_,first,x) in zip(results,expected):
            if x>=256:
                assert Q(int(line),S)<=first
                n+=1
    print('[PASS] q3up',len(rows),'rational profiles,',weaker,'weakest openers,',
          3*len(rows),'third-fifth bounds,',n,'first-sixth bounds and one reversal obstruction')

if __name__=='__main__':
    main()
