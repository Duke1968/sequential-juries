"""Rational prefix checks and two independent full score recursions."""
from fractions import Fraction as Q
from n7.core.exact import joint,rho,abilities,advance,root
from random import Random

def compare(data,M):
    x,y,z,b,c,d=data
    h,g=max(z,b),min(z,b)
    ranks=sorted((*data,10000))
    assert len(set(ranks))==7 and min(ranks)>0 and max(data)<10000
    def word(vals):
        return ''.join(str(ranks.index(n)) for n in vals)
    old=word((x,y,z,b,10000,c,d))
    new=word((x,y,h,10000,*sorted((g,c,d),reverse=True)))
    a=[M*k/10000 for k in ranks]
    assert rho(a,old)==joint(a,old)<joint(a,new)==rho(a,new)
    return old,new

def moments():
    # Reconstruct both moments directly by likelihood averaging.
    def path(v,h,t):
        if v>=h:
            return [(Q(1),v)]
        out=[]
        for sign in (1,-1):
            d=2+t*sign*v*(h-sign*v)
            out.append(((h+sign*v)*d/(4*h),(h+sign*v)/d))
        return out
    count=0
    for i in range(7):
        v=Q(i,8)
        for z in (Q(1,8),Q(3,8),Q(9,16),Q(3,4),Q(1)):
            for b in (Q(1,8),Q(9,16),Q(3,4)):
                for t in (Q(0),Q(1,2),Q(1)):
                    old=sum(p*q*r*r for p,u in path(v,z,t) for q,r in path(u,b,t))
                    new=sum(p*u*u for p,u in path(v,max(z,b),t))
                    assert (old-new)/2<=3*min(z,b)**2/32
                    count+=1
    print(f"[PASS] {count} exact second-moment checks")

def scores():
    cases=[(1,20,400,5000,4999,4998),(9900,9901,9999,5625,4100,1200),
           (7000,3500,3750,7500,4700,6700),(3500,4000,5625,4800,8900,8100),
           (1,50,7500,5625,1100,2200),(4900,9800,9300,21,9999,9998),
           (111,120,3750,5625,7500,7499),(9988,10,100,101,1980,5500)]
    gen=Random(61123)
    for i in range(80):
        while True:
            x,y,c,d=gen.sample(range(1,10000),4)
            z=gen.randint(1,3750 if i%4==0 else 9999)
            b=gen.randint(1,7500 if i%4==0 else 5625)
            if len({x,y,z,b,c,d})==6:
                break
        cases.append((x,y,z,b,c,d))
    count=0
    for case in cases:
        for M in (Q(1,100),Q(7,10),Q(9999,10000)):
            before,after=compare(case,M)
            if case==cases[0]:
                assert (before,after)==("0125643","0156432")
            count+=1
    print(f"[PASS] {count} strict exact rotation comparisons by gains and joint probabilities")

def obstruction():
    a=[Q(q,10000) for q in (1,10,270,690,700,780,1000)]
    old,rotation,alternative="0145632","0156432","0146532"
    ab=abilities(a)
    states=root(ab[0])
    for i,k in enumerate(old[1:],2):
        states,g=advance(states,ab[int(k)],i)
        assert g>0
    r={p:rho(a,p) for p in (old,rotation,alternative)}
    assert all(r[p]==joint(a,p) for p in r)
    assert r[old]-r[rotation]>Q(1,10000)
    assert r[alternative]-r[old]>Q(1,10000)
    print("[PASS] exact obstruction to the unrestricted rotation, all voters informative")

if __name__=="__main__":
    moments()
    scores()
    obstruction()
