"""Exact stopped-vote diagnostics. Zero-based ranks."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint, rho


def copying():
    rng=Random(41607)
    n=0
    for j in range(55):
        C=rng.choice([Q(13,8),Q(7,4),Q(rng.randrange(1625,1751),1000)])
        p=rng.choice([Q(1,100000),Q(1,5),1/(C+Q(1,10000))])
        y,b=(Q(1),Q(rng.choice([499,501,575,900,995,999]),1000)) if j%2 else (Q(rng.randrange(626,1000),1000),Q(1))
        x=y*Q(rng.choice([1,200,800,998,9999]),10000)
        if j%4==0:x=y*Q(999,1000)
        h=b*Q(rng.randrange(500,1000),1000)
        l=h*Q(rng.randrange(1,1000),1000)
        K=lambda v,w:(w+v)/(2+p*p*v*(w-v))
        m=K(-x/2,y)
        U=K(x/2,y)
        for z in (m/2,m,(m+U)/2,U):
            seq=(x,y,z,C,b,h,l)
            if len(set(seq))<7:continue
            assert Q(13,8)<=C<=2 and 0<x<y and m<U<y and z<=U and max(y,b)==1 and 0<l<h<b
            row=tuple(sorted(p*a for a in seq))
            def score(order,verify=False):
                name=''.join(str(row.index(p*a)) for a in order)
                ans=joint(row,name)
                if verify:assert ans==rho(row,name)
                return ans
            if K(-U,C)>=b:
                alt=tuple(sorted((x,y,z)))+(C,b,h,l)
            else:
                a,v,r,q,s=sorted((x,y,z,b,h))
                alt=(r,q,s,C,v,a,l)
            target=score(alt,True)
            for suffix in permutations((b,h,l)):
                assert target>score((x,y,z,C)+suffix),(row,alt,suffix)
                n+=1
    print('[PASS]',n,'third-voter copy comparisons including both thresholds')


def reversed_pairs():
    tested=at_second=at_third=0
    for C in [Q(13,8),Q(27,16),Q(7,4)]:
        for p in [Q(1,100000),Q(99999,100000)/C]:
            for x,b in [(Q(1),Q(963,1000)),(Q(5,8),Q(1))]:
                for y in [x*k for k in (Q(1,3),Q(1,2),Q(501,1000),Q(99,100))]:
                    h=b*Q(913,1000);l=b*Q(173,1000)
                    def K(v,w):return (w+v)/(2+p*p*v*(w-v))
                    U=x/2 if x/2>=y else K(x/2,y)
                    m=0 if x/2>=y else K(-x/2,y)
                    for z in [U,U/2,m]:
                        if not z or len(set((x,y,z,C,b,h,l)))!=7:continue
                        a=tuple(sorted(s*p for s in (x,y,z,C,b,h,l)))
                        def val(o):
                            key=''.join(str(a.index(s*p)) for s in o)
                            score=joint(a,key)
                            assert score==rho(a,key)
                            return score
                        g,i,r,q,s=sorted((x,y,z,b,h))
                        target=val((r,q,s,C,i,g,l))
                        for tail in permutations((b,h,l)):
                            assert val((x,y,z,C)+tail)<target, (a,tail)
                            tested+=1
                            at_second+= y==x/2
                            at_third+= z==U
    print('[PASS]',tested,'decreasing-pair cases,',at_second,'second and',at_third,'third copying equalities')


def estimates():
    t=Q(379,1000)
    assert 2*t/(1-t/2)<1 and 2*t/(1-t)-t<1
    assert 2/(2-t*Q(3,4))**2*(1+t/4)/(1-t/4)<1
    assert (1+t*Q(9,16))/(1-t*Q(9,16))<2
    assert (2+t*(1-3*Q(7,16)**2))/4<Q(55,100)
    assert Q(45,800)>3*(1-Q(7,16))/32
    assert (2-t*Q(7,64))/(2+t/4)**2>Q(446,1000)
    assert 4*Q(446,1000)/(1+t)-Q(5,6)>Q(455,1000)
    assert (1+t)**2/4<Q(476,1000)
    assert (2+Q(455,1000)*Q(476,1000))/(1+Q(476,1000))>Q(3,2)
    C=Q(13,8); t=Q(61,100)**2
    w=Q(999,1000); v=Q(1,1000); c=Q(99,100)
    K=lambda a,b:(b+a)/(2+t*a*(b-a))
    a=K(-K(v,1),w); b=K(-K(v,w),1)
    J=2*C-a-b-c*(2+t*(C*C-a*a-a*b-b*b))
    assert 0<v and K(v,1)<w<1 and t*C*C<1 and J<0
    print('[PASS] scalar estimates and exact negative secant example')


def unit():
    rng=Random(175221)
    n=switched=touched=0
    for i in range(180):
        C=rng.choice([Q(13,8),Q(27,16),Q(7,4),Q(rng.randrange(1625,1751),1000)])
        p=rng.choice([Q(1,1000000),Q(1,4),1/(C+Q(1,100000))])
        K=lambda v,w:(v+w)/(2+p*p*v*(w-v))
        x=Q(rng.choice([1,100,500,880,970,99999]),100000) if i%3 else Q(rng.randrange(3000,9999),10000)
        y=Q(1)
        U=K(x/2,y);m=K(-x/2,y)
        z=U+(1-U)*Q(rng.choice([0,1,500,999]),1000)
        k=K(-K(m,z),C)
        u=K(K(-U,z),C)
        d=Q(9999999,10000000)
        e=d*Q(rng.choice([100,900,999]),1000)
        c=rng.choice([k,k+Q(1,10**7),k-Q(1,10**7),u if u<1 else k,Q(9999,10000)])
        seq=(x,y,z,C,c,d,e)
        if len(set(seq))<7:continue
        assert U<=z<y and Q(13,8)<=C<=2 and 0<e<d<1 and 0<c<1
        row=tuple(sorted(v*p for v in seq))
        def score(order):
            name=''.join(str(row.index(p*a)) for a in order)
            ans=rho(row,name)
            assert ans==joint(row,name)
            return ans
        choose=c<d and c<=k
        T=tuple(sorted((c,d,e),reverse=True)) if choose else seq[4:]
        before=score(seq)
        old=score((x,y,z,C)+T) if choose else before
        new=score((x,z,y,C)+T)
        assert before<=old<new,seq
        n+=1;switched+=choose;touched+=c==u
    assert min(n,switched,touched)>0
    print('[PASS]',n,'unit-second exchanges,',switched,'suffix sorts,',
          touched,'fifth-copy thresholds after third dissent and C confirmation')


if __name__=='__main__':
    try:
        if not __debug__:raise ArithmeticError('enable assertions')
        copying()
        reversed_pairs()
        estimates()
        unit()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
