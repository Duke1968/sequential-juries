"""Independent algebra, threshold arrangement and opening witness checks."""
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


def algebra():
    x,y,v,w,h,t,a,r,s=sy.symbols("x y v w h t a r s")
    def D(v,h):return 2+t*v*(h-v)
    def P(v,h):return (h+v)*D(v,h)/(4*h)
    def K(v,h):return (h+v)/D(v,h)
    def E(h):return (2-t*x)**2-t*t*x*h*h
    def J(h):return x+(h*h-x)*(1-t*x)**2/E(h)
    n=0
    def equal(value,label):
        nonlocal n
        require(sy.cancel(value)==0,label)
        n+=1
    equal(P(v,h)+P(-v,h)-1,"probability")
    equal(P(v,h)*K(v,h)-P(-v,h)*K(-v,h)-v,"signed mean")
    equal(P(v,h)*K(v,h)+P(-v,h)*K(-v,h)-(h*h+v*v)/(2*h),"absolute mean")
    equal(sum(P(i*v,h)*K(i*v,h)**2 for i in (-1,1))-J(h).subs(x,v*v),"moment")
    equal((1+J(w)-w-J(1)/w)/(1-w)-
          (1-J(1)/w-4*(1+w)*(1-t*x)**3/(E(1)*E(w))),"third and fourth gain")
    equal((4-a)**2*(1-a/2)-16*(1-a)-a*a*(5-a/2),"uniform slope cap")
    equal(4-a*(2+a-a*a)**2-(1-a)**2*(4+4*a-a**3),"mass ratio")
    equal((P(v,h)/K(v,h))-D(v,h)**2/(4*h),"initial mass ratio")
    equal((r*y-s*x)-((r-s)*(y+x)+(r+s)*(y-x))/2,"mean product")
    equal((h-2*v+v*v/h-(v-h)**2/h),"gain")
    for i in (-1,1):
        equal(P(i*v,h).diff(v)-i*(2+t*(h*h-3*v*v))/(4*h),"probability derivative")
        equal(K(i*v,h).diff(v)-i*(1-t*K(i*v,h)*(h-2*i*v))/D(i*v,h),"output derivative")
        equal((K(i*v,w)-K(i*v,1))/(1-w)+2*(1-t*v*v)/(D(i*v,w)*D(i*v,1)),"first output")
        equal((P(i*v,w)-P(i*v,1))/(1-w)-i*v*(2-t*(v*v+w))/(4*w),"first probability")
        p=(y-x)/(1-w)
        U=(K(i*x,w)+K(i*y,1))/2
        V=i*(x+y)/2
        C=(w+1)/2
        equal((K(i*y,1)-K(i*x,w))/(1-w)-
              2*(1-U*t*V+i*(1-U*t*(C-2*V))*p)/(D(i*x,w)+D(i*y,1)),"second output")
        equal((P(i*y,1)-P(i*x,w))/(1-w)-
              i*((t*C+C*(2-t*(x*x+x*y+y*y))/w)*p+t*(x+y)/2-
                 (x*(2-t*x*x)+y*(2-t*y*y))/(2*w))/4,"second probability")
        equal((K(i*y,h)-K(i*x,h))/(y-x)-i*(2-t*(K(i*x,h)+K(i*y,h))*(h-i*(x+y)))/
              (D(i*y,h)+D(i*x,h)),"fixed ability update")
    return n


