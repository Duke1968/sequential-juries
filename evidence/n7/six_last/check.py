"""Exact, independent six-voter comparisons, including zero-mass branches."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood

def normalized(seq):
    x,y,z,M,c,d=seq
    x,y,z,c,d=(a/M for a in (x,y,z,c,d))
    t=M*M
    def vote(v,w):
        if v>=w:return Q(1),v
        if v<=-w:return Q(0),Q(0)
        D=2+t*v*(w-v)
        return (w+v)*D/(4*w),(w+v)/D
    def both(v,i,j):
        p,r=vote(v,i)
        q,s=vote(r,j)
        return 4*p*q*s
    def H(v):
        delta=(both(v,d,c)-both(v,c,d))/(d-c)
        assert (delta>0)==(-d<v<c) and delta>=0
        if abs(v)<c:
            b,a,L=v/d,c/d,t*d*d
            D=2+L*b*(1-b)
            E=2+L*b*(a-b)
            f=1-L*b*b
            W=(1+a*a)*(1+f)+2*a*f-(1+a)*b*(1+f-L*a)-2*b*b
            term=f*f*W/(4*a*D*E)
            p,k=vote(v,d)
            assert delta==term-p*max(0,k-c)**2/(c*(d-c))
        return delta
    def T(r):
        def gain(v,i,j):
            h=sum(vote(k*v,i)[0]*max(0,j-vote(k*v,i)[1])**2/j for k in (-1,1))
            return max(0,i-v)**2/i+h
        delta=(gain(r,d,c)-gain(r,c,d))/(d-c)
        if r<c:assert delta==H(r)+H(-r)-(1-r*r/(c*d))
        else:assert delta>=0
        return delta
    net=0
    strict=False
    equalities=0
    for i in (1,-1):
        p,v=vote(i*x/2,y)
        if not p:continue
        for j in (1,-1):
            h,u=vote(j*v,z)
            if not h:continue
            for k in (1,-1):
                if i==j==k==1:continue
                q,r=vote(k*u,Q(1))
                equalities+=r in (c,d)
                if i==j==1:
                    a=H(r)
                elif (i==1 and k==-1) or (i==-1 and k==1):
                    a=H(-r)
                    strict|=r<d
                else:
                    a=T(r)
                    strict|=r<d and vote(-r,d)[1]<c
                strict|=r<c
                net+=p*h*q*a
    return net*(d-c)*M/4,strict,equalities

def profiles():
    rng=Random(634)
    for i in range(216):
        x,y,z,c,d=map(Q,rng.sample(range(1,1000),5))
        M=Q(1000)
        den=(1001,1390,5300,90000)[i%4]
        yield tuple(b/den for b in (x,y,z,M,min(c,d),max(c,d)))
    for i in range(48):
        x,y,z=sorted(Q(k,200) for k in rng.sample(range(1,151),3))
        M=Q(4,5)
        u=x/2
        for b in (y,z):
            u=(b+u)/(2+u*(b-u))
        c=(M-u)/(2-u*(M+u))
        if c not in (x,y,z):
            yield x,y,z,M,c,Q(77,100)
            yield x,y,z,M,c/11,c

def main():
    n=equalities=ties=0
    for seq in profiles():
        diff,strict,h=normalized(seq)
        a,active=likelihood("012345",seq)
        b,_=likelihood("012354",seq)
        assert b-a==diff and diff>=0 and strict==(diff>0)
        assert '4' not in active or strict
        n+=1
        equalities+=h
        ties+=not strict
    assert ties and equalities
    print(f'[PASS] {n} independent final-pair comparisons, {equalities} copying equalities, {ties} ties')

if __name__=='__main__':
    main()
