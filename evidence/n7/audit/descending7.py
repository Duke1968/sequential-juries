"""Independent descending-suffix proof checks. No interval traversal."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import permutations, product
from math import comb
from pathlib import Path
import json
import sys

import sympy as sy
from sympy.polys.rings import ring


def orthant(p):
    # i=a/(15+15a), j=i*b/(1+b), t=c/(15+15c).
    terms = {(u+v,v,w):int(n) for (u,v,w),n in p.items() if n}
    degree = tuple(max(col) for col in zip(*terms))
    for axis,(d,scale) in enumerate(zip(degree,(15,1,15))):
        mat = [[scale**(d-k)*comb(d-k,l-k) for l in range(k,d+1)] for k in range(d+1)]
        nxt = {}
        for e,n in terms.items():
            k = e[axis]
            for l,m in enumerate(mat[k],k):
                f = e[:axis]+(l,)+e[axis+1:]
                nxt[f] = nxt.get(f,0)+n*m
        terms = nxt
    count = 1
    for d in degree:
        count *= d+1
    return len(terms)==count and min(terms.values())>0, count


def adverse():
    """Put all seven scaled differences over one positive denominator."""
    R,i,j,t = ring("i,j,t",sy.ZZ)
    x,r = 1-j,1-i

    def pieces(a,b):
        # Direct first gain and the two conditional (unclipped) gains after it.
        branch = []
        for sign in (1,-1):
            D = 2+t*sign*r*(a-sign*r)
            U = a+sign*r
            E = b*D-U
            G = 2*D*D-t*U*(b*D+U)
            branch.append((D,U,E,G))
        d1,d2 = (p[0] for p in branch)
        allq = d1*d1*d2*d2*branch[0][3]*branch[1][3]
        common = (4*b*(a-r)**2*d1*d2
                  +sum(U*E**2*branch[1-k][0] for k,(D,U,E,G) in enumerate(branch)))
        nums = [common*allq.exquo(d1*d2)]
        for D,U,E,G in branch:
            nums.extend((U*E*G*allq.exquo(D*D), U*E**2*allq.exquo(D), U*E**3*allq.exquo(G)))
        return nums,allq

    left,q = pieces(x,R.one)
    right,d = pieces(R.one,x)
    den = 16*x*q*d
    n,p,u,z,m,v,y = [(a*d-b*q).exquo(j) for a,b in zip(left,right)]
    # A=(p+m)/4den, B=(z+y)/4den. w=122/125 exactly.
    w1,w2 = 122,125
    cost4 = 4*w1*w2*n+w1*w1*(p+m)-2*w1*w2*(u+v)+w2*w2*(z+y)
    certs = (
        -89*den-1000*n,
        25*p-16*den, 39*den-50*p,
        p+m, 14*den-25*(p+m),
        -z-y, 2*den+25*(z+y),
        4*w1*w2*(87+232*i-200*t)*den-2000*cost4)
    count = 0
    for k,cert in enumerate(certs):
        ok,nterms = orthant(cert)
        assert ok, f"triangular polynomial {k+1}"
        count += nterms
    return count


def algebra():
    v,w,b,x,h,t = sy.symbols("v w b x h t")
    D = lambda v,b: 2+t*v*(b-v)
    K = lambda v,b: (b+v)/D(v,b)
    P = lambda v,b: (b+v)*D(v,b)/(4*b)
    f = b*b-v*v-v*w-w*w+t*v*w*(b-v)*(b-w)/2
    assert sy.cancel((K(v,b)-K(w,b))*D(v,b)*D(w,b)
                     -(v-w)*(D(v,b)*D(w,b)/2-t*f))==0
    assert sy.cancel(sy.diff(K(v,b),b)*D(v,b)**2-2*(1-t*v*v))==0
    assert sy.cancel(4*b*b*sy.diff(P(v,b),b)+v*(2-t*(b*b+v*v)))==0
    prob = lambda a,b: P(h,a)*P(K(h,a),b)
    mass = lambda a,b: prob(a,b)*K(K(h,a),b)
    d = D(h,1)*D(h,x)
    scale = (1-x)*(1-t*h*h)**2
    C = ((1+x*x)*(2-t*h*h)+2*x*(1-t*h*h)
         -(1+x)*h*(2-t*h*h-t*x)-2*h*h)
    B = (16-2*t*(1+x*x)-12*t*h*h+2*t*t*h**4+
         t*h*(1+x)*(8-3*t*h*h-t*x)+t*t*h*h*(1+4*x+x*x))
    assert sy.cancel(16*x*d*(mass(1,x)-mass(x,1))-scale*C)==0
    assert sy.cancel(16*x*d*d*(prob(1,x)-prob(x,1))
                     -scale*(2*(1+x)+t*h*(1-h)*(x-h))*B)==0
    z = sy.symbols("z")
    J = D(v,x)*D(-v,x)
    mean = sum(P(s*v,x)*K(s*v,x)**2 for s in (1,-1))
    assert sy.cancel(J*(mean-v*v)-(x*x-v*v)*(1-t*v*v)**2)==0
    U,E,G = x+v,z*D(v,x)-x-v,2*D(v,x)**2-t*(x+v)*(z*D(v,x)+x+v)
    opp = P(v,x)*P(-K(v,x),z)
    assert sy.cancel(16*x*z*D(v,x)**2*opp-U*E*G)==0
    assert sy.cancel(K(-K(v,x),z)*G-D(v,x)*E)==0


def scalars():
    T = F(".064")
    a,b,c,d = F(7,15),F(14,15),F(13,16),F(1,15)
    assert F(3,8)/(F(7,8)*F(27,8)) < F(".127")
    # K(-v,1) decreases in v, so use v=7/15 in numerator and denominator.
    assert (1-a)/(2-a*(1+a)*F(".127")) < F(".28")
    assert F("1.25")/(2+F(".25")*F(".127")) > F(".61")
    assert F(".75")*F(".28")/2 <= F(".106") < F(".61")*F(".25")*F(".75")
    assert b/(1-F(25,24)*T)==1
    assert F(".7")/F("1.008") > F(".694") and b/4>F(".233")
    assert F("1.694")/F("2.016")>F(".84") and F("1.233")/F("2.016")>F(".61")
    assert F(".75")-b/8 < F(".634") and F(".61")*F("3.11")>F("1.89")
    assert (1-a*a)/(2*(2-F(".75")*T)) < F(".201")
    assert (1-F(".694")**2-F(".694")*F(".233")-F(".233")**2+T/32)/4 < F(".08")
    assert F(".75")**2+F(".75")*F(".28")+F(".28")**2<1
    assert F(".875")*F(".634")*F("3.5")*F("3.259")/2 < F("3.17")
    assert F(".634")*F("3.259") < F("2.067")
    assert (F(".201")+F(".08"))/2<=F(".141")
    assert F(".141")/2+F("1.45")/4<=F(".435")
    assert b/F("2.016")>F(".46")
    assert F(4,15)+F(".106")*T<F(".274") and F(".75")*F(".274")/2<F(".103")
    assert F(".274")*F(".726")-F(".75")/4<F(".02")
    assert (F(".103")/F("1.25")+F(".095")/F("1.73"))/(1-F(".095")*T/F("1.73"))<F(".14")
    assert F("4.134")/4/(2-F("3.0625")*T)<F(".58")
    v = sy.symbols("v")
    r = sy.Rational
    # Coefficient signs, then endpoint tests for univariate bounds.
    p = (r("1.45")*(2-r("3.0625")*v)*(2-r("2.067")*v)
         -(r("2.625")-r("1.89")*v)**2+r(".84")**2+r(".84")*r(".61")+r(".61")**2-r("3.17")*v)
    assert all(k>0 for k in sy.Poly(p.subs(v,T-v),v).all_coeffs())
    p = (1+r(".27")*v)-(1-r(".46")*v)*(1+r(".14")*v)*(1+r(".01")*v)*(1+r(".58")*v)
    assert all(k>=0 for k in sy.Poly(p,v).all_coeffs())
    x=1-v
    R=13*(2+x)*(6+x)*(r(".28")+r(".49")*v)-(2-x)*(6-x)*(13+2*x)*(1+r(".27")*T)
    assert all(R.subs(v,z)>0 and sy.diff(R,v,2).subs(v,z)<0 for z in (0,d))
    J=F(".875")+F(".435")*T
    assert 1-J>d and (3+J)/4<F(".976")
    assert c*(1-c)<F(".153")
    assert (1-T)**2*4*(16-16*T)/(16*(2+F(".153")*T)**4)>F(".19")
    assert (6-(1+b)*c*(2-2*T)-2*c*c)/(64*b)<F(".04")
    assert F(".19")*(1+c)/4-F(".04")/(2*c)>F(".06")
    assert (2-2*d)/8>d
    assert -F(".089")+F(".78")/8+d/(16*b)<F(".014")
    assert F(".14")+F(".02")/F(".976")**2<F(".17")
    assert F(".49")*(F(".0435")+F(".116")*d)<F(".28")*(F(".116")*b-F(".2")*T)
    assert F(".17")*(F(".28")+F(".49")*d)<F(".06")
    # Direct positivity after t=T*y/(1+y), including both closed ends.
    j=r(".875")+r(".435")*v
    E=1-r(25,24)*v
    q=(E*(1-j)*(6+2*j)*(1-v*j**2)**2
       -16*r(".28")*((r(".0435")-v/10)*E+r(".116")*(E-b))*(2+r(".153")*v)**2)
    terms=sy.Poly(q,v)
    assert all(sum(terms.nth(k)*T**k*comb(terms.degree()-k,m-k) for k in range(m+1))>0
               for m in range(terms.degree()+1))


def tied():
    def conditional(weights, order, yes, no):
        a,b = weights
        if yes==4 or no==4:
            return a if yes==4 else b
        h = order[0]
        g = max(-1,min(1,(a-b)/((a+b)*h)))
        pa,pb = ((1+F(g))/2+sg*h*(1-g*g)/4 for sg in (1,-1))
        out = F(0)
        for sign,m,n in ((1,a*pa,b*pb),(-1,a*(1-pa),b*(1-pb))):
            if m+n:
                out += conditional((m,n),order[1:],yes+(sign==1),no+(sign==-1))
        return out

    p=F(1,20)
    X,Y=p*F(".98"),p*F(".99")
    def K(r,h):
        return (h+r)/(2+r*(h-r))
    def P(r,h):
        return (h+r)*(2+r*(h-r))/(4*h)
    count=0
    for C in (F(5,2),F(21,8),F(23,8)):
        u,m=K(X/2,Y),K(-X/2,Y)
        U,S=K(u,p),K(m,p)
        k,l=K(-U,C*p),K(-S,C*p)
        R=P(-X/2,Y)*P(m,p)*P(-S,C*p)/(P(X/2,Y)*P(u,p)*P(-U,C*p))
        all6=set(permutations("abc"))
        def test(a,b,c,winners):
            assert 0<a<b<c<X
            values={}
            for word in all6:
                order=tuple(dict(a=a,b=b,c=c)[s] for s in word)
                values[word] = conditional(((1-k)/2,(1+k)/2),order,3,1)
                values[word] += R*conditional(((1+l)/2,(1-l)/2),order,2,2)
            expected=set(winners.split()) if winners else {"".join(w) for w in all6}
            assert expected=={"".join(w) for w in values if values[w]==max(values.values())}
        c=min(l,p*F(".97"))
        if k<c:
            b=K(k,c)
            test(k/2,k,c,"")
            test(k,(k+c)/2,c,"acb cab cba")
            test(b,(b+c)/2,c,"cab cba")
            test((b+c)/2,(b+3*c)/4,c,"cba")
            count += 4
        else:
            test(c/3,2*c/3,c,"")
            count += 1
        c=p*F(".97")
        if l<c:
            v,b=K(-l,c),K(l,c)
            test(v/2,v,c,"cba cab bca acb")
            test(K(-v,p/2),p/2,c,"cba acb")
            test(v,b,c,"cba acb")
            test(k,l,c,"cba")
            test(l,(c+l)/2,c,"cba")
            test((c+3*l)/4,(c+l)/2,c,"cba")
            count += 6
    return count


def batch(root):
    def digest(p):
        return sha256(p.read_bytes()).hexdigest()
    ids=set()
    for stage,script in (("sym01","coefficients"),("pydep02","check")):
        folder=root/stage/("descending--"+script)
        meta=json.loads((folder/"result.json").read_text())
        assert meta["result"]=="PASS" and meta["exit_code"]==0
        # The sym01 manifest predates inclusion of a separate log digest.
        target = ("9ee2cdebb61bd3b45096b4891a2adcf647e4c57affe58a519548122f78ad776a"
                  if stage=="sym01" else meta["log_sha256"])
        assert digest(folder/"replay.log")==target
        here=Path(__file__).resolve().parent
        check=here.parent/"descending"/(script+".py")
        if stage=="sym01":
            assert digest(check)==meta["driver_sha256"]
        else:
            queue=json.loads((root/stage/"queue.json").read_text())
            assert digest(here/"rebuild_probe.sh")==meta["driver_sha256"]==queue["setup"]
            assert digest(check)==queue["dependencies"]["n7/descending/check.py"]
            assert meta["command"].endswith(" n7/descending/check.py")
        ids.add(meta["source_sha256"])
    assert len(ids)==1


if __name__=="__main__":
    if not __debug__:
        sys.exit("[FAIL] Run without -O")
    parser=ArgumentParser()
    parser.add_argument("--replay",type=Path)
    args=parser.parse_args()
    try:
        algebra()
        scalars()
        cases=tied()
        size=adverse()
        if args.replay:
            batch(args.replay)
    except Exception as error:
        tb=error.__traceback__
        while tb.tb_next:
            tb=tb.tb_next
        sys.exit(f"[FAIL] {type(error).__name__} line {tb.tb_lineno} {str(error)[:90]}")
    print(f"[PASS] descending exchange, {size} positive coefficients, {cases} exact suffix sets"+
          (", two fresh digests" if args.replay else ""))
