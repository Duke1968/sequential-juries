"""Independent exact comparisons near the divided difference and chart boundaries."""
from fractions import Fraction as Q
from n7.core.exact import rho, joint, abilities, root, advance

def compare(x,y,z,b,c,d,M):
    seq=(x,y,z,b,1,c,d)
    values=sorted(seq)
    assert values[0]>0 and values[-1]==1 and len(set(values))==7 and b>=Q(3,4)
    a=[v*M for v in values]
    v=x/2
    u=v if y<=v else (v+y)/(2+M*M*v*(y-v))
    assert u>=Q(1,4)
    def word(order):
        return ''.join(str(values.index(h)) for h in order)
    old,new=word(seq),word((x,y,z,1,b,*sorted((c,d),reverse=True)))
    assert joint(a,old)==rho(a,old)<rho(a,new)==joint(a,new)

def boundaries():
    n=0
    for x,y,M in [(Q(1,2),Q(1,4),Q(1,100)),
                  (Q(1,4),Q(383,1016),Q(1,2)),
                  (Q(1,16),Q(7,8),Q(1,2)),
                  (Q(999,1000),Q(499,500),Q(99,100))]:
        for z in [Q(3,16),Q(15,16),Q(9999,10000)]:
            for b in [Q(3,4),Q(13,16),1-Q(1,10**8)]:
                for c,d in [(Q(5,8),Q(1,10)),(Q(19,20),Q(17,20)),(Q(3,40),Q(99,100))]:
                    compare(x,y,z,b,c,d,M)
                    n+=1
    print(f"[PASS] {n} boundary comparisons via gains and joint likelihoods")

def obstruction():
    for b in (7500,8000,9000,9900):
        a=[Q(q,100000) for q in (1,20,400,3200,6000,b,10000)]
        old,new,alt="0125643","0126543","0156432"
        q={p:rho(a,p) for p in (old,new,alt)}
        assert all(q[p]==joint(a,p) for p in q)
        assert q[new]<q[old]<q[alt]
        if b==7500:
            assert q[old]-q[new]>Q(1,10000)
        ab=abilities(a)
        states=root(ab[0])
        for i,k in enumerate(old[1:],2):
            states,g=advance(states,ab[int(k)],i)
            assert g>0
    print("[PASS] four exact, fully informative obstructions below the opening cutoff")

def identities():
    # Independent exact secants, including a fifth copy at confirmation.
    def update(v,h,i):
        if v>=h:
            return (v,Q(1)) if i==1 else (Q(0),Q(0))
        D=2+t*i*v*(h-i*v)
        return (h+i*v)/D,(h+i*v)*D/(4*h)

    def g(h,v):
        return max(Q(0),h-v)**2/(2*h)

    paths=0
    for t in (Q(0),Q(9,16),Q(1)):
        for v in (Q(0),Q(1,8),Q(1,2),Q(11,16),Q(3,4)):
            for b in (Q(3,4),Q(13,16),Q(99,100),1-Q(1,10**7)):
                delta=1-b
                a=t*v*v
                E=lambda h:(2-a)**2-a*t*h*h
                moments=lambda h:v*v+(h*h-v*v)*(1-a)**2/E(h)
                old,new,clip=g(b,v),g(1,v),0
                for i in (1,-1):
                    x,p=update(v,b,i)
                    y,q=update(v,Q(1),i)
                    dx=2*(1-a)/((2+t*i*v*(b-i*v))*(2+t*i*v*(1-i*v)))
                    dp=-i*v*(2-t*(b+v*v))/(4*b)
                    assert dx*delta==y-x and dp*delta==q-p
                    old+=p*g(1,x)
                    new+=q*g(b,y)
                    clip+=q*max(Q(0),y-b)**2
                    if i==-1:
                        actual=(g(1,v)-g(b,v)+q*g(b,y)-p*g(1,x))/delta
                        sec=(1-v*v/b)/2+dp*g(b,y)-p*((1-y*y/b)/2+(1-(x+y)/2)*dx)
                        assert actual==sec
                    if y>b:
                        continue
                    for j in (1,-1):
                        k,P=update(x,Q(1),j)
                        K,R=update(y,b,j)
                        dk=(k*t*j*y-1+j*dx*(1-k*t*(1-j*x-j*y)))/(2+t*j*y*(b-j*y))
                        dP=j*((2+t*(1-x*x-x*y-y*y))*dx+y*((2-t*y*y)/b-t))/4
                        assert K-k==dk*delta
                        assert q*R-p*P==(dp*P+q*dP)*delta
                        paths+=1
                U=(-1+moments(1)/b+4*(1+b)*(1-a)**3/(E(1)*E(b))-clip/(b*delta))/2
                assert U*delta==new-old
    print(f"[PASS] exact paired-path secants on {paths} histories")

if __name__=="__main__":
    identities()
    boundaries()
    obstruction()
