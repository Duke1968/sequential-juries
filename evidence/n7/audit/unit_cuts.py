"""Unit promotion. Symbolic secants and local probes of the four bound routines."""
from fractions import Fraction as F
from pathlib import Path
from itertools import islice, product
from sympy import cancel, diff, symbols
import os
import shutil
import sys
import subprocess
import tempfile

if not __debug__: raise RuntimeError("run without -O")
n7=Path(__file__).resolve().parents[1]
S=1<<24

def D(v,b,t):
    return 2+t*v*(b-v)
def K(v,b,t):
    return (b+v)/D(v,b,t)
def P(v,b,t):
    return (b+v)*D(v,b,t)/(4*b)
def g(b,v):
    return (b-v)**2/(4*b)
def eq(x,y):
    assert cancel(x-y)==0
def algebra():
    v,q,t,C,a,u,U,x,y,b,c,e,N,A,al,ga,d=symbols("v q t C a u U x y b c e N A al ga d")
    delta=1-q
    eq((K(a,1,t)-K(a,q,t))/delta,2*(1-t*a*a)/(D(a,1,t)*D(a,q,t)))
    eq((P(a,q,t)-P(a,1,t))/delta,a*(2-t*(q+a*a))/(4*q))
    moment=sum(P(i*v,b,t)*K(i*v,b,t)**2 for i in [1,-1])
    eq(diff(moment,b)/(2*b),(1-t*v*v)/4*(1-t*t*v*v*(b*b-v*v)/(4*(1-t*v*v)))**-2)
    eq(diff(K(a,b,t),a),F(1,2)+(t*(3*a*a-b*b)-t*t*a*a*(b-a)**2/2)/D(a,b,t)**2)
    for j in (1,-1):
        B,V=j*u,j*U
        eq((K(B,C,t)-K(V,C,t))/(B-V),
           (2*(1-t*C*C)+t*(C+B)*(C+V))/(D(B,C,t)*D(V,C,t)))
        eq(4*C*(P(B,C,t)-P(V,C,t))/(B-V),2+t*(C*C-u*u-u*U-U*U))
        eq(diff(P(j*x,d,t)*(al*K(j*x,d,t)+ga),x,2),(al-3*t*j*x*ga)/(2*d))
    h=(b-c)/delta
    s=(x-y)/delta
    m=b-x
    M=c-y
    r=h-s
    dF=t*(x*h+s*(c-x-y))
    dJ=-t*(x*h+s*(c+x+y))
    eq((D(x,b,t)-D(y,c,t))/delta,dF)
    eq((D(-x,b,t)-D(-y,c,t))/delta,dJ)
    eq((K(x,b,t)-K(y,c,t))/delta,(h+s-K(y,c,t)*dF)/D(x,b,t))
    eq((K(-x,b,t)-K(-y,c,t))/delta,(r-K(-y,c,t)*dJ)/D(-x,b,t))
    eq((P(-x,b,t)-P(-y,c,t))/delta,(r*D(-x,b,t)+M*dJ-M*D(-y,c,t)*h/c)/(4*b))
    eq((g(b,x)-g(c,y))/delta,(r*(m+M)-M**2*h/c)/(4*b))
    eq((K(x,b,t)-y)/delta,s+(m/delta)*(1-t*x*x)/D(x,b,t))
    eq((x-K(y,c,t))/delta,s-(M/delta)*(1-t*y*y)/D(y,c,t))
    eq(P(-x,b,t)/delta,(m/delta)*D(-x,b,t)/(4*b))
    eq(g(b,x)/delta,(m/delta)*m/(4*b))
    # Sign of the excess in the old unit_below section 4 display.
    z=e-x
    true=((N+A*delta)*g(e,x)-N*g(e,y))/delta
    old=z*((A-2*N*s)*z-N*s*(x-y))/(4*e)
    eq(true,(A*z*z-2*N*s*z-N*s*(x-y))/(4*e))
    eq(old-true,N*s*(1-z)*(2*z+x-y)/(4*e))
    sample={x:F(1,2),y:F(1,4),q:F(1,2),N:1,A:0,e:F(3,4)}
    assert true.subs(sample)==-F(1,8) and old.subs(sample)==-F(1,32)
    # U_- and U_+ at e=d and the resulting elementary bounds.
    W=(d-x)/d
    J=D(-x,d,t)
    Z=x/d
    eq((g(d,x)+P(-x,d,t)*g(d,K(-x,d,t)))/(d-x),W/4+J*(1-W/J)**2/16)
    eq((g(d,x)+P(x,d,t)*g(d,K(x,d,t)))/(d-x),
       (1-Z)/4+(1-Z*Z)*(1+t*d*d*Z)**2/(16*D(x,d,t)))
    r,m=K(a,y,t),K(-a,y,t)
    eq(P(a,y,t)/P(-a,y,t),r*D(a,y,t)**2/(m*D(-a,y,t)**2))
    eq(r+m,4*y*(1-t*a*a)/(4*(1-t*a*a)-t*t*a*a*(y*y-a*a)))
    eq((r-a)/m,(1-t*a*a)*D(-a,y,t)/D(a,y,t))
    T=F(19,50)
    assert F(64,169)<T and F(16,49)<F(21,64)
    assert 2<(2-T*F(3,4)*F(7,4))**2 and 3*F(7,8)**2<F(13,8)**2
    assert 3*T/4<F(1,2) and F(1,2)+(2+T)/16<F(13,20)


