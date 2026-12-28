"""Six-voter second-position audit. Exact identities, integer likelihoods and point probes."""
from fractions import Fraction as F
from itertools import islice,permutations,product
from math import gcd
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
def K(v,h,t=1):return (h+v)/D(v,h,t)
def P(v,h,t=1):return (h+v)*D(v,h,t)/(4*h)
def H(X,h,t):return X+(h*h-X)*(1-t*X)**2/((2-t*X)**2-t*t*h*h*X)
def L(X,z,t):return 4*(1-t*X)**3/(((2-t*X)**2-t*t*X)*((2-t*X)**2-t*t*z*z*X))


X,u,v,a,z,t,T,k,h,b=symbols("X u v a z t T k h b")
s=1-(1-T)*(1+k)/(4-k*T)+(1-T)*k*(k-T)/(4-k*T)**2
eq(diff(H(X,z,t),X),s.subs({T:t*X,k:t*(z*z-X)/(1-t*X)}))
eq(diff(s,T)*(4-k*T)**3,2*(2*T*k*(1-k)+k**3+4*k*(1-k)+8))
eq(diff(s,k)*(4-k*T)**3,-4*(1-T)*(T+2)*(2-k))
eq(H(X,1,t)-H(X,z,t),(1-z*z)*L(X,z,t))
eq((2-t*X)**2-t*t*h*h*X-4*(1-t*X)**2,t*X*(4-t*(3*X+h*h)))

eq(H(b*b,h,t),sum(P(i*b,h,t)*K(i*b,h,t)**2 for i in (1,-1)))
for i in (1,-1):
    eq((K(i*a,z,t)-K(i*a,1,t))/(1-z),-2*(1-t*a*a)/(D(i*a,1,t)*D(i*a,z,t)))
    eq((P(i*a,z,t)-P(i*a,1,t))/(1-z),i*a*(2-t*a*a-t*z)/(4*z))
    du=(v-u)/(1-z)
    R=(K(i*u,z,t)+K(i*v,1,t))/2
    den=(D(i*u,z,t)+D(i*v,1,t))/2
    E=i*(u+v)/2
    C=(1+z)/2
    eq((K(i*v,1,t)-K(i*u,z,t))/(1-z),(1-R*t*E+i*(1-R*t*(C-2*E))*du)/den)
    eq((P(i*v,1,t)-P(i*u,z,t))/(1-z),
       i*((t*C+(2-t*(u*u+u*v+v*v))*C/z)*du+t*(u+v)/2-(u*(2-t*u*u)+v*(2-t*v*v))/(2*z))/4)
    eq((P(i*v,h,t)-P(i*u,h,t))/(v-u),i*(2+t*(h*h-u*u-u*v-v*v))/(4*h))
    eq((K(i*v,h,t)-K(i*u,h,t))/(v-u),
       i*(2-t*(K(i*v,h,t)+K(i*u,h,t))*(h-i*(u+v)))/(D(i*u,h,t)+D(i*v,h,t)))
# Through-three score D of highz and Jensen remainder.
A,B,r,q,m=symbols("A B r q m")
eq(1+B-z-A/z,(1-z)*(1-A/z)-(A-B))
eq(q*q+m*a*a-r*r-(q*q+a*a-r*r-(1-m)*a*a),0)
assert s.subs({k:0,T:F(1,4)})==F(13,16)
assert (4+3*F(15,16)**2)/(16*F(5,6))<half
assert F(21,40)+F(29,64)<1
assert (F(5,6)-F(3,4))/2>F(1,32)
assert F(3,4)<F(5,6)
print("[PASS] moment, tangent slopes, secants, reversal and high-z constants")


def likelihood(seq,stop=None):
    # Integrate the two affine densities over the exact integer cut, starting
    # with masses 1,1. Cancel a common factor before each branching.
    if stop is None:stop=len(seq)
    def rec(i,a,b,y):
        if y==4:return a
        if i-y==4:return b
        if i==stop:return max(a,b)
        g=gcd(a,b)
        a,b=a//g,b//g
        n,r=seq[i].numerator,seq[i].denominator
        den,cut=n*(a+b),r*(b-a)
        if abs(cut)>=den:
            return g*rec(i+1,a,b,y+(cut<0))
        total=4*r*den*den
        p=(den-cut)*(2*r*den+n*(den+cut))
        q=(den-cut)*(2*r*den-n*(den+cut))
        lhs=rec(i+1,a*p,b*q,y+1)
        rhs=lhs if i==0 else rec(i+1,a*(total-p),b*(total-q),y)
        return F(g*(lhs+rhs),total)
    return rec(0,1,1,0)/2


