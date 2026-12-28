"""Independent conditional and full-order checks for the middle-b comparison."""
from fractions import Fraction as Q
from random import Random
from n7.seven_fifth.audit import delta,score
from n7.core.exact import rho,joint

def test():
    if not __debug__: raise RuntimeError('enable assertions')
    rng=Random(6373)
    n=ct=tr=0
    for j,(A,B,C) in enumerate(((106,188,112),(120,200,126),(128,180,140))):
        for i in range(180):
            b=(9+j+Q(i%10,9))/16
            c,d=sorted([Q(k,1000) for k in rng.sample(range(1,1000),2)],reverse=True)
            M=Q(rng.randint(1,999),1000)
            t=M*M
            v=(b,Q(0),Q(3,4),b-Q(1,10**9),Q(rng.randint(1,750),1000))[i%5]
            assert 1000*delta(v,1,t,b,c,d)>(B*v*v-A)*(1-b)
            assert 1000*delta(v,-1,t,b,c,d)>-C*(1-b)
            ct+=2
            u=Q(rng.randint(250,750),1000)
            z=Q(rng.randint(375,999),1000)
            if i%4==0:u=Q(1,4)
            if i%4==1:z=Q(3,8)
            if i%4==2:z=max(u,Q(3,8))
            p=max(Q(1,2),u)
            w=score(u,2,t,(z,Q(1),*sorted((b,c,d),reverse=True)))-score(u,2,t,(z,b,Q(1),c,d))
            assert 1000*p*w>(1-b)*(1-p)*(A-B*z*z/4)
            tr+=1
            x=Q(rng.randint(1,999),1000)
            y=Q(rng.randint(500,999),1000)
            a=tuple(M*h for h in (x,y,z,b,1,c,d))
            if len(set(a))!=7:continue
            s=tuple(sorted(a))
            old=''.join(str(s.index(q)) for q in a)
            new=old[:3]+'6'+''.join(sorted(old[3]+old[5:],reverse=True))
            assert rho(s,old)==joint(s,old)<joint(s,new)==rho(s,new)
            n+=1
    print('[PASS]',ct,'conditional bounds,',tr,'agreement comparisons,',n,'strict full-order exchanges')

if __name__=='__main__':test()
