"""Conditional likelihoods and their exact one-coordinate derivatives."""
from fractions import Fraction as Q
from random import Random


def tree(v, yes, no, tail, slot):
    """Return correctness, its derivative, activity, and smoothness.

    Work in physical units. State masses p,q already include history weight.
    """
    def rec(p,q,dp,dq,a,b,i):
        if max(a,b)==4 or i==len(tail):
            assert p!=q
            if p>q:
                return p,dp,False,True
            return q,dq,False,True
        h=tail[i]
        den=(p+q)*h
        s=(q-p)/den
        if abs(s)>=1:
            val,der,info,ok=rec(p,q,dp,dq,a+(s<0),b+(s>0),i+1)
            return val,der,info,ok and abs(s)>1
        dh=int(i==slot)
        ds=(dq-dp-s*((dp+dq)*h+(p+q)*dh))/den
        base=(1-s)/2
        tilt=h*(1-s*s)/4
        slope=(dh*(1-s*s)-2*h*s*ds)/4
        r=p*(base+tilt)
        u=q*(base-tilt)
        dr=dp*(base+tilt)+p*(-ds/2+slope)
        du=dq*(base-tilt)+q*(-ds/2-slope)
        V,D,A,F=rec(r,u,dr,du,a+1,b,i+1)
        W,E,B,G=rec(p-r,q-u,dp-dr,dq-du,a,b+1,i+1)
        return V+W,D+E,i==slot or A or B,F and G
    return rec((1+v)/2,(1-v)/2,Q(0),Q(0),yes,no,0)


def check():
    rng=Random(785631)
    changes=derivs=ties=0
    for k in range(132):
        h=tuple(Q(n,1000) for n in sorted(rng.sample(range(1,1000),6),reverse=True))
        c,d,e=h[0],h[2],h[4]
        for yes,no in ((3,1),(1,3),(2,2),(3,2),(2,3)):
            three=yes+no==4
            tail=(c,d,e) if three else (d,e)
            for v in (Q(rng.randrange(1000),1000),tail[0],tail[0]/2):
                for i in range(len(tail)):
                    target=tail[i]
                    low=(tail[i+1] if i+1<len(tail) else Q(0))
                    reduced=tail[:i]+((target+low)/2,)+tail[i+1:]
                    val,der,info,smooth=tree(v,yes,no,tail,i)
                    old=tree(v,yes,no,reduced,i)[0]
                    assert val>=old and (val>old)==info
                    changes+=1
                    ties+=val==old
                    if not smooth:
                        continue
                    assert der>=0
                    if i==0 and v<target:
                        u=v/target
                        bound=(1-u*u)/2
                        if three:
                            bound={0:(1-u*u)/32,2:29*(1-u*u)/64,-2:(1-u)**3/2}[yes-no]
                        assert 4*der>=bound
                        derivs+=1

    # At v=c the fifth voter copies. A tied pair d=e is permitted.
    for c,d,e in ((Q(7,8),)*3,(Q(3,4),Q(2,3),Q(2,3))):
        for m in (-2,0,2):
            for v in (c, Q(0), c/2):
                val=tree(v,2+m//2,2-m//2,(c,d,e),0)[0]
                nxt=tree(v,2+m//2,2-m//2,(c+Q(1,32),d,e),0)[0]
                assert nxt>val
    print(f"[PASS] {changes} exact conditional increases ({ties} ties), "
          f"{derivs} derivative bounds, 18 equal-ability checks")


if __name__=="__main__":
    check()