def domains():
    # Arithmetic in units of 1/192. Include each face and interval interior.
    S=192
    def grid(*cuts):
        r=sorted(set(cuts))
        require(all((i+j)%2==0 for i,j in zip(r,r[1:])),"arrangement grid")
        return r+[(i+j)//2 for i,j in zip(r,r[1:])]
    seen=set()
    n=0
    def exchange(stage,split,agree,wmin):
        require(2*y<=4*split and x+2*y<=4*agree and S+agree<=2*wmin,
                "activity "+stage)
        seen.add(stage)
    # Vertices of x/2, (1-x)/2 with y=1/4,1/3,1/2 and each other.
    for x in grid(0,64,96,128,144,S):
        for y in grid(0,48,64,96,x//2,(S-x)//2):
            if y>96 or x>=2*y:continue
            for w,c,d in product(grid(96,128,156,168,S),grid(0,96,120,128,S),grid(0,96,120,128,S)):
                if w<=96 or max(x,w,c,d)<=128:continue
                if x<=96 and max(c,d)<=96:continue  # twoHigh
                n+=1
                if y<=64 and x+2*y<=S:
                    require(x<96 and max(c,d)>96 and max(w,c,d)>128,"third_pair bounds")
                    if w>=168 and max(c,d)<=120:exchange("A",32,48,168)
                    else:
                        require(w<168 or max(c,d)>120,"A direct")
                        seen.add("Ad")
                    continue
                require(y>48 and y>=min(64,(S-x)//2) and (y>64 or x>=S-2*y),"derived opening")
                case=int(c<=96)
                if x<=96:
                    require(c>96 or d>96,"q4third tail")
                    W=168 if case else 156
                    if w>=W and d<=120:exchange("B"+str(case),48,72,W)
                    else:
                        require(w<=W or d>=120,"B direct")
                        seen.add("Bd"+str(case))
                elif max(c,d)<=96:
                    require(max(x,w)>128,"q4thirdinc high")
                    if x<=144 and w>=156:exchange("C",48,84,156)
                    elif x>=144:seen.add("Cd1")
                    else:
                        require(w<=156,"C direct")
                        seen.add("Cd0")
                elif x>=128 and w>=168:seen.add("seven_thirdinc")
                elif w>=168 and d<=120:
                    require(x<128 and w>=(168 if case else 156),"D split reused")
                    exchange("D"+str(case),48,80 if case else 84,168)
                elif w<=168:seen.add("Dd"+str(case))
                else:
                    require(x<=128 and d>=120,"D direct")
                    seen.add("Dd"+str(2+case))
    require(seen==set("A Ad B0 B1 Bd0 Bd1 C Cd0 Cd1 seven_thirdinc D0 D1 Dd0 Dd1 Dd2 Dd3".split()),
            "chart coverage")
    for scale in (1<<24,1<<26):
        for q in (Q(1,6),Q(1,3),Q(2,3),Q(5,12)):
            lo=q.numerator*scale//q.denominator
            hi=-(-q.numerator*scale//q.denominator)
            require(lo<=q*scale<=hi and hi-lo<=1,"directed rounding")
    return n


def ranks():
    full={p[:4] for p in permutations(range(7)) if p[2]==6 and p[1]>=4 and p[3]>=4}
    require(full=={(x,y,6,9-y) for y in (4,5) for x in range(4)},"q=4 prefixes")
    # Relative signs versus actual vote counts and election stop at every step.
    for signs in product((1,-1),repeat=6):
        m=lead=sign=1
        for k,i in enumerate(signs,2):
            sign*=i
            lead+=sign
            m=1+i*m
            require(m==lead*sign,"signed tally")
            require((k+abs(m)>=8)==(max((k+lead)//2,(k-lead)//2)>=4),"stop")
            if k+abs(m)>=8:break


def score(row,word):
    # Probabilities by conditioning directly on the hypothesis.
    def branch(k,yes,A,B):
        if yes>=4:return A
        if k-yes>=4:return B
        h=Q(3*row[int(word[k])],10**6)
        l=max(-1,min(1,(B-A)/(A+B)/h))
        if l==1:return branch(k+1,yes,A,B)
        if l==-1:return branch(k+1,yes+1,A,B)
        p=(1-l)/2
        q=h*(1-l*l)/4
        return branch(k+1,yes+1,A*(p+q),B*(p-q))+branch(k+1,yes,A*(1-p-q),B*(1-p+q))
    return branch(0,0,Q(1,2),Q(1,2))


def witnesses():
    for nums,word,loss,gain in [((2505,4490,4500,5006,5008,9997,10000),"4063251",20,114),
                                ((2505,4210,5006,5008,9995,9997,10000),"3062154",33,189)]:
        old=score(nums,word)
        require(old-score(nums,word[1]+word[0]+word[2:])>Q(loss,100000),"reversal")
        require(score(nums,"3456210")-old>Q(gain,100000),"fixed rival")


def replay(root):
    # The high_second script borrows split certificates from q4third.
    def proof(name,rows):
        result=root/(name+"--run")/"result.json"
        require(result.is_file(),name+" missing receipt")
        meta=json.loads(result.read_text())
        driver=Path("n7")/name/"run.sh"
        require(meta["result"]=="EXECUTED" and meta["exit_code"]==0 and meta["job"]==name+"/run"
                and meta["command"]=="sh "+str(driver)
                and meta["driver_sha256"]==sha256(driver.read_bytes()).hexdigest()
                and meta["source_sha256"]=="a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244",
                name+" replay")
        for row in rows:
            require(sum(bool(re.fullmatch(r"\[PASS\] "+row,line)) for line in meta["evidence"])==1,name+" "+row)
    proof("third_pair",["lead 0 visits 12695544 depth 35","lead 2 visits 204102 depth 25",
                        "strongest third, weak opening visits 20455361 depth 42 resolved 10227681"])
    proof("q4third",["exchange case 0 lead 0 visits 11721001 depth 30","exchange case 0 lead 2 visits 3155915 depth 30",
                     "exchange case 1 lead 0 visits 10966549 depth 33","exchange case 1 lead 2 visits 508339 depth 26",
                     "direct case 0 visits 13177221 depth 40","direct case 1 visits 15703757 depth 42"])
    proof("q4thirdinc",["decreasing opening exchange lead 0 visits 7050768 depth 35",
                        "decreasing opening exchange lead 2 visits 4370172 depth 32",
                        "decreasing opening direct case 0 visits 3187675 depth 34",
                        "decreasing opening direct case 1 visits 10587813 depth 36"])
    proof("high_second",["agreement 0 visits 5898475 depth 30","agreement 1 visits 1247923 depth 28"]+
          [fr"direct {i} visits {v} leaves [0-9]+ depth {d}" for i,(v,d) in
           enumerate([(29615959,44),(5914472,42),(26605625,35),(8718353,34)])])


if __name__=="__main__":
    parser=ArgumentParser()
    parser.add_argument("--replay",type=Path)
    root=parser.parse_args().replay
    num=algebra()
    cells=domains()
    ranks()
    witnesses()
    if root:replay(root)
    print(f"[PASS] {num} identities, {cells} arrangement cells, 64 sign sequences, eight q=4 prefixes, two witnesses"+
          (", 19 fresh records" if root else ""))