# Exact continuation. Tally the absolute vote sign and stop at four.
def ballot(v,h,t):
    if abs(v)==h:events.add("copy equality")
    if abs(v)>=h:
        yield F(1),v,1 if v>0 else -1
    else:
        for sign in (1,-1):
            yield P(sign*v,h,t),sign*K(sign*v,h,t),sign

def terminal(t,v,yes,no,seq):
    if max(yes,no)==4 or not seq:
        return abs(v)
    return sum(p*terminal(t,v1,yes+(j>0),no+(j<0),seq[1:])
               for p,v1,j in ballot(v,seq[0],t))

def actual(v,q,t,C,d,ag,e,fifth):
    # Relative signs label the two pre-suffix ballots only.
    def branches(h,tail):
        out={}
        for pa,u,i in ballot(v,h,t):
            for pb,k,l in ballot(u,C,t):
                plus=1+int(ag)+(i>0)+(l>0)
                final=terminal(t,k,plus,4-plus,tail)
                out[i,i*l]=2*C*pa*pb*(final-abs(k))
        return out
    unit=F(1)
    old=branches(q,(unit,d,e) if fifth else (d,unit,e))
    new=branches(unit,(q,d,e) if fifth else (d,q,e))
    return [(old[i,j]-new[i,j])/(1-q) for i,j in product([1,-1],repeat=2)]

def probe(path,count,body,cases,scale):
    path=n7/path
    exe=Path(work)/path.parent.name
    with path.open() as src:driver="".join(islice(src,count))
    driver+='\n#include <iostream>\nint main(){I v[7];while(std::cin>>v[0]){for(int i=1;i<7;i++)std::cin>>v[i];\n'+body+'\n}}\n'
    subprocess.run([*compiler,"-I",str(path.parent),"-x","c++","-","-o",str(exe)],input=driver,text=True,check=True)
    assert all(int(x*scale)==x*scale for row in cases for x in row)
    data="".join(" ".join(str(int(x*scale)) for x in row)+"\n" for row in cases)
    proc=subprocess.run([exe],input=data,text=True,capture_output=True,check=True)
    lines=[tuple(map(int,line.split())) for line in proc.stdout.splitlines()]
    assert len(lines)==len(cases)
    return lines



def bounds(close,fifth):
    body=r"""
    R a(v[0],v[0]),q(v[1],v[1]),t(v[2],v[2]),C(v[3],v[3]),d(v[4],v[4]);
    int ag=int(v[5]/S),row=int(v[6]/S);
    for(int i:{1,-1})for(int j:{1,-1})
       std::cout<<branch(a,q,t,C,d,ag,i,j).h<<' ';
    """
    if close and fifth:
        body+=r"""
        elt=rational(row,16);eht=rational(row+1,16);
        std::cout<<net(a,q,t,C,d,ag).l<<' ';
        """
    if close and not fifth:
        body+=r"""
        L=row==0?R(0):rational(row==1?14:15,16);
        H=row==0?rational(7,8):rational(row==1?15:16,16);
        for(int i:{1,-1})for(int j:{1,-1})
           std::cout<<branch2(a,q,t,C,d,ag,i,j).h<<' ';
        """
    body+="std::cout<<'\\n';"
    folder="unit_close" if close else "unit_below"
    name="fifth" if fifth else "sixth"
    nlines=((126 if fifth else 105) if close else (116 if fifth else 138))
    cases=[]
    factors=[F(13,8),F(27,16),F(7,4)] if close else [F(7,4),F(15,8),F(2)]
    for C,ag,t,q,v in product(factors,[0,1],[F(0),F(1,4)],
                              [F(1,2),F(3,4),F(31,32),F(S-1,S)],
                              [F(1,4),F(7,16),F(5,8)]):
        if v>=q or (not ag and v>F(1,2)):continue
        for d in (F(7,16),F(11,16),F(3,4),F(1)):
            if close and not fifth and d<=K(-K(min(v,F(1,2)),q,t),C,t):continue
            row=len(cases)%(16 if fifth else 3)
            cases.append([v,q,t,C,d,F(ag),F(row)])
    outputs=probe(f"{folder}/{name}.cpp",nlines,body,cases,S)
    for row,out in zip(cases,outputs):
        v,q,t,C,d,ag,j=row
        j=int(j)
        if fifth:lo,hi=d*j/16,d*(j+1)/16
        else:lo,hi=(F(0),F(7,8),F(15,16),F(1))[j:j+2]
        for e in ((lo+hi)/2,hi):
            targets=actual(*row[:6],e,fifth)
            assert all(F(h,S)>=x for h,x in zip(out[:4],targets))
            if close and fifth:
                base=(1+q)*(1-t*v*v)/4
                assert F(out[4],S)<=base-sum(targets)
            if close and not fifth:
                assert all(F(h,S)>=x for h,x in zip(out[4:],targets))
    return 2*len(cases)


