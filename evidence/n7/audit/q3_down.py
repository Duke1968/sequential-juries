"""Independent algebra and exact branch tests for v3six and q3down."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path
import re
import sys

import sympy as sy


def identities():
    a,b,v,y,t,H,c,U,X,T,R,s = sy.symbols("a b v y t H c U X T R s")
    z,w,eta,m,f,p,dp,k,g,d = sy.symbols("z w eta m f p dp k g d")
    eqs=[]
    def eq(lhs,rhs):
        eqs.append(lhs-rhs)

    def D(v,h,t=t):
        return 2+t*v*(h-v)
    def K(v,h,t=t):
        return (v+h)/D(v,h,t)
    def P(v,h,t=t):
        return (h+v)*D(v,h,t)/(4*h)
    def sec(u,v,h,t=t):
        return (2-t*(h*h-h*(u+v)-u*v))/(D(u,h,t)*D(v,h,t))
    eq(P(a,b)-P(v,b),(a-v)*(2+t*(b*b-a*a-a*v-v*v))/(4*b))
    eq(K(a,b)-K(v,b),(a-v)*sec(a,v,b))
    eq(K(a,b)-K(a,y),2*(b-y)*(1-t*a*a)/(D(a,b)*D(a,y)))
    eq(P(a,b),K(a,b)*D(a,b)**2/(4*b))
    eq(sy.diff(P(a,b)*K(a,b),a,2),1/(2*b))
    eq(sy.diff(P(a,b),a,2),-3*t*a/(2*b))
    eq(sy.diff(K(a,b),a),sy.S.Half+(t*(3*a*a-b*b)-t*t*a*a*(b-a)**2/2)/D(a,b)**2)
    eq(sy.diff(K(-a,b),a)*(-D(-a,b)**2),D(-a,b)-t*(b+2*a)*(b-a))
    # Unclipped J, on the side where the fifth ballot uses its signal.
    mag=K(-a,1)
    E=2*c-1+a-c*t*a*(1+a)
    J=mag*E*E/(4*c)
    ep=sy.diff(E,a)
    kp=sy.diff(mag,a)
    eq(J,P(-a,1)*(c-mag)**2/c)
    eq(sy.diff(J,a),kp*E**2/(4*c)+mag*E*ep/(2*c))
    eq(sy.diff(J,a,2),mag*(ep+E*kp/mag)**2/(2*c)
       +(kp+t*mag**2)*E**2/(2*c*mag*D(-a,1))-t*mag*E)
    # Conditional second-moment slopes, including the t derivative used for centering.
    den=(2-t*s)**2-t*t*H*H*s
    moment=s+(H*H-s)*(1-t*s)**2/den
    eq(moment.subs(s,v*v),sum(P(i*v,H)*K(i*v,H)**2 for i in (1,-1)))
    eq(sum(P(i*v,H)*K(i*v,H) for i in (1,-1)),(H*H+v*v)/(2*H))
    def physical(expr):
        return expr.subs(s,T/t).subs(H**2,(T+R*(1-T))/t)
    eq(physical(sy.diff(moment,s)),1+(1-T)*(R*(R-T)/(4-R*T)**2-(1+R)/(4-R*T)))
    eq(physical(sy.diff(moment,s,2)),2*t*(R**3+16-8*R+4*T*(1-R))/(4-R*T)**3)
    eq(sy.diff(moment,s).subs(s,0),(3-t*H*H+(t*H*H)**2/4)/4)
    r=t*(H*H-s)/(1-t*s)
    eq(sy.diff(moment,t),-2*(H*H-s)*s*(2-r)/(4-r*t*s)**2)
    eq(sy.diff(moment,H),8*H*(1-t*s)/(4-r*t*s)**2)
    # Two exact representations of the hypothetical unanimous gain secant.
    p1=p+d*dp
    a0=c-k
    a1=a0-d*g
    val=(p1*a1**2-p*a0**2)/d
    eq(val,dp*a1**2-p*(a0+a1)*g)
    eq(val,dp*a0**2-p1*(a0+a1)*g)
    # Algebraic sixth loss, with eta=(xw-r)/(d-x).
    m1=m-(1-X)*f
    e0=(X*w-z)/(1-X)
    eq((m*(1-z)**2-m1*X*(1-w)**2)/(1-X),
       m*(1-z*w+e0*(2-z-w))+f*X*(1-w)**2)
    for i in (1,-1):
        new=P(i*w,1,T*X*X)
        old=P(i*z,1,T)
        L=i*(T*w*(1+X+eta*(z+X*w))-(w+eta)*(2+T*(1-z*z)))/4
        eq((old-new)/(1-X),L.subs(eta,e0))
        eq((m*old-m1*new)/(1-X),m*L.subs(eta,e0)+f*new)
        eq((K(i*z,1,T)-K(i*X*w,X,T))/(1-X),
           2*(1-T*(X*w)**2)/(D(i*X*w,1,T)*D(i*X*w,X,T))
           -i*e0*sec(i*z,i*X*w,1,T))
    for j,expr in enumerate(eqs):
        assert sy.cancel(expr)==0, f"identity {j+1}"
    return len(eqs)


def signs_and_ranks():
    n=0
    for i,j,l,o in product((-1,1),repeat=4):
        # o is the negative sign n of ballot four. First actual sign is +1.
        votes=[1,i,i*j,-i*j*o]
        m4=sum(votes)*votes[-1]
        assert m4==1-o*(1+j*(1+i))
        if abs(m4)==4:
            assert (i,j,o)==(1,1,-1)
            continue
        votes.append(l*votes[-1])
        live=abs(sum(votes))<3
        assert live==(i*o==-1 or l==(-1 if i<0 else j))
        if live:
            assert sum(votes)+i*o*votes[-1]==0
            n+=1
    assert n==3*2+4
    orders=set()
    for x,d,e in permutations(range(3)):
        for y,H,c in permutations(range(3,6)):
            if x<d and e<d and y<H and c<H:
                orders.add("".join(map(str,(x,y,H,6,c,d,e))))
    assert orders=={"0356421","0456321","1356420","1456320"}
    assert F(3,16)*(F(16,13)+F(16,29))>F(1,4)
    assert F(11,16)>F(2,3)
    assert F(9,16)-F(7,32)>0
    assert F(8,13)>F(1,4)


def likelihood(seq):
    # Joint truth masses by integration of the two conditional signal laws.
    # The sixth prefix uses its final posterior favorite if still undecided.
    def visit(i,k,u,v):
        if k==4:
            return u
        if i-k==4:
            return v
        if i==len(seq):
            return max(u,v)
        b=seq[i]
        r=max(F(-1),min(F(1),(u-v)/(b*(u+v))))
        plus=(1+r)/2
        skew=b*(1-r*r)/4
        a=u*(plus+skew)
        c=v*(plus-skew)
        return ((visit(i+1,k+1,a,c) if a+c else 0)
                +(visit(i+1,k,u-a,v-c) if u+v>a+c else 0))
    return visit(0,0,F(1,2),F(1,2))


def examples():
    for a,b,g in [(10,140,137)]+[(18,D,D-6) for D in (250,255,264,275)]:
        x,y,H,M,c,d,e=[F(h,1005) for h in (a,554,990,1000,970,b,g)]
        old=likelihood((x,y,H,M,c,d,e))
        assert likelihood((d,y,H,M,c,x,e))<old
        assert max(likelihood((u,v,H,M,d,x)) for u,v in ((y,c),(c,y)))>old


def replay(root):
    def digest(p):
        return sha256(p.read_bytes()).hexdigest()
    ids=set()
    data=[]
    for name in ("v3six","q3down"):
        base=root/(name+"--run")
        meta=json.loads((base/"result.json").read_text())
        assert meta["result"]=="EXECUTED" and meta["exit_code"]==0
        ids.add(meta["source_sha256"])
        assert digest(Path(__file__).resolve().parents[1]/name/"run.sh")==meta["driver_sha256"]
        log=base/"replay.log"
        assert digest(log)==meta["log_sha256"]
        s=log.read_text()
        assert "[FAIL]" not in s
        assert re.findall(r"^\[PASS\] curvature (\d+) depth(\d+)$",s,re.M)==[("1553427","34")]
        data.extend(tuple(map(int,line)) for line in re.findall(
            r"^\[PASS\] slab(\d+) visits(\d+) exchange(\d+) direct(\d+) depth(\d+)$",s,re.M))
    assert len(ids)==1
    assert [o[0] for o in data]==list(range(8))
    for i,v,e,d,h in data:
        assert 2*(e+d)<=v+1 and 0<h<72
    for rows,expected in ((data[:4],(4232310,1326815,789342,34)),
                          (data[4:],(8774068,3244197,1142839,33))):
        assert tuple(op(col) for op,col in zip((sum,sum,sum,max),list(zip(*rows))[1:]))==expected


if __name__=="__main__":
    if not __debug__:
        sys.exit("[FAIL] run without -O")
    parser=ArgumentParser()
    parser.add_argument("--replay",type=Path)
    opt=parser.parse_args()
    try:
        size=identities()
        signs_and_ranks()
        examples()
        if opt.replay:
            replay(opt.replay)
    except Exception as err:
        tb=err.__traceback__
        while tb.tb_next:
            tb=tb.tb_next
        sys.exit(f"[FAIL] {type(err).__name__} line {tb.tb_lineno} {str(err)[:90]}")
    print(f"[PASS] {size} identities, 10 live histories, four ranks, five exact exchange obstructions"+
          (", two curvature records and eight fresh slabs" if opt.replay else ""))
