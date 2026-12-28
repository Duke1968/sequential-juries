"""Exact six-vote posterior calculations and independent bounded probes. No subdivisions."""
from fractions import Fraction as F
from itertools import permutations,product
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
from sympy import symbols,cancel,diff

if not __debug__:raise RuntimeError("Run without -O")
n7=Path(__file__).resolve().parents[1]
S=1<<24
half=F(1,2)


def eq(a,b):assert cancel(a-b)==0
def D(v,h,t):return 2+t*v*(h-v)
def P(v,h,t):return (h+v)*D(v,h,t)/(4*h)
def K(v,h,t):return (h+v)/D(v,h,t)
def moment(x,h,t):return x+(h*h-x)*(1-t*x)**2/((2-t*x)**2-t*t*x*h*h)
def m(h,t):return (12-4*t*h*h+t*t*h**4)*F(1,16)


a,v,u,b,t,x,d,y,w=symbols('a v u b t x d y w')
# Live 3-1 scores in units of d. The signed argument is toward the trailer.
old=a+v*v/a+P(v,a,t)*(1-K(v,a,t))**2
clipped=1+v*v
active=clipped+P(v,1,t)*(a-K(v,1,t))**2/a
k=1-t*v*v
Z=(1+a*a)*(1+k)+2*a*k-(1+a)*v*(1+k-t*a)-2*v*v
eq((active-old)/(1-a),k*k*Z/(4*a*D(v,1,t)*D(v,a,t)))
U=4*(1-a)*(1+v)-(a*a-v*v)-2*t*v*((a-v)**2+2*v*(1-a*v))-t*t*v*v*(a*a-v*v)
eq((clipped-old)/(1-a),(a-v)*U/(4*a*D(v,a,t)*(1-a)))
# For 2-2, let new/old second gains refer to the surviving sign.
C,E,F1,G=symbols("C E F1 G")
p1=1+v*v
p0=a+v*v/a
eq((p1+C+E-p0-F1-G)/(1-a),
   (p1+C-p0-F1)/(1-a)+(p1+E-p0-G)/(1-a)-1+v*v/a)
eq((moment(b*b,1,t)-moment(b*b,a,t))/(1-a),
   4*(1+a)*(1-t*b*b)**3/(((2-t*b*b)**2-t*t*b*b)*((2-t*b*b)**2-t*t*b*b*a*a)))
eq(((d-b)**2/(2*d)-(x-b)**2/(2*x))/(d-x),(1-b*b/(x*d))/2)
eq(diff(moment(b,y,t),b).subs(b,0),m(y,t))
# High-w conditional paths and terminal mass secants.
for i in [1,-1]:
    eq((P(i*b,w,t)-P(i*b,1,t))/(1-w),i*b*(2-t*(w+b*b))/(4*w))
    eq((K(i*b,w,t)-K(i*b,1,t))/(1-w),-2*(1-t*b*b)/(D(i*b,w,t)*D(i*b,1,t)))
    du=(v-u)/(1-w)
    A=(K(i*u,w,t)+K(i*v,1,t))/2
    B=(D(i*u,w,t)+D(i*v,1,t))/2
    E=i*(u+v)/2
    C=(w+1)/2
    eq((K(i*v,1,t)-K(i*u,w,t))/(1-w),(1-A*t*E+i*(1-A*t*(C-2*E))*du)/B)
    eq((P(i*v,1,t)-P(i*u,w,t))/(1-w),
       i*((t*C+(2-t*(u*u+u*v+v*v))*C/w)*du+(u+v)*(t*w-2+t*(u*u-u*v+v*v))/(2*w))/4)
    eq((P(i*v,d,t)-P(i*u,d,t))/(v-u),i*(2+t*(d*d-u*u-u*v-v*v))/(4*d))
    eq((K(i*v,d,t)-K(i*u,d,t))/(v-u),
       i*(2-t*(K(i*v,d,t)+K(i*u,d,t))*(d-i*(u+v)))/(D(i*u,d,t)+D(i*v,d,t)))
eq(4-b*(2+b-b*b)**2,(1-b)**2*(4+4*b-b**3))
print("[PASS] signed active and clipped reversal, moment, weighted branch and terminal secants")


