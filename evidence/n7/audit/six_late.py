"""Strongest fourth, independent symbolic, rank and likelihood checks. No subdivisions."""
from fractions import Fraction as F
from itertools import islice,permutations,product
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
from sympy import symbols,cancel,diff

if not __debug__:raise RuntimeError("Run without -O")
n7=Path(__file__).resolve().parents[1]
S=1<<26
half=F(1,2)


def eq(a,b):assert cancel(a-b)==0
def D(v,h,t):return 2+t*v*(h-v)
def K(v,h,t):return (v+h)/D(v,h,t)
def P(v,h,t):return (v+h)*D(v,h,t)/(4*h)
def M2(X,h,t):return X+(h*h-X)*(1-t*X)**2/((2-t*X)**2-t*t*X*h*h)


x,z,c,d,t,u,v,U,b,r,p,q,a,l,s,e,h=symbols("x z c d t u v U b r p q a l s e h")
V=u*u
m=1-t*V
B=lambda h:4*m-t*t*V*(h*h-V)
eq((M2(V,d,t)-M2(V,z,t))/(d-z),4*m**3*(d+z)/(B(d)*B(z)))
eq((P(v,d,t)-P(v,z,t))/(d-z),-v*(2-t*(v*v+d*z))/(4*z*d))
eq((K(v,d,t)-K(v,z,t))/(d-z),2*(1-t*v*v)/(D(v,d,t)*D(v,z,t)))
eq((P(U,1,t)-P(v,1,t))/(U-v),(2+t*(1-U*U-v*U-v*v))/4)
eq((K(U,1,t)-K(v,1,t))/(U-v),(1-t*K(v,1,t)*(1-v-U))/D(U,1,t))
eq((z*r*r-d*l*l)/(d-z),(l+r)*(z*r-d*l)/(d-z)+l*r)
for i in (1,-1):
    # Move the input at speed s and reduce the fifth ability at speed one.
    def directional(expr):return (s*diff(expr,u)-diff(expr,e)).subs(u,r*e)
    L=t*e*e
    eq(e*directional(P(i*u,e,t)),i*(s*(2+L*(1-3*r*r))+r*(2-L*(1+r*r)))/4)
    eq(directional(K(i*u,e,t)),(2*(L*r*r-1)+i*s*(2-L*(1-2*i*r-r*r)))/(2+i*L*r*(1-i*r))**2)
