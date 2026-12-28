"""Independent weak-pair, small-opening and separated five-observation audit."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import islice, permutations, product
from math import gcd, comb, factorial, prod
from pathlib import Path
import os
import sys
import shutil
import subprocess
import tempfile
from sympy import cancel, diff, symbols, ZZ
from sympy.polys.rings import ring


if not __debug__: raise RuntimeError("run without -O")
n7=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(n7.parent))
from n7.pair import rule

def K(v,b,t=1):return (b+v)/(2+t*v*(b-v))
def P(v,b,t=1):return (b+v)*(2+t*v*(b-v))/(4*b)
def eq(a,b):assert cancel(a-b)==0

# Derive middle-swap inequalities by summing both second-ballot signs.
def middle():
    R,v,z,t=ring("v,z,t",ZZ)
    one=R.one
    def first(a,b,u):
        H=2+t*u*(a-u)
        L=a+u
        N=b*H+L
        M=b*H-L
        Dp=2*H**2+t*L*M
        Dm=2*H**2-t*L*N
        # P(u,a) P(+K,b) K(+K,b)^2 = L*N^3/(16*a*b*Dp)
        moment=(L*(N**3*Dm+M**3*Dp)).exquo(4*b),4*a*Dp*Dm
        support=(L*N*Dp,16*H**2)
        return moment,support
    def add(q,r,sign):
        a,b=q
        c,d=r
        return a*d+sign*c*b,b*d
    def positive(p,degs):
        # Independent Bernstein conversion. Affinely shift the interval
        # to [0,1], then use y^j=sum_i C(i,j)/C(n,j)*B_i^n(y).
        assert tuple(p.degree(i) for i in range(3))==degs
        terms={idx:int(w) for idx,w in p.items()}
        for i,(n,lo,d) in enumerate(zip(degs,(0,1,0),(2,2,4))):
            shift=defaultdict(int)
            for idx,val in terms.items():
                k=idx[i]
                for j in range(0 if lo else k,k+1):
                    shift[idx[:i]+(j,)+idx[i+1:]]+=val*comb(k,j)*d**(n-k)
            bern=defaultdict(int)
            for idx,val in shift.items():
                j=idx[i]
                val*=factorial(j)*factorial(n-j)
                for k in range(j,n+1):
                    bern[idx[:i]+(k,)+idx[i+1:]]+=val*comb(k,j)
            terms=bern
        assert len(terms)==prod(n+1 for n in degs) and min(terms.values())>0
        return len(terms)
    gains=[]
    total=0
    for u in [v,-v]:
        old,po=first(one,z,u)
        new,pn=first(z,one,u)
        gains.append(add(new,old,-1))
        num,den=add(po,pn,-1)
        total+=positive(((1-z*z)*den-8*num).exquo((1-z)*t),(11,3,4))
    num,den=add(*gains,1)
    total+=positive((24*num-(1-z*z)*den).exquo(1-z),(32,15,17))
    assert total==9984


def identities():
    u,v,a,b,t,C,e,x,Z=symbols("u v a b t C e x Z")
    r=K(v,b,t)
    s=K(-v,b,t)
    p=P(v,b,t)
    eq(p*r-(1-p)*s,v)
    eq(p*(r-v)+(1-p)*(s+v),(b*b-v*v)*(1-t*v*v)/(2*b))
    eq(diff(p,v),(2+t*(b*b-3*v*v))/(4*b))
    eq(diff(r,b),2*(1-t*v*v)/(2+t*v*(b-v))**2)
    eq(diff(r,v),(2-t*b*b+2*t*b*v+t*v*v)/(2+t*v*(b-v))**2)
    eq(p*diff(r,v)-(1-p)*diff(s,v),1-diff(p,v)*(r+s))
    eq(p*r+(1-p)*s,(b*b+v*v)/(2*b))
    eq(r+s,b/(1-t*t*v*v*(b*b-v*v)/(4*(1-t*v*v))))
    A=t*(b*b-v*v)/(2*(1-t*v*v))
    eq((r*r-s*s)/(v*b),(1-A)/(1-t*v*v*A/2)**2)
    eq((v-r+s)*(2+t*v*(b-v))*(2-t*v*(b+v)),v*t*(b*b-v*v)*(2-t*v*v))
    eq(4*C*P(-u,C,t),(2-t*u*(C+u))**2*K(-u,C,t))
    eq(4*C*(u/2+(C-u)**2/(4*C)-C/4),u*u)
    eq(diff(p,b)/(2*b),-v*(2-t*(b*b+v*v))/(8*b**3))
    eq(diff(p*r*r+(1-p)*s*s,b)/(2*b),
       (1-t*v*v)/(4*(1-t*v*v*A/2)**2))
    eq(p*diff(r**2,b)/(2*b),(1-t*v*v)*r*r/(2*b*b))
    # Topfive perturbation and its derivative controls.
    d=2-t*u*(C+u)
    k=(C-u)/d
    g=(C-u)*d*(e-k)**2/(4*e)
    n=t*(C+2*u)*k
    m=t*(C+2*u)*e
    j=d*(3*k-e)-t*(C+2*u)*(C-u)*(e+k)
    eq(diff(g,u),(e-k)*j/(4*e))
    eq(diff(g,e)/(2*e),d**2*(k/e)*(1-(k/e)**2)/8)
    eq(diff(j,u),-3+2*m+n*(2-n)-2*t*(C-u)*(e+k))
    eq(j/d,2*e*(1-n)-(3-n)*(e-k))
    J=cancel((2*d*j/C).subs({e:C/2,u:C*x,t:Z/C**2}))
    eq(diff(J,Z,2)/2,x*(1+x)*(1-3*x*x))
    eq(diff(J,Z).subs(Z,1),-2*(x-1)*(x+2)*(3*x*x-x-1))
    eq(J.subs(Z,1),(1-x)**2*(4-7*x-3*x*x))
    eq(1-8*x*(1-x)/(1+x)**2,(1-3*x)**2/(1+x)**2)
    # Middle inversion constants, including the integrated dissent bound.
    assert F(5,8)*F(512,841)<F(440,1089)
    eq((F(1,2)-x/3)*(8-12*t*x*(1+x))-2*(1-x)*(2-t*(1+2*x-x*x)),
       4*x/3+2*t*(1-2*x-4*x*x+3*x**3))
    assert F(30,239)+F(1,4)*(F(1,2)-F(7,60))/(2*F(7,10)*F(17,10))<F(1,6)
    assert F(101,512)**2>F(1,27)
    assert (2-F(5,32))**4 < 432*F(23,128)**2
    assert F(3,8)*(1-F(9,16))<F(23,128)
    # Separated second-position constants.
    assert 1/(1-F(3,32)**2/(16*(1-F(3,32))))<F(101,100)
    assert F(12,100)-(F(352,100)-F(8,3))*F(3,32)>0
    assert F(7,64)+F(5,48)+F(9,4096)<F(216,1000)<F(1,4)-F(3,128)
    q=F(9,16)
    assert (q*(1-q*q)/2+F(1,5000))**2>F(1,27)
    assert (4-F(7,8)**2)*(1+F(9,16)**2)>4
    def cubic(w):return w*(2-w)*(4-w)/16
    eq(sum(i*cubic(i) for i in ((1+u)/2,(1-u)/2)),(u**4+2*u*u+21)/128)
    assert (F(3,4)**4+2*F(3,4)**2+21)/128+F(1,5000)<F(45,256)



def likelihood(seq,quota=4,fair=0,seen=None):
    """Conditional state densities, allowing a fixed free opening tally."""
    def rec(i,a,b,yes):
        if i and seen is not None:seen.append(F(abs(a-b),a+b))
        if yes+(fair>0)==quota:return a
        if i-yes+(fair<0)==quota:return b
        if i==len(seq):return max(a,b)
        g=gcd(a,b)
        a,b=a//g,b//g
        n,r=seq[i].numerator,seq[i].denominator
        den,cut=n*(a+b),r*(b-a)
        if abs(cut)>=den:
            return g*rec(i+1,a,b,yes+(cut<0))
        total=4*r*den*den
        p=(den-cut)*(2*r*den+n*(den+cut))
        q=(den-cut)*(2*r*den-n*(den+cut))
        lhs=rec(i+1,a*p,b*q,yes+1)
        rhs=lhs if i==0 and not fair else rec(i+1,a*(total-p),b*(total-q),yes)
        return F(g*(lhs+rhs),total)
    return F(rec(0,1,1,0),2)


def lifting():
    for nums,base,first in (
        ((8,9,10,11,22),300,"34562"),
        ((995,996,997,1000,2000),20000,"24563"),
        ((1,2,3,4,5),13,None)):
        strong=[F(i,base) for i in nums]
        b3,b4,m,L,winners=rule.constants(strong)
        cases={}
        for o in permutations("23456"):
            word=''.join(o)
            seq=[strong[int(i)-2] for i in o]
            history=[]
            v4=likelihood(seq,seen=history)
            v3=likelihood(seq,quota=3)
            assert (v3,v4,min(history))==rule.tree(seq)[:3]
            assert v3+v4==likelihood(seq,fair=1)+likelihood(seq,fair=-1)
            cases[word]=(v3,v4,min(history))
        assert b3==max(s[0] for s in cases.values())
        assert b4==max(s[1] for s in cases.values())
        assert m==min(s[2] for s in cases.values())>0
        assert set(winners)=={o for o,s in cases.items() if s[1]==b4}
        if first:
            assert set(winners)=={first}
            assert likelihood([strong[int(i)-2] for i in first[:4]])<b4
        seq=[F(1,10**15),F(2,10**15)]+strong
        assert L*sum(seq[:2])<b4-b3 and seq[1]<=m
        direct=set()
        for o in permutations("0123456"):
            score=likelihood([seq[int(i)] for i in o])
            if int(o[0])<2:
                strong_word=''.join(i for i in o if int(i)>1)
                v3,v4,_=cases[strong_word]
                assert score<=(v3+v4+L*sum(seq[:2]))/2<b4
            assert score<=b4
            if score==b4:direct.add(''.join(o))
        assert (tuple(sorted(direct)),b4)==rule.solve(seq)



def probe(path,count,body,cases,scale):
    path=n7/path
    exe=Path(work)/path.parent.name
    with path.open() as src:driver="".join(islice(src,count))
    driver+='#endif\n'
    driver+='\n#include <iostream>\nint main(){I v[6];while(std::cin>>v[0]){for(int i=1;i<6;i++)std::cin>>v[i];\n'+body+'\n}}\n'
    subprocess.run([*compiler,"-I",str(path.parent),"-x","c++","-","-o",str(exe)],input=driver,text=True,check=True)
    assert all(int(x*scale)==x*scale for row in cases for x in row)
    data="".join(" ".join(str(int(x*scale)) for x in row)+"\n" for row in cases)
    proc=subprocess.run([exe],input=data,text=True,capture_output=True,check=True)
    lines=[tuple(map(int,line.split())) for line in proc.stdout.splitlines()]
    assert len(lines)==len(cases)
    return lines


def small_open():
    S=2**24
    def children(v,h,t):
        if v>=h:
            yield F(1),v,1
        else:
            for j in [1,-1]:yield P(j*v,h,t),K(j*v,h,t),j
    def paths(inputs,t):
        states=[(F(1),F(0),0)]
        for h in inputs:
            states=[(p*q,u,j) for p,v,_ in states for q,u,j in children(v,h,t)]
        return states
    rows=[]
    for b,h,C in [(F(15,16),F(3,8),F(7,4)),(F(15,16),F(9,16),F(7,4)),
                  (F(9,16),F(1,2),F(7,4)),(F(7,8),F(3,4),F(15,8)),
                  (F(1),F(1),F(2)),(F(1),F(0),F(7,4)),
                  (F(15422137,S),F(8601899,S),F(30214973,S))]:
        for l,t,X in product([F(0),F(1,S),h/2,h],[F(0),F(1,S),F(1,4)],
                             [min(h,F(17,32)),min(h,F(1,2))]):
            if l<=h:rows.append((b,h,F(int(l*S),S),C,t,X))
    # Include the two bounds only, excluding visit() and the proof driver.
    body=r"""
       auto [b,h,l,c,t,x]=v;
       std::cout<<basis(h,b,t)<<' '<<extra(h,h,b,b,l,c,c,t,t)<<' '
                <<rival(x,b,h,l,c,c,t)<<'\n';
    """
    # The helper-only preprocessor guard starts at pair.cpp:91.
    out=probe("small_open/pair.cpp",109,body,rows,S)
    for (b,h,l,C,t,X),(m,g,r) in zip(rows,out):
        prior=paths([h,b,F(1)],t)
        assert F(m,S)<=sum(p*v*v for p,v,_ in prior)
        assert F(g,S)<=sum(p*4*C*q*max(0,l-u)**2/(4*l)
                          for p,v,_ in prior for q,u,j in children(v,C,t) if j<0 and l>u)
        for tail in [(b,h,l),(h,b,l),(l,b,h)]:
            final=paths([X,X,F(1),C,*tail],t)
            assert F(r,S)>=2*C*sum(p*v for p,v,_ in final)-C*C
    return len(rows)


identities()
middle()
lifting()
with tempfile.TemporaryDirectory(prefix="five_lift_") as work:
    compiler=[os.environ.get("CXX","c++"),"-std=c++17","-ftrapv","-O0"]
    if sys.platform=="darwin" and shutil.which("xcrun"):
        sdk=Path(subprocess.check_output(["xcrun","--show-sdk-path"],text=True).strip())
        compiler+=["-isystem",str(sdk/"usr/include/c++/v1")]
    probes=small_open()
print("[PASS] 9984 Bernstein coefficients, 360 weak-pair trees, 3 exhaustive seven-voter scans,",probes,"small_open probes")
