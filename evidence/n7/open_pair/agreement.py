"""Rational checks of the active-suffix agreement lemma."""
from fractions import Fraction as Q
from random import Random
import sys
from check import terminal


def scalars():
    u=Q(35,192)
    assert Q(1,2)-Q(23,56)+Q(11,64)-Q(23,128)>0
    assert Q(13,32)*Q(1,8)<(Q(1,8)+Q(1,16))/3
    assert (1+Q(7,16))**3/4>Q('.74')
    assert (1+Q(7,16))**2/4>Q(9,32)
    for w in [u,Q(7,8)]:
        assert (Q(15,8)-w/2)**2/4>Q(5,8)*(Q(1,8)+w/2)/w
    assert (Q(15,8)-u/2)**2/4>Q('.79')
    assert (Q(15,8)-u/2)**3/8>Q('.60')
    for w in [Q(0),u]:
        assert Q('.79')*w*w+Q('.60')*(u*u-w*w)>w*Q(5,8)*(Q(1,8)+w/2)
    assert Q(1,2)-((1-3*Q(7,16)**2)/3+Q(1,18*16))/4>Q('.46')
    assert Q(8,7)-2*Q('.46')/(Q(2,3)*(1-Q(7,16)))<-Q('1.3')
    assert (32+4*Q('1.3'))/13>Q('2.6') and Q('2.6')*Q('.46')>Q(8,7)
    for t in [Q(0),Q(1,3)]:
        l=(1+t)**2/4
        assert (1+l+l*l)/4<=Q('.33')+Q('.35')*t
        assert (2+4*t)*(Q('.33')+Q('.35')*t)<=Q('.66')+Q('2.5')*t
        assert 4*(Q('.33')+Q('.35')*t)*Q(1,8)**2<Q('.028')
        assert 2*u-(Q('.66')+Q('2.5')*t)*(Q(1,8)+u/2)**2-Q(21,64)*(1-Q('1.5')*t)-Q('.084')*t*u>0
    assert Q('.74')/2*Q(5,12)**2>Q('.06')


def run():
    scalars()
    rng=Random(36354)
    n=active=0
    for i in range(200):
        C=rng.choice([Q(7,4),Q(2),Q(rng.randint(1750,1999),1000)])
        p=rng.choice([Q('.00001'),Q('.3'),(1-Q(1,10**6))/C])
        t=p*p
        Y=rng.choice([Q('.625001'),Q('1'),Q('.05')])
        z=rng.choice([Q('.19'),Q('.625001'),Q('.95'),Q(1),Q(rng.randint(1,999),1000)])
        if max(Y,z)<=Q(5,8):z=Q(1)
        X=rng.choice([Q('.50001'),Q('.85'),Q('.9999')])
        a=2*Y*(1+X+X*X)/((1+X)*(8-t*Y*Y*(1+X*X)))
        K=lambda v,b:(v+b)/(2+t*v*(b-v)) if abs(v)<b else max(0,v)
        U=K(X*Y/2,Y)
        f=K(-Y/2,X*Y)
        cut=K(-K(f,z),C)
        for c in [Q(1),min(Q(1),cut+Q(1,10**8))]:
            d=Q(1) if c<1 else Q('.999')
            e=d*rng.choice([Q('.001'),Q('.6'),Q('.9999')])
            seq=(z,C,c,d,e)
            h=lambda v:terminal(seq,t,v,2)-Q('.03')*v*v
            r=rng.choice([Q(1,2),Q('.9999'),Q('.001')])
            assert h(a*r+(1-r)*U)<=r*h(a)+(1-r)*h(U),(seq,a,U,t)
            n+=1
            active+=max(c,d)>C/2
    print('[PASS] agreement scalar bounds,',n,'rational Jensen tests,',active,'above the suffix cutoff')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('assertions disabled')
        run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