eq(diff(K(v,h,t),v)*D(v,h,t)**2,2-2*t*h*h+t*(h+v)**2)
eq(diff(P(v,h,t),v),(2+t*(h*h-3*v*v))/(4*h))
eq(F(4,27)-b*(1-b)**2,(1-3*b)**2*(4-3*b)/27)
eq(F(1,2)-2*b*(1-b),(1-2*b)**2/2)
eq(F(4,27)-b*b*(1-b*b)**2,(1-3*b*b)**2*(4-3*b*b)/27)
assert (F(193,1000))**2>F(1,27)
assert (193*(S//4)+999)//1000>F(193,1000)*(S//4)
print("[PASS] moment and branch secants, clipping, directional derivatives and sharp terminal constants")


start={''.join(w) for w in permutations('123456') if w[0]<w[1]<w[2] and w[3]=='6' and w[4]>w[5]}
zd={w for w in start if w[2]<w[5]}
zc={w for w in start-zd if w[2]<w[4]}
xd={w for w in start-zd-zc if w[0]<w[5]}
assert zd=={"123654"}
assert zc==set("234651 134652 124653".split())
assert xd==set("125643 135642 145632".split())
assert start-zd-zc-xd==set("345621 245631 235641".split())
print("[PASS] 10 decreasing-tail ranks, exclusions 1+3+3, 3 representatives")


def posterior(seq,stop=6,details=None,a=half,b=half,k=0,yes=0):
    if not a+b:return F(0)
    if yes==4:return a
    if k-yes==4:return b
    if details is not None and k==4:
        details.append((2*yes-4,abs(a-b)/(a+b)))
    if k==stop:return max(a,b)
    h=seq[k]
    cut=min(F(1),max(F(-1),(b-a)/(h*(a+b))))
    p=(1-cut)/2
    q=h*(1-cut*cut)/4
    u,v=a*(p+q),b*(p-q)
    return posterior(seq,stop,details,u,v,k+1,yes+1)+posterior(seq,stop,details,a-u,b-v,k+1,yes)


def value(seq,M,stop=6):return 4*(posterior([M*r for r in seq],stop)-half)/M
def gradient(p,M,j):
    # Independent likelihood differentiation in both states, including the physical scale.
    dM=F(1,2)/M if j==3 else F(0)
    def walk(A,B,U,V,k,y):
        if y==4:return A,U
        if k-y==4:return B,V
        if k==6:return (A,U) if A>B else (B,V)
        h=p[k]*M
        dh=p[k]*dM+M*(k==j and j!=3)
        u=(B-A)/(h*(A+B))
        assert abs(u)!=1
        if abs(u)>1:return walk(A,B,U,V,k+1,y+(u<0))
        du=(V-U-u*(dh*(A+B)+h*(U+V)))/(h*(A+B))
        r=(1-u)/2
        s=h*(1-u*u)/4
        dr=-du/2
        ds=dh*(1-u*u)/4-h*u*du/2
        a=A*(r+s)
        b=B*(r-s)
        da=U*(r+s)+A*(dr+ds)
        db=V*(r-s)+B*(dr-ds)
        v0,t0=walk(a,b,da,db,k+1,y+1)
        v1,t1=walk(A-a,B-b,U-da,V-db,k+1,y)
        return v0+v1,t0+t1
    f,g=walk(half,half,F(0),F(0),0,0)
    return 4*(g-(f-half)*dM/M)/M


def run(exe,rows):
    data="".join(" ".join(map(str,row))+"\n" for row in rows)
    ans=subprocess.run([exe],input=data,text=True,capture_output=True,check=True)
    out=[tuple(map(int,line.split())) for line in ans.stdout.splitlines()]
    assert len(rows)==len(out)
    return out


def grid(vals,scale=S):
    assert all(int(x*scale)==x*scale for x in vals)
    return [int(x*scale) for x in vals]


def conditional(exe,zd):
    cases=[]
    for z,u in [(F(3,8),F(0)),(F(3,8),F(3,8)),(half,F(3,8)),(F(3,4),F(3,4))]:
        for M,d,agree in product((F(1,8),F(15,16)),(z+F(1,1024),F(7,8)),[0,1]):
            cases.append((u,z,d,F(15,16) if zd else F(1,4),M,agree))
    rows=[[0,agree,*grid((u,z,d,c,M*M)),0] for u,z,d,c,M,agree in cases]
    for case,(bound,) in zip(cases,run(exe,rows)):
        u,z,d,c,M,agree=case
        def score(tail):
            return posterior([0,0]+[M*r for r in tail],a=(1+M*u)/2,b=(1-M*u)/2,k=2,yes=1+agree)
        if zd:
            old,new=(z,1,c,d),(d,1,c,z)
        else:
            old,new=(z,1,d,c),(d,1,z,c)
        sec=4*(score(new)-score(old))/(M*(d-z))
        assert bound<=S*sec
        if zd:assert sec>F(2*agree-1,24)
    print(f"[PASS] {len(cases)} {'third-sixth' if zd else 'third-fifth'} secants with both opening signs and null dissent")


def xd_cases(exe):
    cases=[]
    for M in [F(1,8),F(13,16)]:
        for i,vals in enumerate(((2,6,15,13,12),(3,11,15,13,7),(4,13,15,11,6))):
            x,y,z,c,d=[F(j,16) for j in vals]
            cases.append((i,x,y,z,c,d,M))
    # Select a fifth ability just above the split-confirmation threshold.
    for M in [F(1,8),F(5,8)]:
        for y in [F(25,32),F(31,32)]:
            z=F(127,128)
            d,x=F(1,1024),F(1,2048)
            L=M*M
            k=K(K(K(-x/2,y,L),z,L),1,L)
            c=F(int(k*2**20)+64,2**20)
            assert c<z and c>k
            cases.append((1 if c>y else 2,x,y,z,c,d,M))
    rows=[[1,i,*grid((x,y,z,c,d,M*M),S//4)] for i,x,y,z,c,d,M in cases]
    counts=[0]*4
    for params,flags in zip(cases,run(exe,rows)):
        i,x,y,z,c,d,M=params
        kept,direct,center,cmp,small=flags
        seq=(x,y,z,1,c,d)
        f=value(seq,M)
        live=f>value(seq,M,5)
        assert kept or not live
        if not kept:continue
        rank=sorted(seq)
        rivals="345621 245631 235641 346521 356421 456321".split()
        scores=[value([rank[int(k)-1] for k in word],M) for word in rivals]
        if direct:
            assert max(scores)>f
            counts[0]+=1
        if center:
            assert max(scores[:3])>f
            counts[1]+=1
        new=value((d,y,z,1,c,x),M)
        if cmp:
            assert new>f
            counts[2]+=1
        if small and live:
            assert new>f
            counts[3]+=1
    assert min(counts)>0
    print(f"[PASS] first-sixth, {counts[0]} direct, {counts[1]} centered, {counts[2]} secants, {counts[3]} small")


def centers(exe):
    cases=[]
    for w in sorted(zc|xd):
        rank=[F(k,32) for k in (3,11,17,23,29,32)]
        seq=[rank[int(j)-1] for j in w]
        for j in range(6):cases.append((seq,F(13,16),j))
    rows=[[2,j,*grid((*seq[:3],*seq[-2:],M*M))] for seq,M,j in cases]
    for (seq,M,j),(l,h,g,q) in zip(cases,run(exe,rows)):
        assert l<=(value(seq,M)-1)*S<=h
        assert g<=gradient(seq,M,j)*S<=q
    print(f"[PASS] {len(cases)} score and exact likelihood partial enclosures")


with tempfile.TemporaryDirectory(prefix="six_late_probes_") as work:
    compiler=[os.environ.get("CXX","c++"),"-std=c++17","-ftrapv","-O0"]
    if sys.platform=="darwin" and shutil.which("xcrun"):
        sdk=Path(subprocess.check_output(["xcrun","--show-sdk-path"],text=True).strip())
        compiler+=["-isystem",str(sdk/"usr/include/c++/v1")]
    def build(folder,n,body):
        # Only include the audited declarations and functions, never a traversal.
        path=n7/folder
        with (path/"verify.cpp").open() as f:code="".join(islice(f,n))
        if folder=="six_zd":code+='\n#endif\n'
        code+='\n#include <iostream>\nint main(){long long i,j,x[6];while(std::cin>>i>>j){for(auto&v:x)std::cin>>v;\n'+body+'\n}}\n'
        exe=Path(work)/folder
        subprocess.run([*compiler,"-I",str(path),"-x","c++","-","-o",str(exe)],input=code,text=True,check=True)
        return exe
    e=build("six_zd",94,r"""
       std::cout<<cond(pt(x[0]),pt(x[1]),pt(x[2]),pt(x[3]),pt(x[4]),j).l<<"\n";
    """)
    conditional(e,True)
    e=build("six_xd",149,r"""
       if(i==0) {
          using ct::pt;
          std::cout<<ct::cond(pt(x[0]),pt(x[1]),pt(x[2]),pt(x[3]),pt(x[4]),j).l<<"\n";
       } else if(i==1) {
          Box b;for(int k=0;k<6;k++)b[k]=point(x[k]);
          bool ok=trim(b,j);
          std::cout<<ok<<" "<<(ok&&direct(b,j))<<" "<<(ok&&center(b,j))<<" "<<(ok&&Xd{}.cmp(b))<<" "<<(ok&&Small{}.prove(b))<<"\n";
       } else {
          using ct::pt;
          ct::Tree T{{pt(x[0]),pt(x[1]),pt(x[2]),1,pt(x[3]),pt(x[4])},pt(x[5])};
          auto z=T.go();
          std::cout<<z.score.l<<" "<<z.score.h<<" "<<z.grad[j].l<<" "<<z.grad[j].h<<"\n";
       }
    """)
    conditional(e,False)
    centers(e)
    xd_cases(e)
