"""Exact differential checks for the single weak voter at one or five."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path
import re
import sympy as sy


def require(ok, label):
    if not ok:
        raise SystemExit("[FAIL] "+label)


class Dual:
    """Rational value and directional derivative from the right."""
    __slots__=("v","d")

    def __init__(self,v,d=0):
        self.v,self.d=Q(v),Q(d)

    def __add__(self,y):
        y=lift(y)
        return Dual(self.v+y.v,self.d+y.d)

    __radd__=__add__

    def __neg__(self):
        return Dual(-self.v,-self.d)

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return (-self)+y

    def __mul__(self,y):
        y=lift(y)
        return Dual(self.v*y.v,self.d*y.v+self.v*y.d)

    __rmul__=__mul__

    def __truediv__(self,y):
        y=lift(y)
        return Dual(self.v/y.v,(self.d*y.v-self.v*y.d)/(y.v*y.v))

    def active(self,v):
        return (self.v,self.d)>(v.v,v.d)


def lift(z):
    return z if isinstance(z,Dual) else Dual(z)


def differential(a,t,direction):
    """Direct stopped forecast versus the differentiated moment decomposition."""
    t=Dual(t,direction[-1])
    a=[Dual(v,d) for v,d in zip(a,direction)]
    W=a[3]
    def recurse(v,k,m):
        if k+abs(m)>=8:return 2*v,Dual(0)
        h=a[k]
        if not h.active(v):
            actual,compressed=recurse(v,k+1,m+1)
            if k==3:compressed=compressed-(v-h)*(v-h)/h
            return actual,compressed
        actual=Dual(0)
        if k<3:
            L=1-t*v*v
            H=h*h-v*v
            compressed=H*L*L/(4*L-t*t*v*v*H)/W
        elif k==3:compressed=Dual(0)
        else:compressed=(h-v)*(h-v)/h
        for i in (-1,1):
            u=i*v
            D=2+t*u*(h-u)
            p=(h+u)*D/(4*h)
            A,B=recurse((h+u)/D,k+1,1+i*m)
            actual=actual+p*A
            compressed=compressed+p*B
        return actual,compressed
    actual,compressed=recurse(a[0]/2,1,1)
    compressed=compressed+W+a[0]*a[0]/(4*W)
    require((actual.v,actual.d)==(compressed.v,compressed.d),"directional clipping")
    return actual


def derivatives():
    x,y,h,t,w=sy.symbols("x y h t w")
    n=0
    def exact(expr):
        nonlocal n
        require(sy.cancel(expr)==0,"exact derivative")
        n+=1
    D=2+t*x*(h-x)
    P=(h+x)*D/(4*h)
    K=(h+x)/D
    for axis,part,slope in (
            (x,(2+t*(h*h-3*x*x))/(4*h),1-K*t*(h-2*x)),
            (h,x*(t*(h*h+x*x)-2)/(4*h*h),1-K*t*x),
            (t,x*(h*h-x*x)/(4*h),-K*x*(h-x))):
        exact(P.diff(axis)-part)
        exact(K.diff(axis)*D-slope)
    V=x*x
    H=h*h-V
    T=t*V
    R=t*H/(1-T)
    B=4-R*T
    J=H*(1-T)/B/w
    exact(J.diff(h)-8*h*(1-T)/(B*B*w))
    exact(J.diff(x)-2*x*(1-T)*(R*(R-T)/(B*B)-(1+R)/B)/w)
    exact(J.diff(t)+2*H*V*(2-R)/(B*B*w))
    exact(J.diff(w)+J/w)
    F=-(x-w)**2/w
    z=(x-w)/w
    exact(F.diff(x)+2*z)
    exact(F.diff(w)-z*(2+z))
    exact(w+V/w+F-2*x)
    S=(h-x)**2/h
    r=(h-x)/h
    exact(S.diff(x)+2*r)
    exact(S.diff(h)-r*(2-r))
    exact(S.diff(h,2)-2*V/h**3)
    exact((h-x)**2/h-((y-x)**2/y+(1-x*x/y**2)*(h-y))-
          x*x*(h-y)**2/(h*y*y))
    return n


def thresholds():
    x,y=Q(2,5),Q(3,4)
    t=Q(1,4)
    def K(v,h):
        return (h+v)/(2+t*v*(h-v))
    s=K(K(-x/2,y),1)
    h=Q(19,20)
    require(Q(1,2)<s<h and (h-s)**2/h>0,"live gain after fourth copy")
    n=0
    # Fourth at threshold, then fifth at a threshold after the fourth copies.
    for w,c in [(s,h),(s-Q(1,64),s),(Q(7,8),h)]:
        row=(x,y,1,w,c,Q(13,16),Q(9,16))
        for axis in (0,3,4,6,7):
            for sign in (-1,1):
                differential(row,t,[sign*(i==axis) for i in range(8)])
                n+=1
    # On the rotation segment the third coordinate is a variable ability.
    for p in (Q(0),Q(1,16),Q(1,8)):
        row=(x,y,1-p,Q(7,8)+p,h,Q(13,16),Q(9,16))
        differential(row,t,(0,0,-1,1,0,0,0,0))
        n+=1
    # Third-vote copying in a fourth-maximum rival and a weak final ability.
    z=K(Q(7,16),Q(15,16))
    require(z>Q(1,2),"third threshold")
    for sign in (-1,1):
        differential((Q(7,8),Q(15,16),z,1,Q(4,5),Q(9,10),x),t,(0,0,sign,0,0,0,0,0))
        n+=1
    # Single weak fifth, copied fourth and high final voter.
    x=Q(3,5)
    s=K(K(-x/2,y),1)
    for w in (s,Q(7,8),Q(15,16)):
        for sign in (-1,1):
            differential((x,y,1,w,Q(1,2),h,Q(7,10)),t,(0,0,0,sign,0,0,1,0))
            n+=1
    return n


def high_tail():
    # Independent terminal expectation rather than an accumulation of gains.
    def terminal(v,m,t,slots):
        if 7-len(slots)+abs(m)>=8:return 2*v
        h=slots[0]
        if v>=h:return terminal(v,m+1,t,slots[1:])
        value=Q(0)
        for i in (-1,1):
            D=2+t*i*v*(h-i*v)
            value+=(h+i*v)*D/(4*h)*terminal((h+i*v)/D,1+i*m,t,slots[1:])
        return value
    count=extension=0
    for c,a,t in product((Q(9,16),Q(3,4),Q(13,16)),(Q(1,16),Q(3,8),Q(1,2)),(Q(1,4),Q(81,100),Q(1))):
        for e in ((c+Q(1,2))/2,c-(c-Q(1,2))/1024):
            for m,r in product((-2,0,2),(Q(0),a/2,a,a+(c-a)/2,c)):
                old=terminal(r,m,t,(a,c,e))
                new=terminal(r,m,t,(c,e,a))
                if m==0:
                    bound=((r/e)**2-4)/16-Q(1,64) if r<a else 0
                    if r<a:
                        require(terminal(r,m,t,(e,c,a))>old,"intermediate tie")
                elif r<a:
                    i=1 if m<0 else -1
                    z=r/a
                    bound=max(0,(6-4*i*z-2*z*z)/16-t*c*c*z/(3 if i>0 else 2)-Q(1,64))
                elif m>0 and r<c:
                    D=2-t*r*(c+r)
                    k=(c-r)/D
                    bound=(c-r)*D/(4*c)*(4*k+max(0,a-k)**2/a)/(c-a)
                else:bound=0
                require(new-old>=(c-a)*bound,"high terminal bound")
                extension+=t*e*e>Q(1,4)
                count+=1
    require(extension>0,"high e extension")
    return count,extension


def ranks():
    first,weak,reverse=set(),set(),set()
    for p in permutations(range(7)):
        x,y,M,w,a,c,e=p
        if M!=6 or not y or not w:continue
        if x==0:
            if c>e:first.add(p)
            else:reverse.add((*p[:5],e,c))
        if a==0 and c>e:weak.add(p)
    require(first==reverse and first.isdisjoint(weak) and len(first)==len(weak)==60,"rank partition")
    for a,b,f,g,h in permutations(range(1,6)):
        for ids in ((f,g,h,b,a,0),(b,g,h,f,a,0),(b,f,h,g,a,0),(f,g,h,a,b,0)):
            order=ids[:3]+(6,)+ids[3:]
            require(sorted(order)==list(range(7)) and all(order.index(j)==i+(i>=3)
                    for i,j in enumerate(ids)),"rival pullback")
    for c,a in product((Q(3,4),Q(7,8)),(Q(1,4),Q(1,2))):
        e=(7*a+8*c)/15
        require(15*e==7*a+8*c and a<e<c,"spacing seam")


def replay(root):
    def read(name):
        p=root/(name+"--run")/"result.json"
        require(p.is_file(),name+" missing receipt")
        meta=json.loads(p.read_text())
        driver=Path("n7")/name/"run.sh"
        require(meta["result"]=="EXECUTED" and meta["job"]==name+"/run" and meta["exit_code"]==0
                and meta["command"]=="sh "+str(driver)
                and meta["driver_sha256"]==sha256(driver.read_bytes()).hexdigest()
                and meta["source_sha256"]=="a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244",
                name+" replay")
        return meta["evidence"]
    first=read("q1third")
    rows=[tuple(map(int,m.groups())) for v in first if
          (m:=re.fullmatch(r"\[PASS\] q1third x(\d+) w(\d+) visits (\d+) depth (\d+) accepted (\d+)",v))]
    counts=((38907,45402,95887,213299),(54637,58177,126087,299815),
            (96670,92900,209225,589403),(267649,204786,522399,3231179))
    require(len(rows)==16 and {(i,j) for i,j,*_ in rows}==set(product(range(4),range(4,8))) and
            all(counts[i][j-4]==n for i,j,n,*_ in rows) and max(v[3] for v in rows)==43 and
            sum(v[2] for v in rows)==6146422 and sum(v[4] for v in rows)==3071855,"q1third records")
    fifth=read("q1fifth")
    for i,n in enumerate((365617,705767,132849)):
        require(sum(f"suffix {i} {n} nodes" in v for v in fifth)==1,"conditional certificate")
    low=[tuple(map(int,m.groups())) for v in fifth if
         (m:=re.fullmatch(r"\[PASS\] w(\d+) mode(\d+) visits (\d+) depth (\d+)",v))]
    high=[tuple(map(int,m.groups())) for v in fifth if
          (m:=re.fullmatch(r"\[PASS\] (\d+) visits (\d+) depth (\d+)",v))]
    require(len(low)==6 and {v[:2] for v in low}==set(product(range(4,7),range(2))) and
            sum(v[2] for v in low)==1129314,"q1fifth lower records")
    require(len(high)==8 and {v[0] for v in high}==set(range(8,16)) and
            sum(v[1] for v in high)==1166876,"q1fifth upper records")


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--replay",type=Path)
    root=parser.parse_args().replay
    ranks()
    n=derivatives()
    k=thresholds()
    u,v=high_tail()
    if root:replay(root)
    print(f"[PASS] {n} identities, {k} exact directional derivatives, {u} suffix comparisons ({v} above quarter), 120 words"+
          (", 33 fresh records" if root else ""))