start={''.join(w) for w in permutations("123456") if w[2]=="6" and w[0]<w[1]}
middle={w for w in start if w[3]>max(w[-2:])}
last={w for w in middle if w[0]>max(w[-2:])}
assert (len(start),len(middle))==(60,20)
assert last==set("346512 346521 356412 356421 456312 456321".split())
assert {p for p in last if p[-1]<p[-2]}==set("346521 356421 456321".split())
print("[PASS] strongest third: 60 increasing openers, 20, 6, three representatives")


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
def witness(nums,den,word):return posterior([F(nums[int(i)-1],den) for i in word])


for nums,den,u,v in [((2,12,85,86,87,100),270,"356412","356421"),
                     ((1,2,8350,8436,9176,10000),170000,"456312","456321"),
                     ((34,67,83511,84356,91762,100000),1715000,"456312","456321")]:
    assert witness(nums,den,u)==witness(nums,den,v)
    branches=[]
    posterior([F(nums[int(i)-1],den) for i in u],details=branches)
    assert all(z>=F(nums[0],den) for _,z in branches)
p=(40,48,51,66,99,100)
assert witness(p,1000,"156342")-witness(p,1000,"156432")>F(13771,10**8)
p=(80,81,97,98,99,100)
assert witness(p,500,"243651")>witness(p,500,"246351")>witness(p,500,"345621")+F(79376,10**9)
# At w=l the fourth dissent from l has exactly zero probability.
for M in (F(1,16),F(15,16)):
    t=M*M
    x,y=F(19,32),F(29,32)
    V=K(-x/2,y,t)
    l,h=K(V,1,t),K(-V,1,t)
    for w in (l-F(1,8192),l,l+F(1,8192)):
        r=K(-l if w>l else -h,w,t)
        c,d=r,(r+min(x,w))/2
        seq=(x,y,1,w,c,d)
        live=[]
        inc=posterior([M*a for a in seq],details=live)
        assert min(z for m0,z in live if m0==0)==M*r
        rev=posterior([M*a for a in (*seq[:4],d,c)])
        assert rev>=inc and (rev>inc or all(z>=M*c for _,z in live))
print("[PASS] 3 copier ties, 2 failed shortcuts and 6 exact seam comparisons")

def harness(folder,macro,body,rows,exe):
    source=f'#define {macro}\n#include "{folder}/verify.cpp"\n#include <iostream>\nint main(){{\n'+body+'\n}\n'
    subprocess.run([*compiler,"-I",str(n7),"-x","c++","-","-o",str(exe)],input=source,text=True,check=True)
    assert all(int(x*S)==x*S for row in rows for x in row)
    data="".join(" ".join(str(int(r*S)) for r in row)+"\n" for row in rows)
    out=subprocess.run([exe],text=True,input=data,capture_output=True,check=True)
    answers=[tuple(map(int,line.split())) for line in out.stdout.splitlines()]
    assert len(answers)==len(rows)
    return answers


def relative(b,h,d,m,t):
    def gain(v,r):return max(0,r-v)**2/r
    if b>=h:return gain(b,d) if m!=2 else F(0)
    return gain(b,h)+sum(P(i*b,h,t)*gain(K(i*b,h,t),d)
                          for i in (1,-1) if 1+i*m!=3)


def reversal(exe):
    body="""
    I v,x,T;
    while(std::cin>>v>>x>>T){
       R b(v,v),a(x,x),t(T,T);
       for(int m:{-2,0,2}){
          R q=corr(b,a,t,m);
          if(!m)q=big(q,tfast(b,a,t));
          std::cout<<q.l<<" ";
       }
       std::cout<<"\\n";
    }"""
    rows=[(b,a,t) for a,t in product([F(1,512),F(7,32),half,F(31,32),F(1023,1024)],
                                      [F(0),F(1,16),F(15,16),F(1)])
          for b in (F(0),a/2,a-F(1,1024),a,(a+1)/2,F(1))]
    res=harness("six_tail12","TAIL12_INCREASING_FOURTH",body,rows,exe)
    for (b,a,t),out in zip(rows,res):
        for m0,l in zip((-2,0,2),out):
            H=(relative(b,F(1),a,m0,t)-relative(b,a,F(1),m0,t))/(1-a)
            assert l<=H*S
            if m0 and b<a:assert H>0
            if b>=a:assert H>=0
    print(f"[PASS] {3*len(rows)} conditional reversal bounds at both 3-1 signs and ties")


