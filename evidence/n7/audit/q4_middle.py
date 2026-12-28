"""Independent algebra and finite covers for q4yz and q4zd. No interval search."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from itertools import permutations, product
import json
from math import comb, prod
from pathlib import Path
import re
import runpy
import sympy as s
from sympy.polys.rings import ring


def require(value, name):
    if not value:
        raise SystemExit(f"[FAIL] {name}")


def pair():
    # Clear H_b((a+j)^2/U^2) directly, prior to summation over the first vote.
    R, j, r, t = ring("j,r,t", s.ZZ)
    def moment(a, b):
        terms = []
        for sign in (-1, 1):
            u = 2+t*sign*j*(a-sign*j)
            w = (a+sign*j)**2
            L, G = u*u-t*w, b*b*u*u-w
            v = 4*u*u*L-t*t*w*G
            h = (w*v + G*L*L).exquo(u*u)
            terms.append(((a+sign*j)*u*h, v))
        (p,q),(m,n) = terms
        return p*n+m*q, 4*a*q*n
    p,q = moment(r,R.one)
    m,n = moment(R.one,r)
    residual = 64*(p*n-m*q).exquo(1-r*r) - q*n*(4-t*(2-t+(10-4*t)*j*j))
    require(all(i%2==0 and k%2==1 for i,k,l in residual), "exchange parity")
    coef = {(i//2,k//2,l):int(b) for (i,k,l),b in residual.items()}
    degrees = tuple(map(max,zip(*coef)))
    # Directly expand (lo+hi*X)^i (den*(1+X))^(degree-i) in each axis.
    # The r-axis uses a single expansion, independent of the source shift.
    for axis,(lo,hi,den) in enumerate(((0,1,4),(1,4,4),(0,1,1))):
        N=degrees[axis]
        B=[[den**(N-i)*sum(comb(i,j)*lo**(i-j)*hi**j*comb(N-i,k-j)
                            for j in range(max(0,k-N+i),min(i,k)+1))
            for k in range(N+1)] for i in range(N+1)]
        new=defaultdict(int)
        for idx,b in coef.items():
            for k,c in enumerate(B[idx[axis]]):
                new[idx[:axis]+(k,)+idx[axis+1:]]+=b*c
        coef={key:v for key,v in new.items() if v}
    # The T=0 face vanishes identically (126 implicit zeros). Eighteen
    # additional cancellations occur on the other 2,268 positions.
    require(degrees==(17,6,18) and prod(k+1 for k in degrees)==2394
            and len(coef)==2250 and min(coef.values())>0
            and all(idx[2]>0 for idx in coef),"control signs")
    with redirect_stdout(StringIO()):
        orig=runpy.run_path("n7/six_midcopy/pair.py")
    require(coef==orig["terms"],"coefficient comparison")


def identities():
    v,w,z,d,t,j,u,y,c,B,m=s.symbols("v w z d t j u y c B m")
    N=0
    def check(expr,label):
        nonlocal N
        require(s.cancel(expr)==0,label)
        N+=1
    def D(x,h):return 2+t*x*(h-x)
    def P(x,h):return (h+x)*D(x,h)/(4*h)
    def K(x,h):return (h+x)/D(x,h)
    def H(x,b):return x+(b-x)*(1-t*x)**2/(4*(1-t*x)-t*t*x*(b-x))
    check(sum(P(i*u,z)*K(i*u,z)**2 for i in (-1,1))-H(u*u,z*z), "second moment")
    check(s.diff(H(B,m),B).subs(B,0)-(12-4*m*t+m*m*t*t)/16,"initial slope")
    X=t*B
    b=t*m
    F=16-8*b+b**3-(36-12*b+3*b*b)*X+(24+3*b)*X**2-(5+4*b)*X**3
    check(s.diff(H(B,m),B,2)-2*t*F/(4*(1-X)-X*(b-X))**3,"convexity")
    X=Fraction(49,256)
    require(8-39*X-9*X**3>0,"convexity domain")
    gap=d-z
    L=1-t*u*u
    V=lambda a:4*L-t*t*u*u*(a*a-u*u)
    check((H(u*u,d*d)-H(u*u,z*z))/gap-4*L**3*(d+z)/(V(d)*V(z)),"ZD moment")
    check((K(-w,1)-K(-v,1))/(w-v)+(2-t*(1+v+w-v*w))/(D(-v,1)*D(-w,1)),"YZ fourth dissent")
    check((P(-w,1)-P(-v,1))/(w-v)+(2+t*(1-v*v-v*w-w*w))/4,"YZ fourth mass")
    check(P(-v,1)/K(-v,1)-D(-v,1)**2/4,"ratio")
    check((P(j,z)-P(j,1))/(1-z)-j*(2-t*(z+j*j))/(4*z),"YZ second mass")
    check((P(w,1)-P(v,z))/(1-z)-
          ((w-v)/(1-z)*(2+t*(1-v*v-v*w-w*w))-v/z*(2-t*(z+v*v)))/4,"YZ third mass")
    for i in (-1,1):
        check((K(i*j,z)-K(i*j,1))/(1-z)+2*(1-t*j*j)/(D(i*j,1)*D(i*j,z)),"YZ second update")
        der=(w-v)/(1-z)
        dd=t*(i*((v+w)/2+(z+1)*der/2)-(v+w)*der)
        check((K(i*w,1)-K(i*v,z))/(1-z)-
              (2*(1+i*der)-(K(i*w,1)+K(i*v,z))*dd)/(D(i*w,1)+D(i*v,z)),"YZ third update")
        check((K(i*u,d)-K(i*u,z))/gap-2*L/(D(i*u,z)*D(i*u,d)),"ZD third")
        check((P(i*u,d)-P(i*u,z))/gap+i*u*(2-t*(u*u+z*d))/(4*z*d),"ZD third mass")
        for h in (s.Integer(1),c):
            check((P(i*w,h)-P(i*v,h))/(w-v)-i*(2+t*(h*h-v*v-v*w-w*w))/(4*h),"ZD fixed probability")
            check((K(i*w,h)-K(i*v,h))/(w-v)-
                  i*(1-t*K(i*v,h)*(h-i*(v+w)))/D(i*w,h),"ZD fixed update")
        der=(w-v)/gap
        avg=(K(i*v,d)+K(i*w,z))/2
        check((P(i*w,z)-P(i*v,d))/gap-
              i*(v*(2-t*(v*v+z*d))/(z*d)+der*(2+t*(z*z-v*v-v*w-w*w))/z)/4,"ZD sixth mass")
        check((K(i*w,z)-K(i*v,d))/gap-
              (i*t*avg*(v+w)/2-1+i*der*(1-t*avg*((z+d)/2-i*(v+w))))/
              ((D(i*v,d)+D(i*w,z))/2),"ZD sixth update")
    check((z*w*w-d*v*v)/gap-(v+w)*(z*w-d*v)/gap-v*w,"gain secant")
    return N


def ranks():
    # Independent filtering of all words, given the other q=4 exclusions.
    rows=set()
    counts=Counter()
    for word in permutations(range(7)):
        x,y,z,h,c,d,e=word
        if e>=min(c,d):continue
        if z==6:
            if y<4 or h<4:continue
        elif h==6 and z>=4:
            if max(x,y)>=4:
                if x>y:continue
                if y>z:
                    counts["yz"]+=1
                    continue
            elif z==4 and d==5:
                counts["zd"]+=1
                continue
        else:continue
        rows.add(word)
    require(counts=={"yz":8,"zd":12},"exchange counts")
    spec=set()
    for x,y in permutations(range(4),2):
        for p in [(x,4,6,5),(x,5,6,4),(x,4,5,6),(x,y,5,6),(x,y,4,6)]:
            a,b,c=sorted(set(range(7))-set(p))
            spec.add((*p,c,b,a))
            if p[1]>=4 or p[2]!=4:spec.add((*p,b,c,a))
    require(rows==spec and len(spec)==60,"sixty representatives")
    copier={tuple(map(int,s+"0")) for s in "235641 245631 345621 346521 356421 456321".split()}
    require(copier-spec=={(4,5,6,3,2,1,0)},"copier case")
    # Direct ballot signs versus favorite-relative leads, including copying.
    for k,i,j,f in product((0,2),(-1,1),(-1,1),(-1,1)):
        a,b=i,i*j
        m=b*(k+a+b)
        require(m==1+j*(1+i*k),"fourth lead")
        if abs(m)==4:continue
        n=f*b*(k+a+b+f*b)
        require(n==1+f*m and (abs(n)==3)==(f*m==2),"fifth stop")
        if abs(n)==1:require(k+a+b+f*b-n*f*b==0,"sixth tie")


def replay(root):
    checks={
        "q4yz":[r"2250 positive coefficients",r"active visits 216759 accepted 107867 depth 27",
                r"copy visits 396506 accepted 197483 depth 32"],
        "q4zd":[r"sector0 visits1324531 covered[0-9]+ depth34",
                r"sector1 visits724377 covered[0-9]+ depth35"]}
    for name,patterns in checks.items():
        result=root/(name+"--run")/"result.json"
        require(result.is_file(),name+" receipt missing")
        meta=json.loads(result.read_text())
        driver=Path("n7")/name/"run.sh"
        require(meta["job"]==name+"/run" and meta["result"]=="EXECUTED"
                and meta["exit_code"]==0 and meta["command"]=="sh "+str(driver)
                and meta["driver_sha256"]==sha256(driver.read_bytes()).hexdigest()
                and meta["source_sha256"]=="a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244",
                name+" receipt")
        for pattern in patterns:
            require(sum(bool(re.search(pattern,row)) for row in meta["evidence"])==1,name+" evidence")


if __name__=="__main__":
    args=ArgumentParser()
    args.add_argument("--replay",type=Path)
    root=args.parse_args().replay
    n=identities()
    pair()
    ranks()
    if root:replay(root)
    print(f"[PASS] {n} identities, 2250 positive and 144 zero controls, 60 ranks"+
          (", two fresh receipts" if root else ""))
