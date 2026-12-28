"""Independent checks of the strongest-second and late-position exclusions."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re
import sys

import sympy as sy


def secants():
    v,w,b,c,t,k,u,n = sy.symbols("v w b c t k u n")
    lam,mu,r,h,j = sy.symbols("lam mu r h j")
    A,B,P,Q,D,E,L = sy.symbols("A B P Q D E L")
    delta=1-b
    eqs=[]
    def eq(x,y):
        eqs.append(x-y)
    def den(v,h):
        return 2+t*v*(h-v)
    def bias(v,h):
        return (v+h)/den(v,h)
    def prob(v,h):
        return (v+h)*den(v,h)/(4*h)
    def gain(v,h):
        return (h-v)**2/(2*h)
    def mean(a,b):
        return (a+b)/2
    eq(prob(v,h)+prob(-v,h),1)
    eq(sum(prob(i*v,h)*bias(i*v,h) for i in (-1,1)),v+gain(v,h))
    eq(gain(v,1)-gain(v,b),delta*(1-v*v/b)/2)
    eq(prob(v,1)-prob(v,b),-v*delta*(2-t*(v*v+b))/(4*b))
    eq(prob(v,h),bias(v,h)*den(v,h)**2/(4*h))
    eq(prob(w,c)-prob(v,c),(w-v)*(2+t*(c*c-w*w-w*v-v*v))/(4*c))
    eq(gain(n,b)-gain(k,1),-(n-k)*(1-mean(n,k))-delta*(1-n*n/b)/2)
    eq(-gain(k,1),-(n-k)*(1-mean(n,k))-(1-n)**2/2)
    eq((1-b*b/b)/2,(1-b)**2/(2*delta))
    for i in (-1,1):
        eq(bias(i*v,1)-bias(i*v,b),delta*2*(1-t*v*v)/(den(i*v,1)*den(i*v,b)))
        eq((bias(i*w,c)-bias(i*v,c))*mean(den(i*v,c),den(i*w,c)),
           i*(w-v)*(1-t*mean(bias(i*w,c),bias(i*v,c))*(c-i*(w+v))))
        dD=t*(i*(mean(1,b)*L-mean(k,u))-(k+u)*L)
        dK=(-1+i*L-mean(bias(i*k,1),bias(i*u,b))*dD)/mean(den(i*k,1),den(i*u,b))
        dp=i*((L*(2-t*(k*k+k*u+u*u))+k*(2-t*k*k))/b+t*(b*L-k))/4
        for expr,f in ((dD,den),(dK,bias),(dp,prob)):
            eq((f(i*u,b)-f(i*k,1))/delta,expr.subs(L,(u-k)/delta))
        # Fix the actual clipped values and the sixth fraction mu. Check the
        # terminal expression is affine in the fifth clipping fraction lam.
        incoming=lam*i*r+(1-lam)*j
        clip=mu*incoming-(1-mu)
        output=dK.subs(L,clip)+(incoming-clip if i>0 else 0)
        cost=-incoming*A-B+dp.subs(L,clip)*Q-P*E*output+lam*D
        assert sy.diff(cost,lam,2)==0
    eq(Q*u+(1-Q)*n-P*v-(1-P)*w,
       P*(u-v)+(1-P)*(n-w)+(Q-P)*(u-n))
    for ix,expr in enumerate(eqs):
        assert sy.cancel(expr)==0, f"identity {ix+1}"
    return len(eqs)


def domains():
    # Largest possible inputs through third ballot, including a copying third.
    assert (F(1,2)+1)/2==F(3,4)
    assert (F(3,4)+1)/2==F(7,8)
    assert (F(8,15)+F(5,6))/(2+F(8,15)*(F(5,6)-F(8,15)))==F(205,324)>F(5,8)
    assert (1+F(1,8))/(2+F(1,8)*F(7,8))==F(8,15)
    margins=set()
    for m,i in product((3,1,-1),(-1,1)):
        y=1+i*m
        assert (abs(y)==4)==(m==3 and i==1)
        if abs(y)==4:
            continue
        margins.add(y)
        for j in (-1,1):
            z=1+j*y
            assert (abs(z)==3)==(y==2*j)
            if abs(z)==1:
                assert [h for h in (-1,1) if 1+h*z==0]==[-z]
    assert margins=={-2,0,2}
    charts={(i,j,s):9*i+3*j+s for i,j,s in product(range(3),repeat=3)}
    lanes=[{3*j+(j+l)%3 for j in range(9)} for l in range(3)]
    assert set(charts.values())==set(range(27))==set.union(*lanes)
    assert sum(map(len,lanes))==27
    for (i,j,s),k in charts.items():
        assert (k//9,k//3%3,k%3)==(i,j,s)
    S=2**24
    assert 5*S//6<F(5*S,6)<(5*S+5)//6
    assert (2**24//23)*23<2**24


def exact(mode,M,v,z,b,c,d):
    """Condition on the specified margin and integrate physical signal laws."""
    def play(tail):
        if mode==2:
            tail=[z]+tail
        def visit(i,margin,a,q):
            if 7-len(tail)+i+abs(margin)>=8:
                return abs(a-q)/M
            h=M*tail[i]
            alpha=max(F(-1),min(F(1),(a-q)/((a+q)*h)))
            common=(1+alpha)/2
            contrast=h*(1-alpha**2)/4
            yes=a*(common+contrast)
            no=q*(common-contrast)
            p=visit(i+1,margin+1,yes,no) if yes+no else 0
            m=visit(i+1,margin-1,a-yes,q-no) if a+q>yes+no else 0
            return p+m
        return visit(0,(1,3,2)[mode],(1+M*v)/2,(1-M*v)/2)
    gain=play([1,c,max(b,d),min(b,d)])-play([b,c,1,d])
    levels=(0,F(1,4),F(1,2),F(5,8),F(3,4))
    bounds=[F(k,1024) for i,k in enumerate((4,8,10,10)) if levels[i]<=b<=levels[i+1]]
    if b>=levels[-1]:
        bounds.append((1-b)*F((1<<24)//23,1<<24))
    assert bounds and all(gain>(k if mode else -k) for k in bounds)


def examples():
    count=0
    for mode,b,M,v in product(range(3),(F(1,32),F(1,4),F(1,2),F(5,8),F(3,4),
                               F(7,8),1-F(1,65536)),(F(1,16),F(99,100)),
                              (F(0),F(1,2),F(3,4))):
        z=v if v and M<F(1,2) else F(15,16)
        exact(mode,M,v,z,b,F(1,64),F(63,64))
        # Exactly at the fifth copying threshold for an active fourth signal.
        k=(b+v)/(2+M*M*v*(b-v)) if v<b else v
        exact(mode,M,v,z,b,k,F(1,8))
        count+=2
    return count


def replay(root,latest_only=False):
    def digest(p):
        return sha256(p.read_bytes()).hexdigest()
    def checked(name):
        p=root/(name+"--run")
        meta=json.loads((p/"result.json").read_text())
        assert meta["result"]=="EXECUTED", f"{name} replay unfinished"
        assert meta["exit_code"]==0
        assert meta["driver_sha256"]==digest(Path(__file__).resolve().parents[1]/name/"run.sh")
        assert meta["log_sha256"]==digest(p/"replay.log")
        text=(p/"replay.log").read_text()
        assert "[FAIL]" not in text
        return text,meta["source_sha256"]
    latest,h=checked("seven_latest")
    direct=re.findall(r"^\[PASS\] chart(\d) mode(\d) (\d+) visits depth(\d+)$",latest,re.M)
    sec=re.findall(r"^\[PASS\] secant mode(\d) (\d+) visits depth(\d+)$",latest,re.M)
    expected=[
        [(2734985,29),(245,11),(479487,31)],
        [(10956249,29),(1751,12),(1004383,28)],
        [(23475093,33),(5383,16),(3190255,29)],
        [(149639113,37),(61231,20),(80100625,35)],
        [(968541,31),(14483,20),(9603505,46)]]
    assert [tuple(map(int,r)) for r in direct]==[(i,k,n,d) for i in range(4)
                                                 for k,(n,d) in enumerate(expected[i])]
    assert [tuple(map(int,r)) for r in sec]==[(k,n,d) for k,(n,d) in enumerate(expected[-1])]
    assert sum(n for row in expected for n,_ in row)==282235329
    if latest_only:
        return 15
    highfour,h2=checked("seven_highfour")
    assert h==h2
    matches=re.findall(r"^\[PASS\] chart(\d+) visits(\d+) depth(\d+) swaps(\d+) prefix(\d+) cpu[\d.]+$",highfour,re.M)
    rows=sorted(tuple(map(int,r)) for r in matches)
    assert [r[0] for r in rows]==list(range(27))
    published=Path(__file__).resolve().parents[1]/"seven_highfour"/"counts.tsv"
    with published.open() as f:
        records=[tuple(map(int,line.split())) for line in f if line[0].isdigit()]
    assert sorted(records)==rows
    for _,n,depth,swapped,fixed in rows:
        assert 2*(swapped+fixed)<=n+1 and depth<=65 and (not fixed or depth>=29)
    _,visits,depth,swap,pre=zip(*rows)
    assert (sum(visits),max(depth),sum(swap),sum(pre))==(168964265,35,81777341,2704805)
    return 42


if __name__=="__main__":
    if not __debug__:
        sys.exit("[FAIL] run without -O")
    parser=ArgumentParser()
    parser.add_argument("--replay",type=Path)
    parser.add_argument("--latest-only",action="store_true")
    args=parser.parse_args()
    try:
        domains()
        identities=secants()
        cases=examples()
        checks=replay(args.replay,args.latest_only) if args.replay else 0
    except Exception as exc:
        tb=exc.__traceback__
        while tb.tb_next:
            tb=tb.tb_next
        sys.exit(f"[FAIL] {type(exc).__name__} at line {tb.tb_lineno} {str(exc)[:80]}")
    print(f"[PASS] {identities} secants, tally and chart domains, {cases} conditional comparisons"+
          (f", {checks} fresh records" if checks else ""))