def insertion(exe):
    body="""
    I z[6];
    while(std::cin>>z[0]){
       Box b;
       for(int i=0;i<6;i++){
           if(i)std::cin>>z[i];
           b[i]=R(z[i],z[i]);
       }
       auto [x,y,w,c,d,t]=b;
       R lower=ms(t)*ms(t*sq(y))*ms(t*sq(x));
       std::cout<<coef(x,y,w,t).l<<" "<<cost(x,y,w,d,t).h<<" "
                <<lower.l<<" "<<loss(x,y,w,d,t).h<<"\\n";
    }"""
    cases=[]
    orders=((18,24,29),(18,29,24),(24,29,18))
    for (x,y,w),d,M in product(orders,[7,13,17],[F(1,8),F(15,16)]):
        cases.append((F(x,32),F(y,32),F(w,32),F(1,8),F(d,32),M))
    rows=[(*p[:5],p[5]**2) for p in cases]
    out=harness("six_tail12","TAIL12_INCREASING_FOURTH",body,rows,exe)
    counts=[0,0]
    for (x,y,w,c,d,M),(a,b,h,l) in zip(cases,out):
        delta=4*w/d**2*(value((d,x,y,1,w,c),M,5)-value((x,y,1,w,c,d),M,4))
        for k,(p,q) in enumerate(((a,b),(h,l))):
            if q>=10*S:
                assert p<S
                continue
            assert p-q<=delta*S
            counts[k]+=1
    assert min(counts)>0
    print(f"[PASS] through-w insertion, {counts[0]} tangent and {counts[1]} moment bounds")


def exchange(exe):
    body="""
    I a[6];
    while(std::cin>>a[0]){
       Box b;
       for(int i=0;i<6;i++){
           if(i)std::cin>>a[i];
           b[i]=R(a[i],a[i]);
       }
       bool asc=a[0]<a[4];
       R p=asc?debt(b[0],b[4],b[3]):debt(b[4],b[0],b[3]);
       std::cout<<fast(b)<<" "<<(asc&&ThirdX{}.wins(b))<<" "<<exchange(b)<<" "<<p.l<<" "<<p.h<<"\\n";
    }"""
    profiles=[]
    for M in (F(1,8),F(15,16)):
        for a in [(2,25,30,23,13),(12,10,31,19,13),(20,24,31,26,22),
                  (25,29,31,28,27),(14,17,20,8,25),(14,26,31,5,20),
                  (3,29,31,6,2),(12,27,30,20,9),(20,28,30,23,3),(25,27,31,26,15)]:
            x,y,w,c,d=[F(j,32) for j in a]
            profiles.append((x,max(F(23,32),y),w,c,d,M))
    rows=[(*p[:5],p[5]**2) for p in profiles]
    out=harness("six_thirdx","ABOVE_FIRST",body,rows,exe)
    counts=[0,0,0]
    for (x,y,w,c,d,M),(A,B,C,L,U) in zip(profiles,out):
        for i,flag in enumerate((A,B,C)):counts[i]+=flag
        slope=(max(0,d-c)**2/d-max(0,x-c)**2/x)/(2*(d-x))
        assert L<=slope*S<=U
        seq=(x,y,1,w,c,d)
        score=value(seq,M)
        ranks=sorted(seq)
        if A:
            opts="345621 346521 235641 245631 356421 456321".split()
            assert max(value([ranks[int(j)-1] for j in word],M) for word in opts)>score
        if B:assert value((d,y,1,w,c,x),M)>score
        if C:assert value((x,y,w,1,c,d),M)>score
    assert min(counts)>0
    print(f"[PASS] {len(rows)} terminal secants, {counts[0]} direct, {counts[1]} first-last, {counts[2]} third-fourth positives")


with tempfile.TemporaryDirectory(prefix="sixtail_probes_") as work:
    compiler=[os.environ.get("CXX","c++"),"-std=c++17","-ftrapv","-O0"]
    if sys.platform=="darwin" and shutil.which("xcrun"):
        sdk=Path(subprocess.check_output(["xcrun","--show-sdk-path"],text=True).strip())
        compiler+=["-isystem",str(sdk/"usr/include/c++/v1")]
    for method in (reversal,exchange,insertion):method(Path(work)/method.__name__)