def rank_score(vals,word):return likelihood([vals[int(i)-1] for i in word])
def f(seq,M,k=6):
    return (likelihood([M*a for a in seq],k)-half)/M


samples=[
    ((8,9,13,14,15,16),25,"235641"),
    ((6,87,90,92,96,97),1100,"245631"),
    ((6,7,10,11,12,13),19,"345621"),
    ((12,24,83,91,94,100),1000,"346521"),
    ((13,14,104,105,106,118),1237,"356421"),
    ((5,6,1076,1077,1088,1367),4222,"456321")]
for nums,den,w in samples:
    h=[F(n,den) for n in nums]
    best=rank_score(h,w)
    assert all(rank_score(h,p)<best for p in permutations("123456") if "".join(p)!=w)
print("[PASS] 6 x 720 exact likelihood scans with six distinct strict winners")


x,y,M,d=F(1,8),F(3,16),half,F(1,64)
u,v=K(-x/2,y),K(x/2,y)
l,s,m=K(u,M),K(-u,M),K(v,M)
assert d<min(x,l/2,(l-s)/2,6*(m-l))
for j in (1,8,16,24):
    c=d/4**j
    w=l+c/2
    r=K(-l,w)
    gap=P(-x/2,y)*P(u,M)*P(-l,w)*(H(r*r,c,1)-r*r)/(4*d)
    assert gap>0 and r<c<K(-r,d)
    for suffix in [(),(c/2,)]:
        assert likelihood((x,y,M,w,c,d,*suffix))-likelihood((x,y,M,w,d,c,*suffix))==gap
print("[PASS] exact spacing counterexamples with and without an appended copier")


def classify(x,z,w,c,d):
    if min(z,w)>=F(3,4):return "local"
    if z>=F(5,6) and max(w,c,d)<=F(3,4):return "high"
    if w>=F(3,4):
        assert z<=F(3,4)
        return 4
    if z>=F(5,6):
        assert max(c,d)>F(3,4)
        return 5 if d>=F(3,4) else 6
    assert max(x,c,d)>F(5,6)
    return 1 if x>=F(5,6) else 2 if c>=F(5,6) else 3


cuts=(F(1,8),half,F(5,8),F(3,4),F(4,5),F(5,6),F(7,8))
assert {classify(*v) for v in product(cuts,repeat=5) if v[1]>=half and max(v)>F(5,6)}=={
    "local","high",1,2,3,4,5,6}
print("[PASS] complete cut cells including 3/4, 5/6 and half endpoints")

def probe(path,count,body,cases,scale):
    path=n7/path
    exe=Path(work)/path.parent.name
    with path.open() as src:driver="".join(islice(src,count))
    driver+='\n#include <iostream>\nint main(){I v[6];while(std::cin>>v[0]){for(int i=1;i<6;i++)std::cin>>v[i];\n'+body+'\n}}\n'
    subprocess.run([*compiler,"-I",str(path.parent),"-x","c++","-","-o",str(exe)],input=driver,text=True,check=True)
    assert all(int(x*scale)==x*scale for row in cases for x in row)
    data="".join(" ".join(str(int(x*scale)) for x in row)+"\n" for row in cases)
    proc=subprocess.run([exe],input=data,text=True,capture_output=True,check=True)
    lines=[tuple(map(int,line.split())) for line in proc.stdout.splitlines()]
    assert len(lines)==len(cases)
    return lines


