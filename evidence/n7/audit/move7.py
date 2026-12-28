"""Exact local checks for dmove and smallpair. No box traversals."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import re
import sys

import sympy as sy


def formal():
    a,b,c,d,e,u,v,t,k,z,x,C,q,r,s,h,j = sy.symbols("a b c d e u v t k z x C q r s h j")
    A,B,M,W,P,H,Q,Y = sy.symbols("A B M W P H Q Y")
    identities = []
    def eq(lhs,rhs):
        identities.append(lhs-rhs)

    # Active vote with a signed prior a. Differentiate before substituting signs.
    D=2+t*a*(b-a)
    K=(a+b)/D
    p=(a+b)*D/(4*b)
    ka,kb=sy.diff(K,a),sy.diff(K,b)
    pa,pb=sy.diff(p,a),sy.diff(p,b)
    eq(pa,(2+t*(b*b-3*a*a))/(4*b))
    eq(pb,-a*(2-t*(b*b+a*a))/(4*b*b))
    eq(ka,(2-t*(b*b-2*a*b-a*a))/D**2)
    eq(ka,sy.S.Half+(t*(3*a*a-b*b)-t*t*a*a*(b-a)**2/2)/D**2)
    eq(kb,2*(1-t*a*a)/D**2)
    eq(K-a,(b-a)*(1-t*a*a)/D)
    eq((b-K)*p,(b-a)*(b+a)*(1+t*a*b)/(4*b))
    eq(p*K-a,(b-a)**2/(4*b))
    eq(sy.diff((B*K+A)*p,a,2),(B-3*t*a*A)/(2*b))
    den=(2-t*v*v)**2-t*t*v*v*b*b
    moment=v*v+(b*b-v*v)*(1-t*v*v)**2/den
    eq(moment,sum((p*K*K).subs(a,i*v) for i in (1,-1)))
    eq(sy.diff(moment,b),8*b*(1-t*v*v)**3/den**2)
    eq(4*(1-t*v*v)-den,t*t*v*v*(b*b-v*v))
    weight=4*C*p.subs({a:-u,b:C})
    eq(weight*K.subs({a:-u,b:C}),(C-u)**2)
    eq(-sy.diff(weight,u),2+t*(C*C-3*u*u))
    eq(-sy.diff(p*weight,b)-sy.diff(p*weight,u)*kb,
       p*kb*(2+t*(C*C-3*u*u))-pb*weight)
    gain=lambda w,l:(w-l)**2/(4*w)
    # Incoming B-dot=-A, k-dot=-s, x-dot=-r, d-dot=-1.
    eq(A*gain(c,k)+s*B*sy.diff(gain(c,k),k),
       (c-k)/(2*c)*(A*(c-k)/2-B*s))
    m=(d-x)/(2*d)
    eq(A*gain(d,x)+B*(r*sy.diff(gain(d,x),x)+sy.diff(gain(d,x),d)),
       m*(A*(d-x)/2+B*(1-m-r)))
    # G=g(e,K), -dot(weight*G) on vote seven, and fifth branch mass update.
    for sig in (-1,1):
        eq(A*p.subs({a:sig*k,b:c})+B*s*sy.diff(p.subs({a:sig*k,b:c}),k),
           (A*p+B*s*sig*pa).subs({a:sig*k,b:c}))
        value=B*p*gain(e,K)
        cost=A*sy.diff(value,B)+sig*r*sy.diff(value,a)+sy.diff(value,b)
        eq(cost,(e-K)/(2*e)*((e-K)*(A*p+B*(pb+sig*r*pa))/2-B*p*(kb+sig*r*ka)))
    eq(sy.integrate((q+z)-(1-z),(z,0,1-q)),0)
    # The small-pair argument. Derivatives in squared ability, then tail caps.
    kval=K.subs({a:-u,b:2})
    eq(kval-(1-u/2)-t*u*(4-u*u)/4,
       t*t*u*u*(2+u)**2*(2-u)/(4*(2-t*u*(2+u))))
    eq(2*(1-t*k*k)-(1-t)*(2+t*k*(H-k)),
       t*((1-k)*(2+k)+k*(1-H)+t*k*(H-k)))
    eq(4*k*(gain(d,k)-gain(e,k)),(d-e)*k*(1-k*k/(d*e)))
    eq(sy.diff(k*(23-9*k/H)*(H-k)/16,k),H*(23-64*k/H+27*(k/H)**2)/16)
    eq(H*H*(k/H)*(1-k/H)*(2-sy.Rational(9,16)*(1+k/H)),
       k*(23-9*k/H)*(H-k)/16)
    eq((3-t)*(1-t/4)/16-t*(1+sy.Rational(9,16))/32-(sy.Rational(3,16)-4*t/25),
       sy.Rational(23,12800)*t+t*t/64)
    for i,expr in enumerate(identities):
        assert sy.cancel(expr)==0, f"identity {i+1}"
    return len(identities)


def tally():
    # Orient the second vote positively. i is the third vote, -i the fourth.
    live=0
    for opener,i,j,m in product((1,-1),repeat=4):
        votes=[opener,1,i,-i,-i*j]
        assert (abs(sum(votes))<3)==(opener<0 or i==j)
        if abs(sum(votes))<3:
            assert (sum(votes)+votes[-1]*m==0)==(m==opener)
            live += 1
    assert live==12


def rational():
    # All finite decimals below are exact.
    Y=F(12,17)
    k=F(21,34)
    H=F(3,4)
    assert (2-F(7,8))/2==F(9,16)
    assert 2/(2-H*(1+H)/4)**2<H
    assert F(1,2)+F(1,2)/F("1.5")**2<H
    assert F("1.5")-F(".375")*F("2.5")>0
    assert F(".08")-H*H/8>0
    assert 2-F(7,8)*(F("2.5")+F(7,8))/4>0
    assert (2-(F(1,2)+3*Y/8))/2==k
    assert (Y-F(".305"))/(2-3*Y**2/16)<F(".211")
    assert Y*(Y+Y/2)*F(".211")/4<F(".04")
    assert F(".5")*(4-F(".5")**2)/4-F(".01")>=F(".4")
    assert F(".75")-Y/16>=Y
    assert (F(".5")-F(".61")/(4*Y))*(1+F(".211"))*(1+F(1,32))/2<F(".178")
    assert F(".178")*F(7,8)*H<F(".117")
    assert H*(1+Y**2/32)*(1+3*Y/4)*(1+F(1,32))/2<F(".601")
    assert 3*k*k>H*Y and 3*Y>H
    assert k*(1-k*k/(H*Y))<F(".173")
    assert 2*(2-F(7,8))-3*H>=0
    assert F(".75")/(2+F(1,16))>=F(".36")
    assert 1+F(".64")**2+F(".64")**4<F("1.58")
    assert F(".601")*F(".173")<F(".105")
    assert F(".601")*F(".173")+F("1.58")*(H-k)**2/(4*F(".675"))<F(".115")
    assert F(".105")+F(".117")/16<F(".113")
    assert F(".115")+F(".117")*F(7,15)<F(".170")
    for t,h in ((F(".1"),F(".232")),(F(".25"),F(".170"))):
        assert (F(3,16)-F(".16")*t)*(Y+F(".675"))>h
        assert (3-t)**2*(F(".675")+F(".61"))/64>F(".113")
    assert F(1,4)-3*F(1,4)*F(9,32)>0
    assert (1+F(1,4))/2==F(5,8)
    assert F(9,8)*F(5,8)==F(45,64)
    assert 23-64*F(".60")+27*F(".60")**2<0
    S=1<<24
    for u in (F(11,20),F(10,17),Y,F(".61"),F(".675"),F(".42")):
        assert int(S*u)<S*u<int(S*u)+1


def replay(root):
    def digest(path):
        return sha256(path.read_bytes()).hexdigest()
    replays=[]
    ids=set()
    for slug in ("dmove","smallpair"):
        folder=root/(slug+"--run")
        meta=json.loads((folder/"result.json").read_text())
        assert meta["result"]=="EXECUTED" and meta["exit_code"]==0
        ids.add(meta["source_sha256"])
        assert digest(Path(__file__).resolve().parents[1]/slug/"run.sh")==meta["driver_sha256"]
        log=folder/"replay.log"
        assert digest(log)==meta["log_sha256"]
        lines=log.read_text()
        assert "[FAIL]" not in lines
        replays.append(lines)
    assert len(ids)==1
    d=re.findall(r"^\[PASS\] dmove ([01]) (\d+) nodes (\d+) leaves depth (\d+)$",replays[0],re.M)
    s=re.findall(r"^\[PASS\] small-pair (\d+) nodes (\d+) leaves depth (\d+)$",replays[1],re.M)
    assert d==[("1","1055","528","19"),("0","1461501","730751","31")]
    assert s==[("3423","1712","36")]
    for row in d+s:
        assert int(row[-3])+1==2*int(row[-2])


if __name__=="__main__":
    if not __debug__:
        sys.exit("[FAIL] run without -O")
    parser=ArgumentParser()
    parser.add_argument("--replay",type=Path)
    args=parser.parse_args()
    try:
        n=formal()
        tally()
        rational()
        if args.replay:
            replay(args.replay)
    except Exception as err:
        tb=err.__traceback__
        while tb.tb_next:
            tb=tb.tb_next
        sys.exit(f"[FAIL] {type(err).__name__} line {tb.tb_lineno} {str(err)[:90]}")
    print(f"[PASS] {n} exact identities, tally and rational inequalities"+
          (", three fresh chart records" if args.replay else ""))
