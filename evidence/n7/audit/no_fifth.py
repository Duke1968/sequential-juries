"""Independent identities, case boundaries, witnesses and no-fifth replay checks."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import json
import re
import sympy as s


def require(ok, name):
    if not ok:
        raise SystemExit("[FAIL] "+name)


def algebra():
    a,x,y,b,v,w,t,c,k,r=s.symbols("a x y b v w t c k r")
    n=0
    def check(expr, label):
        nonlocal n
        require(s.cancel(expr)==0,label)
        n+=1
    def D(x,h):return 2+t*x*(h-x)
    def P(x,h):return (h+x)*D(x,h)/(4*h)
    def K(x,h):return (h+x)/D(x,h)
    def G(x,h):return (h-x)**2/(2*h)
    u,z,p=K(a,y),K(-a,y),P(a,y)
    coef=t*(u*(y-a)+z*(y+a))/2
    check(p*u-(1-p)*z-a,"conditional mean")
    check(a-u+z-coef*a,"opening gap")
    check(p*y/u-D(a,y)**2/4,"agreement probability")
    check(z*(p+(1-p)*coef)-u*(1-p+p*coef),"split projection")
    check((1-p)*u/(p*z)-D(-a,y)**2/D(a,y)**2,"opening odds")
    check((P(-v,c)*s.diff(K(-v,c),c))-(c-v)*(1-t*v*v)/(2*c*D(-v,c)),"restricted last pair")
    check((c-K(v,c))/(c-v)-(1+t*v*c)/D(v,c),"middle lead loss")
    def E(h):return 4*(1-t*x)-t*t*x*(h*h-x)
    def J(h):return (h*h-x)*(1-t*x)**2/E(h)
    check(sum(P(i*v,b)*K(i*v,b)**2 for i in (1,-1))-v*v-J(b).subs(x,v*v),"moment")
    check((J(1)-J(b))/(1-b)-4*(1+b)*(1-t*x)**3/(E(1)*E(b)),"moment secant")
    check(s.diff(J(b),t)+2*x*(b*b-x)*(1-t*x)*(2*(1-t*x)-t*(b*b-x))/E(b)**2,"scale derivative")
    q=t*x
    h=t*(b*b-x)/(1-q)
    check(s.diff(J(b),x)+(1-q)*(4+4*h-(1+q)*h*h)/(4-q*h)**2,"prior derivative")
    check(s.diff(J(b),b)-8*b*(1-t*x)**3/E(b)**2,"ability derivative")
    L=(2-a)**2-a*t*b*b
    check(3*L+2*(1-a)*s.diff(L,a)-(2+a)*(2-a-t*b*b),"slope test")
    check((1-3*a/4)/4-(1-a)/(4-a)-3*a*a/(16*(4-a)),"middle cost")
    check((G(v,1)-G(v,b))/(1-b)-(1-v*v/b)/2,"unanimity first gain")
    check(G(y,1)-G(x,1)+(y-x)*(1-(x+y)/2),"unanimity second gain")
    check((K(c*r,c)-c*(1+r*r)/2)*2*D(c*r,c)
          -c*r*(1-r)*(2-t*c*c*(1+r*r)),"tail confirmation")
    check(32-27*(1-r)*(1+r)**2-(1-3*r)**2*(5+3*r),"tail slope")
    for i in (1,-1):
        dx=(y-x)/(1-b)
        check((K(i*v,1)-K(i*v,b))/(1-b)-2*(1-t*v*v)/(D(i*v,1)*D(i*v,b)),"fourth update")
        check((P(i*v,1)-P(i*v,b))/(1-b)+i*v*(2-t*(b+v*v))/(4*b),"fourth probability")
        check((K(i*y,b)-K(i*x,1))/(1-b)-
              (K(i*x,1)*t*i*y-1+i*dx*(1-t*K(i*x,1)*(1-i*x-i*y)))/D(i*y,b),"fifth update")
        check((P(i*y,b)-P(i*x,1))/(1-b)-
              i*((2+t*(1-x*x-x*y-y*y))*dx+y*((2-t*y*y)/b-t))/4,"fifth probability")
        check((P(i*y,c)-P(i*x,c))/(y-x)-i*(2+t*(c*c-x*x-x*y-y*y))/(4*c),"sixth probability")
        check((K(i*y,c)-K(i*x,c))/(y-x)-
              i*(2-t*(K(i*x,c)+K(i*y,c))*(c-i*(x+y)))/(D(i*x,c)+D(i*y,c)),"sixth update")
    # Evaluate the active (unclipped) through-five difference in both forms.
    qsum=sum(P(i*v,1)*G(K(i*v,1),b) for i in (-1,1))
    check(qsum-(b/2-(1+v*v)/2+(v*v+J(1).subs(x,v*v))/(2*b)),"unclipped fifth")
    return n


def domains():
    def grid(*cuts):
        cuts=sorted(set(cuts))
        return cuts+[(l+h)/2 for l,h in zip(cuts,cuts[1:])]
    zero,one=Q(0),Q(1)
    for b,z,u in product(grid(zero,Q(9,16),Q(3,4),one),
                         grid(zero,Q(3,8),one),grid(zero,Q(1,4),Q(3,4))):
        half=b<=Q(9,16) or (b<=Q(3,4) and z<=Q(3,8))
        mid=Q(9,16)<=b<=Q(3,4) and z>=Q(3,8)
        high=b>=Q(3,4)
        require(half or (u<=Q(1,4) and (mid or high)) or
                (u>=Q(1,4) and (mid or high)),"fifth partition")
    for j,(A,B,C) in enumerate(((106,188,112),(120,200,126),(128,180,140))):
        l,h=Q(9+j,16),Q(10+j,16)
        require((1-l)*B/1000 < (1-3*h*h/4)/8 and B*Q(9,16)<A and C>0,
                "middle derivative and copy endpoints")
    for b,c,t in product(grid(Q(12,16),Q(13,16),one),
                         grid(zero,Q(5,8),Q(13,16),Q(7,8),one),grid(zero,Q(1,2),one)):
        require(any((c<=Q(5,8), Q(5,8)<=c<=Q(13,16), Q(13,16)<=c<=Q(7,8),
                     c>=Q(7,8) and t>=Q(1,2),c>=Q(7,8) and t<=Q(1,2) and b>=Q(13,16),
                     c>=Q(7,8) and t<=Q(1,2) and b<=Q(13,16))),"high charts")
    require(Q(128,1000)>Q(1,32)+Q(3,64),"high chart zero derivative")
    want={1:{(1,-1,1),(-1,-1,-1),(-1,1,-1)},-1:{(1,-1,-1),(-1,-1,1),(1,1,-1)},
          3:{(-1,1,1)}}
    for m,paths in want.items():
        # Signs in one fixed orientation, relative to the initial posterior favorite.
        live={(i,i*j,j*k) for i,j,k in product((-1,1),repeat=3)
              if abs(m+i)<4 and abs(m+i+j)<3 and m+i+j+k==0}
        require(live==paths,"live paths")
    for x,y,z,b,c,d in permutations(range(6)):
        if d>c:continue
        require(sorted((b,c,d),reverse=True)==[max(b,c),min(max(b,d),c),min(b,d)],"tail sort")
        require(sorted((z,b,c,d),reverse=True)[0]==max(z,b,c),"ratio projection")
    # All interval bins, including the smallest and largest possible integer Y.
    S=1<<26
    V=S//4
    boxes=0
    for K in (4,8,16,32):
        for i,j in product(range(K),range(2*K,4*K,2)):
            w=V*(i+1)//K
            maxY=(2*j*((w*w+S-1)//S)+S-1)//S
            for Y in range(maxY+1):
                n=min(i,((i+1)*(4*K-j+Y)+j-1)//j-1)
                require(0<=n<=i and (n==i or (n+1)*j>=(i+1)*(4*K-j+Y)),"projection rounding")
                boxes+=1
    return boxes


def examples():
    # Integrate vote probabilities under both states, including stopping.
    def evaluate(a,word,informative=False):
        seen=set()
        def visit(A,B,k,r):
            if r==4:return A
            if k-r==4:return B
            h=a[int(word[k])]
            tau=(B-A)/(A+B)/h
            if tau<=-1:return visit(A,B,k+1,r+1)
            if tau>=1:return visit(A,B,k+1,r)
            seen.add(k)
            p=(1-tau)/2
            q=h*(1-tau*tau)/4
            return visit(A*(p+q),B*(p-q),k+1,r+1)+visit(A*(1-p-q),B*(1-p+q),k+1,r)
        value=visit(Q(1,2),Q(1,2),0,0)
        require(not informative or len(seen)==7,"informative witness")
        return value
    for i,(nums,den) in enumerate([((1,20,70,350,620,920,1000),1100),
                                   ((1,1000,8000,387000,613000,836000,1000000),1016500)]):
        a=[Q(n,den) for n in nums]
        old=evaluate(a,"0145632",True)
        group=["".join(p)+"6"+"".join(q) for z in "2345" for p in permutations("01"+z)
               for q in permutations("2345".replace(z,"")) if not i or p[:2]==("0","1")]
        best=max((evaluate(a,p),p) for p in group)
        require(old-best[0]>(Q(3,100000) if i else Q(1,5000)),"weak-pair obstruction")
        require(max(evaluate(a,p) for p in ("3456210","2456310","2356410"))>old+Q(1,100),"rank rescue")
        if not i:
            require(len(group)==144 and best[1]=="0146532" and evaluate(a,"3456210")>old+Q(1,100),"ADO")
            require(max(evaluate(a,"016"+"".join(p)) for p in permutations("2345"))<old-Q(3,1000),
                    "third obstruction")
    for b in (7500,8000,9000,9900):
        a=[Q(n,100000) for n in (1,20,400,3200,6000,b,10000)]
        old=evaluate(a,"0125643",True)
        require(evaluate(a,"0126543")+(Q(1,10000) if b==7500 else 0)<old<evaluate(a,"0156432"),
                "high obstruction")


def replay(root):
    result=root/"seven_nofifth--run"/"result.json"
    require(result.is_file(),"missing central receipt")
    meta=json.loads(result.read_text())
    require(meta["result"]=="EXECUTED" and meta["exit_code"]==0 and
            meta["command"]=="sh n7/seven_nofifth/run.sh" and
            meta["driver_sha256"]==sha256(Path("n7/seven_nofifth/run.sh").read_bytes()).hexdigest() and
            meta["source_sha256"]=="a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244",
            "central replay")
    specs=[("direct ","visits",[8175,23059,202899,334147,817647,311291,169005,17841],[15,20,25,29,30,26,21,19]),
           ("i","nodes",[295367,241591,1082927,558005,6498143,1532895],[26,29,28,29,34,30]),
           ("region","count",[2077,4903,86351],[24,17,24]),
           ("effects","visits",[479515,4028629,6367023,4424587,17428049,10394145],[29,34,31,33,36,36]),
           ("combine","visits",[213629,2517869,290543,141289,470387,85595],[24,37,33,32,32,30])]
    for kind,count,visits,depths in specs:
        for j,(n,d) in enumerate(zip(visits,depths)):
            row=f"[PASS] {kind}{j} {count}{n} depth{d}"
            require(meta["evidence"].count(row)==1,row)
    require(sum(bool(re.search(r"depth\d+$",row)) for row in meta["evidence"])==29,"chart count")


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--replay",type=Path)
    root=parser.parse_args().replay
    n=algebra()
    bins=domains()
    examples()
    if root:replay(root)
    print(f"[PASS] {n} identities, {bins} projection bounds, seven paths, six obstructions"+
          (", 29 fresh interval records" if root else ""))
