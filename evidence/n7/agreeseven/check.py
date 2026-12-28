"""Independent exact stopped recursion and 3-1 continuation checks."""
from fractions import Fraction as Q
from random import Random
import sys


def direct(v,t,z,C,c,d,e):
    def visit(u,seq,a,b):
        if not seq or max(a,b)>=4:
            return abs(u)/2
        w=seq[0]
        if abs(u)>=w:
            return visit(u,seq[1:],a+(u>0),b+(u<0))
        out=0
        for sign in (-1,1):
            n=w+sign*u
            D=2+t*sign*u*(w-sign*u)
            out+=n*D/(4*w)*visit(sign*n/D,seq[1:],a+(sign==1),b+(sign==-1))
        return out
    return 4*C*visit(v,[z,C,c,d,e],2,0)-C*C


def reduced(v,t,z,C,c,d,e):
    def P(u,w):
        if abs(u)>=w:
            return int(u>0)
        return (w+u)*(2+t*u*(w-u))/(4*w)

    def K(u,w):
        if abs(u)>=w:
            return max(0,u)
        return (w+u)/(2+t*u*(w-u))

    def B(l):
        h=K(l,d)
        return P(l,d)*(h+max(0,e-h)**2/(4*e))

    r,s=K(v,z),K(-v,z)
    kr,ks=K(-r,C),K(-s,C)
    F0=4*C*(r/2+P(-r,C)*P(kr,c)*B(K(kr,c)))-C*C
    F1=(C+s)**2/2+4*C*P(-s,C)*(ks/2+P(-ks,c)*B(K(-ks,c)))-C*C
    return P(v,z)*F0+P(-v,z)*F1,kr


def check():
    v,h=Q(2,3),Q(1,1000)
    args=(Q('.01'),Q('.5'),Q(2),Q(150,223),Q(1),Q('.9'))
    assert reduced(v,*args)[1]==args[3]
    second=direct(v-h,*args)+direct(v+h,*args)-2*direct(v,*args)
    assert Q(-2,10000)<second<Q(-1,10000)
    rng=Random(701237)
    n=m=0
    for j in range(90):
        t=Q(rng.randrange(1,20),100)
        z=Q(rng.randrange(1,101),100)
        C=Q(2) if j%2 else Q(11,5)
        d=Q(1) if j%3 else Q(rng.randrange(60,100),100)
        e=d*Q(rng.randrange(1,100),100)
        w=Q(rng.randrange(1,24),32)
        threshold=reduced(w,t,z,C,Q(1),d,e)[1]
        c=min(Q(1),threshold) if j%4 else Q(rng.randrange(57,101),100)
        row=(t,z,C,c,d,e)
        grid=sorted(set([Q(i,16) for i in range(13)]+[w]+([z] if z<Q(3,4) else [])))
        vals=[]
        for u in grid:
            a,k=reduced(u,*row)
            assert a==direct(u,*row), (u,row)
            vals.append((u,a-Q(11,32)*u*u,k))
            n+=1
        for (x,l,kx),(y,b,_),(u,a,ku) in zip(vals,vals[1:],vals[2:]):
            if c<d and ku<c<kx:
                continue
            assert (u-y)*(b-l)<=(y-x)*(a-b), (x,y,u,row)
            m+=1
    print('[PASS] exact global counterexample,',n,'stopped values and',m,'local chords')


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
