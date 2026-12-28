"""Exact endpoint, counterexample and scalar checks. No floating-point scores."""
from fractions import Fraction as Q
from itertools import permutations
from n7.core.exact import rho, joint, abilities, root, advance

def counterexample():
    a = [Q(n,100000) for n in (1,20,400,4998,4999,5000,10000)]
    order = "0125643"
    ab = abilities(a)
    states = root(ab[0])
    for i,k in enumerate(order[1:],2):
        states,g = advance(states,ab[int(k)],i)
        assert g>0
    def both(word):
        v = rho(a,word)
        assert v == joint(a,word)
        return v
    old = both(order)
    rivals = ["".join(p)+"6"+"".join(q)
              for p in permutations("012") for q in permutations("345")]
    best = max(both(o) for o in rivals)
    assert old > best + Q(1,50000)
    assert both("3456210") > old
    print("[PASS] exact rotation obstruction, 36 rivals, all seven informative")

def boundary():
    count = 0
    for x,y,z,b,c,d in ((1,20,400,4500,4999,4998),
                          (9900,9901,9999,4500,4100,1200),
                          (3210,4000,9000,4500,4800,1100),
                          (1100,1101,7500,4500,8900,6500),
                          (1000,4000,2250,4500,3800,2900)):
        A = sorted((x,y,z,b,10000,c,d))
        def word(seq):
            return "".join(str(A.index(n)) for n in seq)
        new = word((x,y,z,10000,*sorted((b,c,d),reverse=True)))
        for den in (10001,14000,1000000):
            a = [Q(n,den) for n in A]
            f = rho(a,new)
            assert f == joint(a,new)
            for i,j in [(c,d),(d,c)]:
                old = word((x,y,z,b,10000,i,j))
                v = rho(a,old)
                assert v == joint(a,old) and v < f
                count += 1
    print(f"[PASS] {count} exact comparisons on b=9/20")

def widened():
    count = 0
    # Include a copying opener, a small opening with high P and a large opening with low P.
    for x,y,z in [(4000,1900,7500),(800,1000,7400),(100,9000,7500),
                  (1,20,3750),(1,20,8750),(1,20,9999),(10,2400,1000)]:
        for c,d in [(4999,4998),(8100,4300),(8900,8800)]:
            A=sorted((x,y,z,5000,10000,c,d))
            def word(seq):
                return "".join(str(A.index(n)) for n in seq)
            old = word((x,y,z,5000,10000,c,d))
            new = word((x,y,z,10000,*sorted((5000,c,d),reverse=True)))
            for den in (10001,1000000):
                a=[Q(q,den) for q in A]
                assert joint(a,old)==rho(a,old)<rho(a,new)==joint(a,new)
                count+=1
    print(f"[PASS] {count} exact comparisons on b=1/2 in the widened region")

def scalars():
    a = Q(36,1000)
    h = Q(27,4000)
    k = Q(7,64)
    def f(r):
        return r*(1-r)**2/2
    assert (k-a)/2 > a
    assert min((1-r)*(3*r-1)/2 for r in (Q(1,2),Q(7,8))) > a
    assert max(x*y for x,y in zip((Q(1,8),Q(1,4),Q(3,8),Q(9,20)),
                                   (a,Q(27,1000),Q(18,1000),Q(9,1000))))==h
    for z,l in [(Q(3,4),Q(3,4)*a),(Q(9,10),Q(9,10)*Q(9,1000)+h)]:
        for u,r in [(Q(5,8),1),(Q(3,4),Q(3,5))]:
            assert f((z+u)/2)-(z-u)*a/2 > r*l
    for u in [Q(1,2),Q(3,4)]:
        assert u*((1-u*u)/16-a/2)>h
    a,k = Q(43,1000),Q(1,12)
    assert Q(7,10)*k-Q(3,10)*a > a
    assert f(Q(27,40))-Q(3,40)*a > Q(3,4)*a
    assert Q(1,32)>Q(2,3)*a
    print("[PASS] exact rational bounds combining the two opening histories")

def high():
    # Boxes use (u,z), u in [0,3/4], z in [3/4,1].
    a,b = Q(43,1000),Q(35,1000)
    costs = [a,Q(32,1000),Q(275,10000),Q(225,10000),Q(188,10000),Q(125,10000),Q(75,10000)]
    h = max(A*Q(j+2,16) for j,A in enumerate(costs))
    assert h==Q(705,100000)
    ell=costs[2]
    h0=max((A-ell)*Q(j+2,16) for j,A in enumerate(costs))
    assert ell+h0/Q(3,8)<(Q(11,100)-a)/2
    def box(l,u,m,z,n):
        assert n<32
        p=max(Q(1,2),l)
        r=(m+l)/2
        s=(z-l)/2
        k=min(Q(11,100),(1-(z+u)/2)**2/2)
        A=r*k-s*(b if m-u>=Q(22,100) else a)
        H=0 if 2*m+l>=Q(5,2) else costs[-1] if m>=Q(7,8) else costs[-2]
        if p*A>(1-p)*(h+z*H):
            return 1
        if u-l>z-m:
            t=(l+u)/2
            return 1+box(l,t,m,z,n+1)+box(t,u,m,z,n+1)
        t=(m+z)/2
        return 1+box(l,u,m,t,n+1)+box(l,u,t,z,n+1)
    count=box(Q(0),Q(3,4),Q(3,4),Q(1),0)
    print(f"[PASS] strong third voter, {count} rational boxes")

if __name__=="__main__":
    scalars()
    high()
    boundary()
    widened()
    counterexample()
