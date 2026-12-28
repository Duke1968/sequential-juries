"""Independent exact checks at the chart boundaries of the low-z exclusion."""
from fractions import Fraction as Q
from random import Random
from n7.core.exact import abilities, advance, root, joint, rho

def update(v,h,t,sign):
    assert 0<=v<h
    den=2+t*sign*v*(h-sign*v)
    return (h+sign*v)/den,(h+sign*v)*den/(4*h)

def moment(x,y,z,w,t):
    total=0
    for i in [1,-1]:
        u,p=update(x/2,y,t,i)
        for j in [1,-1]:
            v,q=update(u,z,t,j)
            assert v<w
            total+=p*q*v*v
    return total

def test_secants(x,z,t):
    v=x/2
    def D(u,b):
        return 2+t*u*(b-u)
    def f(u):
        return u*(2-t*u*u)
    for i in (1,-1):
        u,p=update(v,1,t,i)
        r,q=update(v,z,t,i)
        du=-2*(1-t*v*v)/(D(i*v,1)*D(i*v,z))
        dp=i*v*((2-t*v*v)/z-t)/4
        assert r-u==du*(1-z) and q-p==dp*(1-z)
        for j in (1,-1):
            g,P=update(u,z,t,j)
            h,Qp=update(r,1,t,j)
            Z,H,K=j*(u+r)/2,(z+1)/2,(g+h)/2
            dk=2*(1-t*K*Z+j*(1-t*K*(H-2*Z))*du)/(D(j*u,z)+D(j*r,1))
            dP=j*((t*H+H*(2-t*(u*u+u*r+r*r))/z)*du+t*(u+r)/2-(f(u)+f(r))/(2*z))/4
            assert h-g==dk*(1-z) and Qp-P==dP*(1-z)
            assert q*Qp-p*P==(dp*P+dP*q)*(1-z)
            assert p*P/g==p*D(j*u,z)**2/(4*z)
            assert q*Qp/h==q*D(j*r,1)**2/4

def fourth(ab,order):
    b=ab[int(order[0])]
    value=Q(1,2)+Q(b[0],4*b[1])
    states=root(b)
    for i,h in enumerate(order[1:4],2):
        states,g=advance(states,ab[int(h)],i)
        value+=g
    return value

def example(case,M):
    x,z,w,c,d,e=case
    t=M*M
    one=Q(1)
    assert Q(1,4)<=x and z<=Q(5,6)<w<=one
    assert update(x/2,one,t,1)[0]+Q(1,16)<z
    assert d>e and (e<c or 15*e<7*c+8*d)
    assert x<Q(5,6) or max(w,c,d)>Q(7,8)
    vals=sorted((*case,one))
    a=[h*M for h in vals]
    ab=abilities(a)
    def word(seq):
        return ''.join(str(vals.index(h)) for h in seq)
    old=word((x,one,z,w,c,d,e))
    swap=word((x,z,one,w,c,d,e))
    F=(moment(x,z,one,w,t)-moment(x,one,z,w,t))/(1-z)
    test_secants(x,z,t)
    X,Z=x*x,z*z
    L=(1+z)*(64-(16+16*Z+40*X)*t+(-1+22*Z+14*X+11*X*Z)*t*t)/1024
    assert F>=L>0 and F>Q(1,20)
    assert fourth(ab,swap)-fourth(ab,old)==M*(1-z)*F/(4*w)
    def exact(order):
        g=rho(a,order)
        assert g==joint(a,order)
        return g
    incumbent=exact(old)
    if exact(swap)>incumbent:
        return 1
    assert any(exact(p)>incumbent for p in ("3456210","3465210","2456310"))
    return 0

def cases():
    g=Random(8920)
    for seq in range(3):
        for x0,x1 in [(300,600),(600,900),(900,1000),(1000,1200)]:
            for j in range(4):
                for k,M in enumerate((Q(1,100),Q(2,3),Q(999,1000))):
                    while True:
                        x=x0 if k==0 else g.randrange(x0,x1)
                        w=1001 if x<1000 and k==0 else g.randrange(1051,1200)
                        z=1000 if k==2 else 999
                        if k==1:
                            u=update(Q(x,2400),Q(1),M*M,1)[0]
                            z=int(1200*u)+76
                        c=g.randrange(300*j+30,300*(j+1)-30)
                        if seq==0:
                            d=g.randrange(2,c)
                            e=g.randrange(1,d)
                        elif seq==1:
                            d=g.randrange(c+1,1200)
                            e=g.randrange(1,c)
                        else:
                            d=g.randrange(c+10,1200)
                            e=g.randrange(c+1,(7*c+8*d)//15)
                        if len({x,z,w,c,d,e})==6:
                            yield tuple(Q(i,1200) for i in (x,z,w,c,d,e)),M
                            break

if __name__=="__main__":
    trials=[example(case,M) for case,M in cases()]
    assert len(trials)==144
    print(f"[PASS] {len(trials)} exact checks of moments, opening secants and improvements over 48 charts")
