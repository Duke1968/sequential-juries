"""Independent likelihoods starting after an opening split or agreement."""
from fractions import Fraction as Q
from random import Random
import sys
import subprocess

def likelihood(u,votes,k):
    def walk(j,n,p,q):
        if n==4:return p
        if j+2-n==4:return q
        h=votes[j]
        cut=max(Q(-1),min(Q(1),(q-p)/(h*(p+q))))
        mass=(1-cut)/2
        adjustment=h*(1-cut**2)/4
        a,b=mass+adjustment,mass-adjustment
        yes=walk(j+1,n+1,p*a,q*b) if cut<1 else 0
        no=walk(j+1,n,p*(1-a),q*(1-b)) if cut>-1 else 0
        return yes+no
    return walk(0,1+k,(1+u)/2,(1-u)/2)

def cases():
    rand=Random(7714)
    for k in (0,1):
        for i in range(100):
            M=[Q(1,1000000),Q(1,2),Q(999999,1000000)][i%3]
            u=Q(rand.randrange(251+125*k),1000)
            d=Q(rand.randrange(616,1000),1000)
            z=d-Q(1,10**7) if i%5==1 else Q(rand.randrange(501,int(d*1000)),1000)
            K=lambda v,h:(v+h)/(2+M*M*v*(h-v))
            for r,c,kind in [(z,Q(rand.randrange(1,500),1000),'regular'),
                  (z,K(-K(u,z),1),'fifth'),(z,K(-K(-u,d),1),'fifth'),
                  (K(K(-u,d),1),Q(1,4),'sixth')]:
                if kind=='sixth' and k==0:continue
                if Q(1,2)<r<d and 0<c<=Q(1,2):
                    yield k,M,(u,r,d,c,c*rand.randrange(1,100)/100,M*M),kind

def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    S=2**26
    rows=list(cases())
    def box(k,b):
        return str(k)+' '+' '.join(f'{x*S//1} {-((-x*S)//1)}' for x in b)+'\n'
    data=''.join(box(k,b) for k,M,b,f in rows)
    out=subprocess.run([sys.argv[1]],input=data,text=True,capture_output=True,check=True)
    lower=out.stdout.splitlines()
    assert len(lower)==len(rows)
    a=b=0
    for raw,(k,M,v,f) in zip(lower,rows):
        u,z,d,c,e,t=v
        score=lambda y,w:likelihood(M*u,[M*h for h in (y,1,c,w,e)],k)
        gap=4*(score(d,z)-score(z,d))/(M*(d-z))
        assert gap>0 and gap>=Q(int(raw),S),(k,M,v,gap,raw)
        a+=f=='fifth'
        b+=f=='sixth'
    assert a and b
    print('[PASS]',len(rows),'conditional secants,',a,'fifth and',b,'sixth threshold cases')

if __name__=='__main__':
    check()
