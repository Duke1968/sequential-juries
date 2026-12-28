"""Independent domain, algebra and likelihood checks for the five-weak branch."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
from math import gcd
from pathlib import Path
import json
import re
import sympy as sy


def require(ok, name):
    if not ok:
        raise SystemExit("[FAIL] "+name)


def algebra():
    a,b,c,d,x,y,z,w,t,h,k,v,u,g,m,f,r=sy.symbols("a b c d x y z w t h k v u g m f r")
    n=0
    def check(expr,label):
        nonlocal n
        require(sy.cancel(expr)==0,label)
        n+=1
    def D(v,h):return 2+t*v*(h-v)
    def K(v,h):return (h+v)/D(v,h)
    def P(v,h):return (h+v)*D(v,h)/(4*h)
    def E(h):return (2-t*x)**2-t*t*x*h*h
    def H(h):return x+(h*h-x)*(1-t*x)**2/E(h)
    L=4*(1-t*x)**3/(E(1)*E(w))
    check((1+H(w)-w-H(1)/w)/(1-w)-(1-H(1)/w-(1+w)*L),"moment difference")
    check((1-a/2)*(4-a)**2-16*(1-a)-a*a*(5-a/2),"moment cap")
    check(sum(P(i*v,h)*K(i*v,h)**2 for i in (-1,1))-H(h).subs(x,v*v),"moment")
    check(H(h).diff(x).subs(x,0)-(3-t*h*h+t*t*h**4/4)/4,"initial slope")
    check(K(v,h).diff(v)-sy.Rational(1,2)-
          (t*(3*v*v-h*h)-t*t*v*v*(h-v)**2/2)/D(v,h)**2,"update slope")
    check((1-K(v,1).diff(v)).subs(v,-u)*D(-u,1)**2-
          (2+t*(1-2*u-5*u*u)+t*t*u*u*(1+u)**2),"fourth dissent cap")
    for i in (-1,1):
        check((K(i*v,w)-K(i*v,1))/(1-w)+2*(1-t*v*v)/(D(i*v,1)*D(i*v,w)),"third update")
        check((P(i*v,w)-P(i*v,1))/(1-w)-i*v*(2-t*(v*v+w))/(4*w),"third mass")
        dx=(y-x)/(1-w)
        M=(K(i*x,w)+K(i*y,1))/2
        A=i*(x+y)/2
        C=(w+1)/2
        check((K(i*y,1)-K(i*x,w))/(1-w)-
              2*(1-M*t*A+i*(1-M*t*(C-2*A))*dx)/(D(i*x,w)+D(i*y,1)),"fourth update")
        check((P(i*y,1)-P(i*x,w))/(1-w)-
              i*((t*C+(2-t*(x*x+x*y+y*y))*C/w)*dx+t*(x+y)/2-
                 (x*(2-t*x*x)+y*(2-t*y*y))/(2*w))/4,"fourth mass")
        check((K(i*y,b)-K(i*x,b))/(y-x)-
              i*(2-t*(b*b-b*i*(x+y)-x*y))/(D(i*x,b)*D(i*y,b)),"fixed ability update")
        check((P(i*y,b)-P(i*x,b))/(y-x)-i*(2+t*(b*b-x*x-x*y-y*y))/(4*b),"fixed ability mass")
        U=x*w
        eta=(U-z)/(1-x)
        check((P(i*z,1)-P(i*U,x))/(1-x)-
              i*(t*w*(1+x+eta*(z+U))-(w+eta)*(2+t*(1-z*z)))/4,"retained probability")
        check((K(i*z,1)-K(i*U,x))/(1-x)-
              (2*(1-i*eta)+t*(i*eta*(x-z*U)-(z+eta)*(z+U)))/
              (D(i*z,1)*D(i*U,x)),"retained update")
    N=m-(1-x)*f
    check((m*(1-z)**2-N*x*(1-w)**2)/(1-x)-
          m*(1-z*w+(x*w-z)*(2-z-w)/(1-x))-f*x*(1-w)**2,"sixth loss")
    check((m*a*g*g-N*b*(g+(1-x)*r)**2)/(1-x)-
          (m*(a-b)/(1-x)+f*b)*g*g+N*b*r*(2*g+(1-x)*r),"seventh loss")
    check(((1-w)**2-(b-w)**2/b)-(1-b)*(1-w*w/b),"first gain")
    check(2*(F(2,5)-F(13,1000)*t)*(1-F(7,16)*t)-F(2,5)*(2-F(24,25)*t)-
          F(1,125)*t-F(91,8000)*t*t,"tie magnitude")
    return n


def cases():
    def grid(*cuts):
        cuts=sorted(set(cuts))
        return cuts+[(l+h)/2 for l,h in zip(cuts,cuts[1:])]
    # Activity through four in each of the three third-position charts.
    for a,w in [(F(1,4),F(2,3)),(F(21,64),F(2,3)),(F(3,8),F(11,16))]:
        require(a<w and (1+a)/2<=w,"activity")
    for a,w in product(grid(F(0),F(21,64),F(3,8)),grid(F(2,3),F(11,16),F(1))):
        require(a<=F(21,64) or w>=F(11,16) or (w<=F(11,16) and 2*a>=F(21,32)),"band")
    parts={(i,p) for i in range(10) for p in (range(8) if i in (5,9) else (0,))}
    active=set()
    for x,z,y,c in product(grid(*(F(i,8) for i in range(5))),grid(F(0),F(3,8),F(1,2)),
                           grid(F(8,13),F(3,4),F(1)),grid(*(F(i,8) for i in range(5)))):
        match=set()
        for i,p in parts:
            if i<2:continue
            j=i-2
            if not j%4<=8*x<=1+j%4:continue
            if not (z<=F(3,8) if j<4 else z>=F(3,8)):continue
            if j%4==3 and (not p//2<=8*c<=1+p//2 or
                           not (y>=F(3,4) if p%2 else y<=F(3,4))):continue
            match.add((i,p))
        require(match,"top sectors")
        active.update(match)
    require(active|{(0,0),(1,0)}==parts,"top parts")
    u=F(11,16)
    require((1+u)*(1+2*u)<5 and 1-2*u-5*u*u+2*u*u*(1+u)**2<0 and
            3-2*u-5*u*u+u*u*(1+u)**2>0,"fourth derivative")
    require(2*(1-F(1,4))/(2+F(1,16))**2-F(2,3)/4>0,"sixth derivative")
    require(F(1,4)*F(1,4)*F(3,4)/(2-F(3,16))<F(26,1000),"opening derivative")
    for x,t in product((F(0),F(1,5)),(F(0),F(1))):
        require(F(3,8)+x/8-F(13,1000)*t>=x*(2-F(24,25)*t),"small x")
    for x,b in product(grid(F(0),F(3,8),F(4,5),F(17,20),F(1)),repeat=2):
        if b<F(3,8) or (x>b and b<F(4,5)):continue
        require(x<=b or x>=b>=F(17,20) or (x>=b and F(4,5)<=b<=F(17,20)),"promotion panels")
    for i,j,l,r in product((-1,1),repeat=4):
        # Four votes relative to vote one, with fourth dissent.
        m=1+i+i*j-i*j
        five=m-i*j*l
        require((abs(five)<3)==(i==-1 or l==j),"fifth signs")
        if abs(five)<3:
            require((five-i*j*l*r==0)==(r==i),"sixth sign")
            if r==1 and i==1:require(i*j*l==1,"copy sign")
    return parts


def ranks():
    ten={}
    cba,bca,middle=set(),set(),set()
    for word in permutations(range(7)):
        x,y,H,M,f,g,e=word
        if (H,M)!=(5,6) or x>=y:continue
        ten.setdefault(word[:4],set()).add(word)
        a,b,c=sorted((f,g,e))
        if f==c and g==b and x>b:cba.add(word)
        if f==b and g==c and y>c:
            if x>c:bca.add(word)
            elif x>b:middle.add(word)
    render=lambda words:{"".join(map(str,w)) for w in words}
    require(len(ten)==10 and all(len(group)==6 for group in ten.values()),"ten openings")
    require(render(cba)=={"3456210","2456310","2356410"} and render(bca)=={"3456120"}
            and render(middle)=={"2456130"},"rank cuts")
    return render(set.union(*ten.values()))


def likelihood(word,ability):
    # Integer joint likelihood weights under the two hypotheses.
    def node(k,j,A,B,D):
        if j==4:return F(A,D)
        if k-j==4:return F(B,D)
        h=ability[int(word[k])]
        n=(B-A)*100000
        d=(A+B)*h
        if n>=d:return node(k+1,j,A,B,D)
        if n<=-d:return node(k+1,j+1,A,B,D)
        scale=400000*d*d
        base=200000*d*(d-n)
        shift=h*(d*d-n*n)
        ans=F(0)
        for i in (0,1):
            p,q=((base+shift,base-shift) if i else (scale-base-shift,scale-base+shift))
            a,b,c=A*p,B*q,D*scale
            g=gcd(a,b,c)
            ans+=node(k+1,j+i,a//g,b//g,c//g)
        return ans
    return node(0,0,1,1,2)


def winners(words):
    for win,a in [("3456210",(1405,1530,2922,4210,4710,7769,10000)),
                  ("2456310",(3585,3658,4328,4933,4995,7654,10000)),
                  ("2356410",(2722,2953,2998,3749,3925,8700,10000)),
                  ("3456120",(2842,2962,3004,3225,4748,6790,10000))]:
        require(2*a[4]<a[6] and 8*a[6]<13*a[5],"strict witness")
        best=likelihood(win,a)
        require(all(likelihood(word,a)<best for word in words if word!=win),"ten-pair winner "+win)


def replay(root,parts,half_only):
    def rows(name):
        p=root/(name+"--run")/"result.json"
        require(p.is_file(),"missing "+name)
        m=json.loads(p.read_text())
        driver=Path("n7")/name/"run.sh"
        require(m["result"]=="EXECUTED" and m["exit_code"]==0 and m["job"]==name+"/run"
                and m["driver_sha256"]==sha256(driver.read_bytes()).hexdigest()
                and m["command"]=="sh "+str(driver)
                and m["source_sha256"]=="a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244",
                name+" receipt")
        return m["evidence"]
    first=rows("half_firstb")
    for i,(v,l,d) in enumerate([(24611409,12298246,34),(20837102,10417392,38),(51080377,25519721,55)]):
        require(first.count(f"[PASS] first-sixth panel {i} visits {v} leaves {l} depth {d}")==1,"first panel")
    mid=rows("half_middle")
    require("[PASS] half middle opening 3376108 boxes, depth 32" in mid and
            "[PASS] half middle conditional 7350 boxes, depth 17, 9881696 cells" in mid,"middle")
    if half_only:return
    top=rows("seven_twohigh")
    for i,(v,d) in enumerate([(7474573,37),(331795,27),(834291,29)]):
        require(sum(f"third exchange {i} visits{v} depth{d} " in line for line in top)==1,"exchange")
    require(sum("visits54543 depth22 resolved27272 " in line for line in top)==1,"band")
    data=[tuple(map(int,m.groups())) for line in top
          if (m:=re.fullmatch(r"\[PASS\] sector(\d+) part(\d+) visits(\d+) depth(\d+) resolved(\d+)",line))]
    require({(i,p) for i,p,*_ in data}==parts and len(data)==24 and
            sum(q[2] for q in data)==411479361 and sum(q[4] for q in data)==205258905 and
            max(q[3] for q in data)==43,"ten-opening charts")


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--replay",type=Path)
    parser.add_argument("--half-only",action="store_true")
    args=parser.parse_args()
    n=algebra()
    parts=cases()
    winners(ranks())
    if args.replay:replay(args.replay,parts,args.half_only)
    status=(", two fresh receipts" if args.half_only else ", three fresh receipts") if args.replay else ""
    print(f"[PASS] {n} identities, 24 charts, ten prefixes and four exact witnesses"+status)
