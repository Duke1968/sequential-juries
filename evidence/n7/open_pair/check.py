"""Exact diagnostics for the pair comparison with a frozen suffix on confirmation."""
from fractions import Fraction as Q
from random import Random
import sys


def terminal(seq,t,v,a):
    """Scaled continuation above chance after two votes, apart from a constant."""
    def rec(i,u,w,l):
        if w==4 or l==4:
            return u/2 if w==4 else -u/2
        b=seq[i]
        if abs(u)>=b:
            return rec(i+1,u,w+(u>0),l+(u<0))
        val=0
        for j in (-1,1):
            r=j*u
            D=2+t*r*(b-r)
            val+=(b+r)*D/(4*b)*rec(i+1,j*(b+r)/D,w+(j==1),l+(j==-1))
        return val
    return 4*seq[1]*rec(0,v,a,2-a)


def terms(X,Y,z,C,c,d,e,p):
    t=p*p
    def K(v,b):return (b+v)/(2+t*v*(b-v)) if abs(v)<b else max(v,0)
    def P(v,b):return (b+v)*(2+t*v*(b-v))/(4*b) if abs(v)<b else Q(int(v>0))
    f=K(-Y/2,X*Y)
    b=K(-X*Y/2,Y)
    V,U=K(Y/2,X*Y),K(X*Y/2,Y)
    Q0,P0=P(Y/2,X*Y),P(X*Y/2,Y)
    a=(Q0*V-P0*U)/(Q0-P0)
    cut=K(-K(f,z),C)
    original=(z,C,c,d,e)
    if c<d and (X<=Q(1,2) or c<=cut):
        c,d,e=sorted((c,d,e),reverse=True)
    seq=(z,C,c,d,e)
    A=lambda v:terminal(seq,t,v,2)
    E=lambda v:terminal(seq,t,v,1)
    au,av,aa=A(U),A(V),A(a)
    ea,eb,ef=E(a),E(b),E(f)
    j=P0*au+(Q0-P0)*aa-Q0*av
    alt=P0*au+(1-P0)*eb
    old=Q0*terminal(original,t,V,2)+(1-Q0)*terminal(original,t,f,1)
    return [alt-old,j,ea-aa,eb-aa+Q(85,64)*(a*a-b*b) if a>b else Q(1),
            eb-ef-Q('.54')*(b*b-f*f) if b<=Q(7,15) and Q0<1 else Q(1),
            j-Q(15,64)*(Q0-P0)*(V-a)*(U-a),a>b]


def scalar():
    I=lambda u:u-u*u+u**3/4
    assert Q(3,2)*(I(Q(2,3))-I(Q(1,2)))+2*(I(Q('.81'))-I(Q(2,3)))>0
    assert Q(12,7)*Q(360,408)>Q(3,2)
    assert Q('.54')*Q(12,5)+Q(15,64)*Q(9,20)>Q(85,64)
    assert (3-Q(16,49))/4-Q(1,8)>Q('.54')
    assert Q('.28')*(1-2*Q('.81')+Q(3,4)*Q('.81')**2)>-Q('.037')
    assert 6*Q('.81')*3*Q('.405')**2/4<Q('.62')
    assert Q('.77')*Q(85,64)+(Q('1.2')*Q(3,8)*Q('.56'))**2<Q(85,64)
    assert Q(1,2)+Q(3,4)*Q(7,15)**2/(2-Q(7,15)*(Q(8,7)+Q(7,15))/4)**2<Q('.56')


def run():
    scalar()
    rng=Random(89511)
    n=sec=0
    for j in range(160):
        X=rng.choice([Q('.33'),Q('.5'),Q('.50001'),Q('.81'),1-Q(1,10**8)])
        Y=rng.choice([Q(8,7),Q(9,8),Q(1),Q(1,1000),Q(rng.randrange(5,1000),1000)])
        p=rng.choice([Q('.0001'),Q('.4999999'),Q('.49')])
        t=p*p
        def K(v,b):return (b+v)/(2+t*v*(b-v)) if abs(v)<b else max(v,0)
        f=K(-Y/2,X*Y)
        b=K(-X*Y/2,Y)
        z=rng.choice([Q(8,7),Q(1),b,max(f,Q('.0001')),Q(rng.randrange(1,1142),1000)])
        cut=K(-K(f,z),Q(2))
        d=rng.choice([Q(1),Q('.86'),Q('.01')])
        e=d*rng.choice([Q('.99999'),Q('.73'),Q('.001')])
        for c in [Q(1),min(Q(1),cut+Q(1,10**7)),cut,max(Q('.0001'),cut-Q(1,10**7))]:
            vec=(X,Y,z,Q(2),c,d,e,p)
            v=terms(*vec)
            assert v[0]>0 and min(v[1:6])>=0,vec
            sec+=v[6]
            n+=1
    assert sec>0
    # Exact failures of stronger auxiliary claims when C/2 is smaller than the suffix.
    for idx,args in [(1,'.79534 .010646 .007477 .872784 1 .823887 .115'),
                     (2,'.08 .294 .546 1 .102 .101 .37'),
                     (3,'.98588 .090574 .004776 .864158 1 .07286 .0975')]:
        X,Y,z,c,d,e,p=map(Q,args.split())
        v=terms(X,Y,z,Q(7,4),c,d,e,p)
        assert v[idx]<0<v[0],idx
    print('[PASS]',n,'rational opening comparisons,',sec,'adverse secants, three exact obstructions')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('assertions disabled')
        run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
