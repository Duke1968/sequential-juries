"""Exact likelihood checks for replacing a strongest sixth voter."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood
from n7.single.rule import _value


def conditional(v,margin,tail):
    # Physical units. State likelihoods include the prior at this history.
    count=7-len(tail)
    def walk(p,q,yes,no,i):
        if max(yes,no)==4:
            return max(p,q)
        a=tail[i]
        s=min(Q(1),max(Q(-1),(q-p)/((p+q)*a)))
        tilt=a*(1-s*s)/4
        r=p*((1-s)/2+tilt)
        u=q*((1-s)/2-tilt)
        z=0
        if s<1:
            z+=walk(r,u,yes+1,no,i+1)
        if s>-1:
            z+=walk(p-r,q-u,yes,no+1,i+1)
        return z
    return 2*walk((1+v)/2,(1-v)/2,(count+margin)//2,(count-margin)//2,0)-1


def value(a):
    v=likelihood("0123456",a)[0]
    assert v==_value(tuple(x.as_integer_ratio() for x in a),4)[0]
    return v


def diagnostics():
    gen=Random(782442)
    L=(Q(0),Q(1,4),Q(1,2),Q(5,8),Q(3,4),Q(1))
    knots=(4,8,10,10)
    S=2**24
    n=0
    for j in range(5):
        for k in range(36):
            M=Q(gen.choice((1,311,756,995,996)),997)
            x,y,z,c,d=(M*Q(h,999) for h in gen.sample(range(1,999),5))
            b=M*(L[j]+(L[j+1]-L[j])*Q(gen.randrange(1,997),997))
            if k%6==0:
                b=M*(L[j+1] if j<4 else 1-Q(1,10**8))
            before=(b,c,M,d)
            if j==4:
                after=(M,c,b,d)
                limit=Q(S//23,S)*(M-b)
            else:
                after=(M,c,max(b,d),min(b,d))
                limit=M*knots[j]/1024
            u=M*Q(gen.randrange(1,751),1000)
            if k%4==0:z=u
            def gap(m,v,extra=()):
                return conditional(v,m,extra+after)-conditional(v,m,extra+before)
            assert gap(1,u)>-limit
            assert gap(3,u)>limit
            assert gap(2,u,(z,))>limit
            assert value((x,y,z)+after)>value((x,y,z)+before)
            n+=1
    print(f"[PASS] {n} exact exchanges and {3*n} conditional inequalities")


def terminal():
    """Difference the two active updates directly, including a clipped copy."""
    rng=Random(78622)
    for j in range(240):
        t,k,n,d=(Q(x,1000) for x in rng.sample(range(1,1000),4))
        b=Q(rng.randrange(750,1000),1000)
        if j%4==0:
            n=(b+1)/2
        if j%4==1:
            n=b
        if j%4==2:
            k=n
        delta=1-b
        u=min(n,b)
        L=(u-k)/delta
        def gain(h,v):
            return max(0,h-v)**2/(2*h)
        debt=(1-n*n/b)/2 if n<=b else (1-n)**2/(2*delta)
        assert debt==(gain(Q(1),n)-gain(b,n))/delta
        for i in (1,-1):
            def branch(v,h):
                den=2+t*i*v*(h-i*v)
                return den,(h+i*v)/den,(h+i*v)*den/(4*h)
            D,X,p=branch(k,Q(1))
            E,Y,q=branch(u,b)
            dD=t*(i*((1+b)*L-(k+u))/2-(k+u)*L)
            dK=(-2+2*i*L-(X+Y)*dD)/(D+E)
            dp=i*((L*(2-t*(k*k+k*u+u*u))+k*(2-t*k*k))/b+t*(b*L-k))/4
            assert dK==(Y-X)/delta and dp==(q-p)/delta
            if i==1:
                dK+=(n-k)/delta-L
                Y=max(n,Y)
            assert dK==(Y-X)/delta
            q0=gain(Q(1),k)+p*gain(d,X)
            q1=gain(b,n)+q*gain(d,Y)
            exact=(gain(Q(1),n)-gain(Q(1),k))/delta-debt
            exact+=dp*gain(d,Y)+p*(gain(d,Y)-gain(d,X))/delta
            assert exact==(q1-q0)/delta
    print("[PASS] 480 exact terminal secants including copying knots")

if __name__=='__main__':
    diagnostics()
    terminal()
