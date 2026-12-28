from n7.core.exact import rho,joint
from fractions import Fraction as F
from random import Random
from subprocess import run
from pathlib import Path
import sys
Pth=Path(sys.argv[1])
S=2**26
r=Random(628)
n=0; easy=0
inputs=[];values=[]
while len(inputs)<150:
    M=r.choice([F(1,2),F(999,1000),F(1,1000)])
    x,y=F(r.randint(1,5000),10000),F(r.randint(1,5000),10000)
    if len(inputs)%10==0:x,y=F(1,2),F(1,4)
    z,b=F(r.randint(1,9999),10000),F(r.randint(7500,9999),10000)
    c,d=sorted([F(r.randint(1,9999),10000),F(r.randint(1,9999),10000)],reverse=True)
    if len({x,y,z,b,c,d})<6 or max(z,b,c)<F(5,6):continue
    h=x/2;t=M*M
    u=h if h>=y else (y+h)/(2+t*h*(y-h))
    p=F(1) if h>=y else (y+h)*(2+t*h*(y-h))/(4*y)
    if u>F(1,4):continue
    v=F(0) if h>=y else (y-h)/(2-t*h*(y+h))
    a=sorted([x,y,z,b,c,d,1])
    s=sorted([z,b,c,d])
    def val(seq):
        p=''.join(str(a.index(h)) for h in seq)
        A=[M*w for w in a]
        q=rho(A,p)
        assert q==joint(A,p)
        return S*(q-F(1,2))/M
    old=val([x,y,z,b,1,c,d])
    new=val([*s[1:],1,s[0],x,y])
    ado=val([a[j] for j in [3,4,5,6,2,1,0]])
    rows=[r.choice([0,2**16,2**20])]+[int(S*q) for q in (u,v,x,y,z,b,c,d,t)]
    inputs.append(' '.join(map(str,rows)))
    values.append((p,old,new,ado))
out=run([str(Pth/'bounds')],input='\n'.join(inputs)+'\n',capture_output=True,text=True,check=True)
assert len(out.stdout.splitlines())==len(values)
for line,(p,old,new,ado) in zip(out.stdout.splitlines(),values):
    a,b,target,rank,e=map(int,line.split())
    assert p*a+(1-p)*b>=old and target<=new and rank<=ado
    assert not e or old<max(new,ado)
    easy+=e
print('[PASS]',len(values),'score enclosures via gains and joint likelihoods,',easy,'easy acceptances')