def highz():
    cases=[]
    for M in [F(3,16),F(15,16)]:
        for x,z in [(F(3,32),F(27,32)),(F(7,8),F(63,64)),(F(63,64),F(27,32))]:
            for h in [F(1,32),F(5,8),F(3,4)]:
                cases.append((x,z,M,h,h-F(1,256),h/2))
    body=r"""
    B a;for(int i=0;i<6;i++)a[i]=R(v[i],v[i]);
    auto [x,z,t,h,j,l]=a;
    std::cout<<minscore(x,z,t,h)<<" "<<prev(x,z,t,h,j,l)<<" "<<tail(x,z,t,h,j,l)<<" "<<ok(a)<<"\n";
    """
    rows=[(x,z,M*M,h,j,l) for x,z,M,h,j,l in cases]
    results=probe("six_highz/verify.cpp",86,body,rows,S)
    for (x,z,M,h,j,l),(m,E,F0,passed) in zip(cases,results):
        prefix=(x,1,z)
        new=(*sorted((x,z,h)),1,j,l)
        base=f(prefix,M,3)
        new4=f(new,M,4)
        A=f(new,M)
        B=f((*sorted((x,z,h,j,l))[2:],1,*sorted((x,z,h,j,l))[:2][::-1]),M)
        assert m<=S*(new4-base)
        assert F0<=S*(A-new4)
        for v in permutations((h,j,l)):
            old=f((*prefix,*v),M)
            assert (old-base)*S<=E
            assert max(A,B)>old
            if m+F0>E:assert A>old
        assert passed
    print(f"[PASS] {len(cases)} high-z prefixes and {6*len(cases)} stopped tails")


def order():
    cases=[]
    for M in [F(3,16),F(15,16)]:
        for x,z,w in [(F(19,32),F(3,4),F(3,4)),(F(31,32),F(63,64),F(3,4)),
                      (F(1,32),F(63,64),F(7,8)),(F(3,4),F(15,16),F(59,64))]:
            for c,d in [(F(1,32),F(7,8)),(F(17,32),F(3,16)),(F(31,32),F(1,128))]:
                cases.append((x,z,M,w,c,d))
    rows=[(x,z,M*M,w,c,d) for x,z,M,w,c,d in cases]
    body=r"""
    Box b;for(int i=0;i<6;i++)b[i]=point(v[i]);
    Sec s;s.t=b[2];s.w[1]=b[3];
    std::cout<<s.before(b[0]/2,b[1]).l<<" "<<s.yes(b)<<"\n";
    """
    results=probe("six_sec_order/verify.cpp",78,body,rows,S//4)
    copies=0
    for (x,z,M,w,c,d),(l,passed) in zip(cases,results):
        a=x/2
        t=M*M
        def J(h,j):return sum(P(i*a,h,t)*H(K(i*a,h,t)**2,j,t) for i in [1,-1])
        assert l<=S//4*(J(z,F(1))-J(F(1),z))/(2*w*(1-z))
        base=f((x,1,z,w,c,d),M)
        alt=f((x,z,1,w,c,d),M)
        rev=f((x,1,z,w,d,c),M)
        if c>d:assert alt>base
        assert max(alt,rev)>base
        if K(K(a,1,t),z,t)>=w:copies+=1
        assert passed
    assert copies
    print(f"[PASS] {len(cases)} two-order comparisons with {copies} copied fourth histories")


def direct():
    profiles=[(28,26,19,11,6),(13,23,21,29,5),(11,22,21,5,29),
              (13,22,28,7,5),(13,28,21,4,25),(13,28,21,25,4)]
    cases=[(*[F(n,32) for n in p],F(9,16)) for p in profiles]
    body=r"""
    A b;for(int i=0;i<6;i++)b[i]=R(v[i],v[i]);
    std::cout<<contract(b)<<" "<<ok(b)<<"\n";
    """
    answers=probe("six_second/direct.cpp",13,body,cases,S)
    for k,((x,z,w,c,d,t),(keep,yes)) in enumerate(zip(cases,answers),1):
        M=F(3,4)
        assert keep and yes and classify(x,z,w,c,d)==k
        a=(x,1,z,w,c,d)
        vals=sorted(M*r for r in a)
        assert max(rank_score(vals,p) for p in ("345621","346521","245631"))>likelihood(tuple(M*r for r in a))
    print("[PASS] direct comparison on all six residual charts")


with tempfile.TemporaryDirectory(prefix="six_second_probes_") as work:
    compiler=[os.environ.get("CXX","c++"),"-std=c++17","-ftrapv","-O0"]
    if sys.platform=="darwin" and shutil.which("xcrun"):
        sdk=Path(subprocess.check_output(["xcrun","--show-sdk-path"],text=True).strip())
        compiler+=["-isystem",str(sdk/"usr/include/c++/v1")]
    highz()
    order()
    direct()
