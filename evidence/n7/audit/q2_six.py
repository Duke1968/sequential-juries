"""Check the q=2 high-sixth reduction without running its interval trees."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path
import re
import sympy as sy


def require(ok, label):
    if not ok:
        raise SystemExit("[FAIL] "+label)


def identities():
    x,y,h,t,b,w,s,v=sy.symbols("x y h t b w s v")
    n=0
    def exact(expr,label):
        nonlocal n
        require(sy.cancel(expr)==0,label)
        n+=1
    def D(r,a):return 2+t*r*(a-r)
    def P(r,a):return (a+r)*D(r,a)/(4*a)
    def K(r,a):return (a+r)/D(r,a)
    def gain(r,a):return (a-r)**2/a
    def H(r,a):return 4-t*t*r*r*(a*a-r*r)/(1-t*r*r)
    def J(r,a):return (a*a-r*r)*(1-t*r*r)/H(r,a)
    exact(sum(P(i*x,h)*K(i*x,h)**2 for i in (-1,1))-x*x-J(x,h),"moment increment")
    V=x*x
    a=t*V
    R=t*(h*h-V)/(1-a)
    Q=4-a*R
    exact(sy.diff(J(x,h),h)-8*h*(1-a)/Q**2,"moment ability")
    exact(sy.diff(J(x,h),x)-2*x*(1-a)*(R*(R-a)/Q**2-(1+R)/Q),"moment input")
    exact(sy.diff(J(x,h),t)+2*(h*h-V)*V*(2-R)/Q**2,"moment scale")
    for var,part in [(x,(2+t*(h*h-3*x*x))/(4*h)),(h,x*(t*(x*x+h*h)-2)/(4*h*h)),(t,x*(h*h-x*x)/(4*h))]:
        exact(sy.diff(P(x,h),var)-part,"branch mass")
    for var,part in [(x,1-K(x,h)*t*(h-2*x)),(h,1-K(x,h)*t*x),(t,-K(x,h)*x*(h-x))]:
        exact(sy.diff(K(x,h),var)*D(x,h)-part,"branch update")
    p=(h-x)/h
    exact(sy.diff(gain(x,h),x)+2*p,"gain input")
    exact(sy.diff(gain(x,h),h)-p*(2-p),"gain ability")
    exact(h+x*x/h-gain(x,h)-2*x,"copy value")
    p=(x-h)/h
    exact(sy.diff(-gain(x,h),x)+2*p,"copy input")
    exact(sy.diff(-gain(x,h),h)-p*(2+p),"copy ability")
    exact(-sy.diff(K(x,h),h)+2*(1-a)/D(x,h)**2,"third speed")
    exact((1+V+J(x,w)-w-(V+J(x,1))/w)/(1-w)-
          (1-(V+(1-V)*(1-a)/H(x,1))/w-4*(1+w)*(1-a)/(H(x,1)*H(x,w))),"34 exchange")
    # Signed input w to a trailer gain or a tied branch.
    k=K(w,1)
    v=K(w,b)
    p=P(w,1)
    q=P(w,b)
    Z=t*w*w
    poly=(1+b*b)*(2-Z)+2*b*(1-Z)-(1+b)*w*(2-Z-t*b)-2*w*w
    exact((p*(b+k)**2/b-q*(1+v)**2)/(1-b)
          -(1-Z)**2*poly/(4*b*D(w,1)*D(w,b)),"trailer bias mass")
    exact((b+x)**2/b-4*x-gain(x,b),"clipped mass")
    exact((k-w)/(1-w)-(1-Z)/D(w,1),"clip cap")
    def U(r):return 2*(1-t*r*r)/(D(r,1)*D(r,b))
    def Sec(x,y):return (2-t*(b*b-b*(x+y)-x*y))/(D(x,b)*D(y,b))
    exact((K(x,1)-K(x,b))/(1-b)-U(x),"promotion secant")
    exact((K(x,b)-K(y,b))/(x-y)-Sec(x,y),"input secant")
    exact((K(y,1)-K(x,b))/(1-b)-U(y)+Sec(x,y)*(x-y)/(1-b),"trailer change")
    exact((K(-y,1)-K(-x,b))/(1-b)-U(-y)-Sec(-x,-y)*(x-y)/(1-b),"tie change")
    exact((q-p)/(1-b)-w*(2-t*(b+Z/t))/(4*b),"tie mass 1")
    exact((P(-y,1)-P(-x,b))/(1-b)-((x-y)/(1-b)*(2+t*(b*b-x*x-x*y-y*y))+
          y*(2-t*(b+y*y)))/(4*b),"tie mass 2")
    exact(4*b*(P(x,b)-1)-(x-b)*(2-t*x*(x+b)),"mass cap")
    exact((b-1+(V+J(x,1))/b-(V+J(x,b)))/(1-b)-
          (-1+(V+J(x,1))/b+4*(1+b)*(1-a)/(H(x,1)*H(x,b))),"tie base")
    exact(gain(y,h)-gain(x,h)-2*(x-y)*(1-(x+y)/(2*h)),"terminal difference")
    exact(gain(x,b)+sy.diff(gain(x,b),b)*(h-b)-
          (1-x*x/b**2)*(h-2*b*x/(b+x)),"terminal tangent")
    return n


def children(v,m,h,t):
    if v>=h:
        yield F(1),v,m+1
        return
    for i in (-1,1):
        d=2+t*i*v*(h-i*v)
        yield (h+i*v)*d/(4*h),(h+i*v)/d,1+i*m


def score(v,m,t,seq):
    if not seq or 7-len(seq)+abs(m)>=8:return F(0)
    h=seq[0]
    return max(h-v,0)**2/h+sum(p*score(u,r,t,seq[1:]) for p,u,r in children(v,m,h,t))


def ties():
    # Deliberately place a fourth ability on, and to either side of, the
    # confirmation-after-split magnitude. Count only positive-mass histories.
    x,y,t=F(3,5),F(3,4),F(1,4)
    K=lambda v,h:(h+v)/(2+t*v*(h-v))
    m=K(-x/2,y)
    s,d=K(m,1),K(-m,1)
    for w in (s-F(1,100),s,s+F(1,100),F(7,8)):
        paths=[(F(1),x/2,1)]
        for h in [y,F(1),w]:
            paths=[(p*q,u,r) for p,v,l in paths for q,u,r in children(v,l,h,t)]
        tied=[u for p,u,r in paths if r==0 and p>0]
        require(min(tied)==K(-s if w>s else -d,w),"least live tie")
        require(len(tied)==(3 if w>s else 2),"tie mass cutoff")
        a=min(tied)
        require(all(len(list(children(u,0,a,t)))==1 for u in tied),"copy equality")
        require(len(list(children(a,0,a+F(1,1000),t)))==2,"strict activity")


def tails():
    # Check exact clipping and terminal-order seams independently of the C++.
    n=0
    for t,b in product((F(0),F(1,3),F(3,4)),(F(1,16),F(1,2),1-F(1,2**20))):
        for e,r,m in product((b/2,(1+b)/2),
                             (F(0),b/2,b*(1-F(1,1024)),b,(1+b)/2,F(1)),(-2,0,2)):
            new=(F(1),max(b,e),min(b,e))
            old=(b,F(1),e)
            delta=(score(r,m,t,new)-score(r,m,t,old))/(1-b)
            if m==0:
                bound=F(0) if r>=b else ((r/max(b,e))**2-4)/16-F(1,64)
            elif r<b:
                z=r/b
                i=1 if m<0 else -1
                bound=max(0,(6-4*i*z-2*z*z)/16-t*z/(3 if i==1 else 2)-F(1,64))
            elif m>0 and r<1:
                p,k,_=next(children(r,m,F(1),t))
                bound=p*(4*k+max(0,b-k)**2/b)/(1-b)
            else:bound=0
            require(delta>=bound,"conditional endpoint")
            n+=1
    return n


def domains():
    words={(x,y,6,w,a,c,e) for x,y,w,c in permutations((2,3,4,5)) for a,e in permutations((0,1))}
    require(len(words)==48 and all(tuple(sorted(v))==tuple(range(7)) for v in words),"q=2 onset")
    require(sum(1 for x,y,w,c,e in permutations(range(1,6)) if c>e)==60,"q=1 extension")
    for u,v,j,h in permutations((0,1,2,4)):
        for L,D in ((3,5),(5,3)):
            ids=[(0,1,2,3,4,5),(v,j,h,u,L,D),(u,v,h,j,L,D),(u,j,h,v,L,D),(u,v,j,h,L,D),
                 (v,j,h,u,L,D),(u,v,h,j,L,D),(u,j,h,v,L,D),(0,1,2,4,L,D)]
            for pos,id_ in enumerate(ids):
                field=2 if pos>=5 else 3
                order=list(id_)
                order.insert(field,6)
                require(sorted(order)==list(range(7)),"rival permutation")
                require(all(order.index(j)==i+(i>=field) for i,j in enumerate(id_[:5])) and
                        order[-1]==id_[5],"gradient map")
    require({(28+i//8,8+i%8) for i in range(32)}==set(product(range(28,32),range(8,16))),"high panels")
    require(len(set(product((4,5,6),(0,1),(0,1))))==12,"low panels")
    for i,j,k in product((-1,1),repeat=3):
        lead=1+k*(1+j*(1+i))
        require(lead==i*j*k*(1+i+i*j+i*j*k),"relative signs")
        if j==1 and k==1:require(lead==4 or lead+1==3,"copied fourth continuation")


def replay(root):
    def rows(name):
        result=root/(name+"--run")/"result.json"
        require(result.is_file(),"missing "+name)
        m=json.loads(result.read_text())
        sh=Path("n7")/name/"run.sh"
        require(m["result"]=="EXECUTED" and m["exit_code"]==0 and m["job"]==name+"/run"
                and m["driver_sha256"]==sha256(sh.read_bytes()).hexdigest()
                and m["source_sha256"]=="a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244"
                and m["command"]=="sh "+str(sh),name+" replay")
        return m["evidence"]
    low=rows("q2sixlow")
    data=[tuple(map(int,m.groups())) for l in low if
          (m:=re.fullmatch(r"\[PASS\] q2sixlow (\d+) (\d+) (\d+) visits (\d+) depth (\d+)",l))]
    require(len(data)==12 and {x[:3] for x in data}==set(product(range(4,7),range(2),range(2))),"low products")
    for p,N,D in [(0,2272895,26),(1,6082256,30)]:
        r=[v for v in data if v[2]==p]
        require(sum(v[3] for v in r)==N and max(v[4] for v in r)==D,"low count")
    high=rows("q2sixhigh")
    for i,N in enumerate((365617,705767,132849)):
        require(sum(f"suffix {i} {N} nodes" in v for v in high)==1,"conditional")
    data=[tuple(map(int,m.groups())) for l in high if
          (m:=re.fullmatch(r"\[PASS\] panel (\d+) visits (\d+) depth (\d+) swap (\d+) center (\d+) sort (\d+)",l))]
    require(len(data)==32 and {x[0] for x in data}==set(range(32)),"high products")
    require([sum(v[i] for v in data) for i in (1,3,4,5)]==[5792462,521926,1300122,1074199]
            and max(v[2] for v in data)==31,"high count")


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--replay",type=Path)
    root=parser.parse_args().replay
    n=identities()
    ties()
    k=tails()
    domains()
    if root:replay(root)
    print(f"[PASS] {n} identities, four tie seams, {k} suffix comparisons, 48 ranks, 44 panel domains"+
          (", 47 fresh records" if root else ""))