def opening():
    for a,y,q,t in product([F(1,10),F(3,16),F(1,3),F(1,2)],
                            [F(1,8),F(3,8),F(5,8),F(7,8)],
                            [F(3,8),F(3,4),F(15,16)], [F(0),F(1,4),F(19,50)]):
        v=a if a>=y else K(a,y,t)
        if v>=q:continue
        assert max(2*a,y)/2<=v<=F(3,4)
        if a>=y:continue
        m=K(-a,y,t)
        assert m<=min(v,F(1,2)) and P(a,y,t)*m>=P(-a,y,t)*v
        for x0,y0 in [(z/2,z) for z in (F(15,32),F(5,8),F(3,4))]+[(F(3,16),F(7,10))]:
            if a>x0 or y>y0:assert v>=min(y0-m,x0+(1-3*t/4)*m)


def exclusions():
    from itertools import permutations
    beta=F(27,40)
    t0=F(16,49)
    assert (3-t0+t0*t0/4)/4>beta
    assert (F(7,4)-F(35,64))/2>=F(1,2)
    # Sharp row, including all decimal constants as rational numbers.
    v0,V,t,T,c,C=F(19,40),F(25,32),F(3,10),F(19,50),F(13,8),F(7,4)
    assert D(-V,C,T)>F(124,100) and c-V>F(84,100)
    assert K(-V,c,t)>F(55,100) and K(-v0,C,T)<F(80,100)
    assert P(-F(4,5),1,T)>F(72,1000) and K(-F(55,100),1,T)<F(27,100)
    assert F(1,4)*F(84,100)*F(124,100)*F(72,1000)*g(F(4,5),F(27,100))>F(1,640)
    # Replace unassigned ranks by the third-largest cap, indices 4=H,3=R,2=L.
    low=set()
    sharp=set()
    for x,y,z,b,d,e in permutations(range(6)):
        if d<e:continue
        if 5 not in (x,y,z):
            assert 5 in (b,d)
            rank_caps=tuple(max(2,i) for i in (x,y,z))
            rest=sorted([h for h in (3,4) if h not in rank_caps]+[2,2],reverse=True)
            a,r=rest[:2]
            assert tuple(max(2,i) for i in (b,d,e)) in [(5,a,r),(a,5,r),(r,5,a)]
        if b==5 and z>max(x,y):
            caps=tuple(max(2,i) for i in (x,y,z,d,e))
            low.add(caps)
            if d>max(x,y):sharp.add(caps)
    assert sharp=={(2,2,4,3,2),(2,2,3,4,2),(2,2,2,4,3)}
    assert low==sharp|{(3,2,4,2,2),(2,3,4,2,2)}
    # Every (relative sign, tally) prescription, with the opening favorite positive.
    for ag,i,j in product([0,1],[1,-1],[1,-1]):
        plus=1+ag+(i>0)+(i*j>0)
        if ag and i==j==1:
            assert plus==4
            continue
        tie=plus==2
        assert tie==(j>0 if ag else j<0)
        for l in [1,-1]:
            after5=plus+(i*j*l>0)
            live=max(after5,5-after5)<4
            assert live==(tie or l==(1 if ag and i>0 else -1))
            if live:
                for k in [1,-1]:
                    after6=after5+(i*j*l*k>0)
                    assert (after6==3)==(k==(-1 if tie else 1))


exclusions()
algebra()
opening()
events=set()
with tempfile.TemporaryDirectory(prefix="unit_cuts_") as work:
    compiler=[os.environ.get("CXX","c++"),"-std=c++17","-ftrapv","-O0"]
    if sys.platform=="darwin" and shutil.which("xcrun"):
        sdk=Path(subprocess.check_output(["xcrun","--show-sdk-path"],text=True).strip())
        compiler+=["-isystem",str(sdk/"usr/include/c++/v1")]
    total=sum(bounds(close,fifth) for close,fifth in product([False,True],repeat=2))
assert "copy equality" in events
print("[PASS] unit promotion secants and correction, opening domains,",total,"exact branch comparisons including copying equality")
