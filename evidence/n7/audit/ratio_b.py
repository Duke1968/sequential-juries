"""Seventh-vote loss, three-history comparison, and exact compiled-bound probes."""
from fractions import Fraction as F
from itertools import permutations, product, islice
from pathlib import Path
import os
import sys
import subprocess
import tempfile
import shutil
from sympy import cancel, diff, symbols


if not __debug__:raise RuntimeError("run without -O")
S=1<<24
n7=Path(__file__).resolve().parents[1]
def D(v,b,t):return 2+t*v*(b-v)
def K(v,b,t):return (b+v)/D(v,b,t)
def P(v,b,t):return (b+v)*D(v,b,t)/(4*b)
def eq(a,b):assert cancel(a-b)==0

def symbolic():
    x,y,t,v,w,b,C,u,X,z,T,m,f,p,g,h=symbols("x y t v w b C u X z T m f p g h")
    eq((K(v,b,t)-K(w,b,t))/(v-w),(2-t*(b*b-b*(v+w)-v*w))/(D(v,b,t)*D(w,b,t)))
    eq((P(v,b,t)-P(w,b,t))/(v-w),(2+t*(b*b-v*v-v*w-w*w))/(4*b))
    eq(diff(K(v,b,t),b),2*(1-t*v*v)/D(v,b,t)**2)
    eq(diff(K(v,b,t),v),F(1,2)+(t*(3*v*v-b*b)-t*t*v*v*(b-v)**2/2)/D(v,b,t)**2)
    eq(K(v,b,t)*D(v,b,t)**2/4,b*P(v,b,t))
    eq((1-v)**2/4-(b-v)**2/(4*b),(1-b)*(1-v*v/b)/4)
    ratio=P(-w,C,t)/P(-u,C,t)
    eq(diff(ratio,C)/ratio,(u-w)*(-1/((C-w)*(C-u))+t*(2+t*u*w)/(D(-w,C,t)*D(-u,C,t))))
    # Curvature subtest invoked on the high branch for C>=7/4.
    k=K(-u,C,t)
    E=b*D(-u,C,t)-C+u
    J=k*E**2/(4*b)
    eq(diff(J,u,2),k*(diff(E,u)+E*diff(k,u)/k)**2/(2*b)
       +(diff(k,u)+t*k*k)*E*E/(2*b*k*D(-u,C,t))-t*k*E)
    for j in (1,-1):
        eq(diff(P(j*v,1,t)*K(j*v,1,t),v,2),F(1,2))
    eta=(X*w-z)/(1-X)
    n=m-(1-X)*f
    eq((m*(1-z)**2-n*X*(1-w)**2)/(1-X),m*(1-z*w+eta*(2-z-w))+f*X*(1-w)**2)
    for i in [1,-1]:
        eq((P(i*z,1,T)-P(i*w,1,T*X**2))/(1-X),
           i*(T*w*(1+X+eta*(z+X*w))-(w+eta)*(2+T*(1-z*z)))/4)
        U=X*w
        eq((K(i*z,1,T)-K(i*U,X,T))/(1-X),
           (2*(1-i*eta)+T*(i*eta*(X-z*U)-(z+eta)*(z+U)))/
           (D(i*z,1,T)*D(i*w,1,T*X**2)))
    eq((m*p*z*z-n*g*(z+(1-X)*h)**2)/(1-X),
       (m*(p-g)/(1-X)+f*g)*z*z-n*g*h*(2*z+(1-X)*h))
    for L,A in [(F(7,8),F(16,49)),(F(13,16),F(64,169))]:
        assert 2*(1-A)/(2+A/4)**2>L**3/4
    assert 3*F(7,8)**2<F(13,8)**2
    assert (F(7,4)+F(1,2))/(2+F(16,49)*F(3,4))>1
    assert F(2,5)>(F(51,40)-F(63,160))*F(64,169)


def coverage():
    for I,j,e,l,i in product([1,-1],repeat=5):
        y=1+(I>0)+(I*j>0)+(I*j*e>0)
        if max(y,4-y)==4:
            assert I==j==e==1
            continue
        y+=I*j*e*l>0
        sixth=max(y,5-y)<4
        assert sixth==(-e*I==-1 or l==(j if e<0 else -1))
        if sixth:
            y+=I*j*e*l*i>0
            assert (y==3)==(i==-e*I)
    words=set()
    for x,y,c,b,a in permutations("01234"):
        if x>y or not a<b<c or x<b:continue
        words.add(x+y+"56"+c+b+a)
        if y>c:
            assert (x<c)==(x+y=="24")
            if x>c:words.add(x+y+"56"+b+c+a)
    assert words=={"3456210","2456310","2356410","3456120"}
    assert F(53,100)-F(8,100)>F(7,16)
    assert 4*S**3<2**127 and 16*S**4<2**127 and 16*S**2<2**63


def execute(source,body,rows):
    exe=Path(work)/"probe"
    driver=source+"\n#include <iostream>\nint main(){I a,b,c,d,e,f;while(std::cin>>a>>b>>c>>d>>e>>f){\n"+body+"\n}}\n"
    subprocess.run([*compiler,"-I",str(n7/"low_b_close"),"-x","c++","-","-o",str(exe)],input=driver,text=True,check=True)
    assert all((z*S).denominator==1 for row in rows for z in row)
    proc=subprocess.run([exe],input="".join(" ".join(str(int(z*S)) for z in row)+"\n" for row in rows),
                        capture_output=True,text=True,check=True)
    results=[[F(int(x),S) for x in line.split()] for line in proc.stdout.splitlines()]
    assert len(results)==len(rows)
    return results


def vote(v,ability,t):
    if abs(v)>=ability:
        if abs(v)==ability:seams.add("copy")
        yield F(1),v,1 if v>0 else -1
    else:
        for j in [1,-1]:
            yield P(j*v,ability,t),j*K(j*v,ability,t),j


def continuation(t,seq,live,dead=0):
    values=[]
    for h in seq:
        nxt=[]
        for mass,v,y,n in live:
            for p,u,sign in vote(v,h,t):
                yy,nn=y+(sign>0),n+(sign<0)
                if max(yy,nn)==4:dead+=mass*p*abs(u)
                else:nxt.append((mass*p,u,yy,nn))
        live=nxt
        values.append(dead+sum(m*abs(v) for m,v,_,_ in live))
    return values


def exchanges(close,high):
    # Expose the pre-comparison integer costs from the production formulas.
    folder="first_b_close" if close else "first_b_below"
    path=n7/folder/("high.cpp" if high else "bca.cpp")
    with path.open() as src:
        source="".join(islice(src,162 if close and high else 150 if close else 149))
    source="#include <iostream>\n"+source
    source+='std::cout<<cost5<<" "<<total<<" "<<'+('upper' if high and close else 'total')+"<<'\\n';return true;}\n"
    if close and not high:source+="#endif\n"
    body='prove({R(a,a),R(b,b),R(c,c),R(d,d),R(e,e),R(f,f)});'
    rows=[]
    profiles=[]
    for j,scale in enumerate((F(13,8),F(7,4)) if close else (F(7,4),F(15,8))):
        for theta,beta,X,large in product([F(0),F(1,8),F(1,4)],
                    [F(7,8),F(15,16)] if high else [F(11,16),F(13,16),F(7,8)],
                    [F(15,16),F(31,32),F(S-1,S)] if high else [F(1,8),F(1,2),F(11,16)],
                    [0,1]):
            if high and close:
                c=F(1)
                z=F(9,8) if large else F(1)
                y=F(17,16) if large else F(1)
                D0=scale*z
                fourth=z
            else:
                c=F(15,16) if large else F(7,8)
                y=F(31,32)
                z=F(1)
                D0=scale
                fourth=c
            x=X*c
            b=beta*c
            if theta*D0*D0>1 or (high and x<b) or (not high and x>b):continue
            m=K(-x/2,y,theta)
            if b<=K(-K(m,z,theta),D0,theta):continue
            rows.append([X,y,beta,fourth,theta,D0])
            profiles.append([x,y,z,D0,b,c,theta])
    out=execute(source,body,rows)
    for (x,y,z,C,b,c,t),(cost5,lower,upper) in zip(profiles,out):
        for ratio in [F(1,8),F(4,5),F(9,10)]:
            a=b*ratio
            def suffix(first,sixth):
                value=continuation(t,[y,z,C,b,sixth,a],[(F(1),first/2,1,0)])
                return (2*C*(value[3]-value[2]),2*C*(value[5]-value[3]))
            old=suffix(x,c)
            new=suffix(c,x)
            assert (old[0]-new[0])/(c*(c-x))<=cost5
            assert (old[1]-new[1])/(c*(c-x))<=(lower if ratio<=F(4,5) else upper)
    return len(rows)*3

def knots():
    # Use exact absolute ballots and stop at four votes. On a tie take the
    # current favorite positive. On a 3-1 use the trailing sign as favorite.
    with (n7/"low_b_below"/"tied.cpp").open() as src:
        source="".join(islice(src,109))
    body="std::cout<<advantage(R(a,a),R(b,b),R(c,c),d!=0)<<'\\n';"
    rows=[]
    for b,t,w,flag in product([F(i,16) for i in range(8,14)]+[F(17*S//20,S)],
                            [F(0),F(1,8),F(1,4),F(3,8)],
                            [F(i,16) for i in range(6,14)],[0,1]):
        if w<b:rows.append([b,t,w,F(flag),F(0),F(0)])
    tests=execute(source,body,rows)
    extrema=0
    for (b,t,w,tie,_,__),(bound,) in zip(rows,tests):
        knots=[]
        base=F(0)
        for f,s,L in [(F(1),b,1),(b,F(1),-1)]:
            start=2 if tie else 1
            mag=F(0)
            for p,v,i in vote(w,f,t):
                pos=start+(i>0)
                if max(pos,5-pos)==4:
                    mag+=p*abs(v)
                    continue
                for q,u,j in vote(v,s,t):
                    mag+=p*q*abs(u)
                    if pos+(j>0)==3:
                        knots.append((abs(u),L*p*q))
            base+=L*mag/2
        trial=4*(bound-base)
        endpoints=sorted({F(0),b,*[k for k,p in knots if k<b]})
        assert trial<=0
        for lo,hi in zip(endpoints,endpoints[1:]):
            P0=Q0=Z0=F(0)
            for z,p in knots:
                if z<=lo:
                    P0+=p
                    Q0-=2*z*p
                    Z0+=z*z*p
            for v in [lo,hi]:
                if v:assert trial<=P0*v+Q0+Z0/v
            if P0>0 and Z0>0 and P0*lo**2<=Z0<=P0*hi**2:
                assert trial<=Q0 or (trial-Q0)**2<=4*P0*Z0
                if lo*lo*P0<Z0<hi*hi*P0:extrema+=1
    return len(rows),extrema



def opening(close):
    folder=n7/("low_b_close" if close else "low_b_below")
    with (folder/"open.cpp").open() as src:
        source="".join(islice(src,53 if close else 101))
    if close:
        body="""Box box={R(a,a),R(b,b),R(c,c),R(d,d)};
        int err=0;
        for(auto par:cases)err+=test(box,par);
        std::cout<<err<<'\\n';"""
    else:
        body="""Box box={R(a,a),R(b,b),R(c,c+1),R(d,d)};
        conditional=false;int err=open_box(box);
        conditional=true;err+=open_box(box);
        conditional=false;box[2]=R(7*S/4,7*S/4);err+=open_box(box);
        std::cout<<err<<'\\n';"""
    ratios=[F(13,8),F(27,16),F(7,4)] if close else [F(7,4),F(15,8),F(2)]
    rows=[]
    activated=set()
    for x,c,t,C in product([F(5,8),F(3,4),F(13,16),F(55,64),F(7,8)],
                           [F(7,8),F(15,16)],[F(0),F(1,8),F(1,4)],ratios):
        if c<=x:continue
        y=F(31,32)
        v,m=K(x/2,y,t),K(-x/2,y,t)
        u,s,d=K(v,1,t),K(m,1,t),K(-m,1,t)
        h,r,R=[K(-w,C,t)/c for w in [u,s,d]]
        if r>=min(x/c,F(17,20)):continue
        ref=P(x/2,y,t)*P(v,1,t)*P(-u,C,t)
        q=P(-x/2,y,t)*P(m,1,t)*P(-s,C,t)/ref
        p=P(-x/2,y,t)*P(-m,1,t)*P(-d,C,t)/ref
        T=t*c*c
        assert h<r<=R
        if close:
            assert r>=F(45,100)/(1-F(83,100)*T) and R>=(60+28*T)/100
            for bound,cut,f0,f1,f2,f3,g0,g1,g2,g3,g4 in [
                    (0,850,670,450,430,280,20,52,180,78,160),
                    (800,850,620,500,400,300,25,71,180,78,160),
                    (830,790,600,500,390,300,25,77,180,89,170),
                    (830,760,590,500,390,300,25,81,180,92,170)]:
                if x/c>F(bound,1000) and r<=F(cut,1000):
                    activated.add(cut)
                    assert 1000*q<=f0-f1*T and 1000*p<=f2-f3*T
                    assert 1000*(r-h)>=max(g0,g1-g2*T) and 1000*(R-r)>=g3-g4*T
        else:
            assert r>=F(53,100)/(1-F(84,100)*T) and R>=(685+300*T)/1000
            assert q<=(56-37*T)/100 and p<=(35-20*T)/100
            assert r-h>=F(2,100) and 100*(R-r)>=8-20*T
            if x/c>F(4,5):
                assert 1000*(r-h)>=80-205*T
            if x/c>F(84,100) and r<=F(795,1000):
                assert 100*(r-h)>=8-18*T
                activated.add(795)
        rows.append([x,y,C,t,0,0])
    assert activated==({850,790,760} if close else {795})
    out=execute(source,body,rows)
    assert all(test==[0] for test in out)
    return len(rows)


symbolic()
coverage()
seams=set()
with tempfile.TemporaryDirectory(prefix="ratio_b_") as work:
    compiler=[os.environ.get("CXX","c++"),"-std=c++17","-ftrapv","-O0"]
    if sys.platform=="darwin" and shutil.which("xcrun"):
        sdk=Path(subprocess.check_output(["xcrun","--show-sdk-path"],text=True).strip())
        compiler+=["-isystem",str(sdk/"usr/include/c++/v1")]
    comparisons=sum(exchanges(close,high) for close,high in product([False,True],repeat=2))
    tests,extrema=knots()
    openings=opening(False)+opening(True)
assert "copy" in seams
print("[PASS] first-sixth identities, history masks,",comparisons,"cost probes,",openings,"opening rows,",tests,"conditional minima,",extrema,"interior stationary tests")
