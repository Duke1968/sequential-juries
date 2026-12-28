"""Independent algebra and coverage for n7/audit/high_four.md."""
from itertools import permutations, product
from collections import Counter
from math import comb
from sympy.polys.rings import ring
from sympy.polys.domains import ZZ


def verify(name, ok):
    if not ok:
        raise AssertionError(name)


def ranks():
    expected = [
        [80,20,4,7,3,3,3],
        [40,10,1,0,3,3,3],
    ]
    words = set()
    six = set()
    for weak in (0,1):
        parts = [set() for _ in range(7)]
        for x,y,z,c,d,e in permutations(range(6)):
            if x>y or e>min(c,d) or (weak and e):
                continue
            w = f"{x}{y}{z}6{c}{d}{e}"
            if x<e and y<z and d<z:
                words.add(w)
            if z<y:
                k = 0
            elif c<d:
                k = 1
            elif z<d:
                k = 2
            elif x<e:
                k = 3
            elif z<c:
                k = 4
            elif x<d:
                k = 5
                six.add(w)
            else:
                k = 6
            parts[k].add(w)
        verify("rank partitions", list(map(len,parts))==expected[weak])
        verify("survivors",parts[6]==set("3456210 2456310 2356410".split()))
    verify("first/last",words==set("0156342 0156432 0256341 0256431 0356241 0356421 0456231 0456321 0146532 0246531 0346521".split()))
    verify("first/six",six==set("1256430 1356420 1456320".split()))
    leads = Counter(1+k*(1+j*(1+i)) for i,j,k in product((-1,1),repeat=3))
    verify("fourth tallies",leads=={4:1,-2:1,2:3,0:3})
    verify("terminal path count",sum(n for m,n in leads.items() for sign in (-1,1)
                                      if abs(1+sign*m)==1 and m!=4)==10)


def identities():
    _, v,h,t,s,b,w,z,d,x = ring("v h t s b w z d x",ZZ)
    D = lambda v,h: 2+t*v*(h-v)
    A = (h+v)*D(v,h)
    verify("P v",A.diff(v)==2+t*(h*h-3*v*v))
    verify("P h",h*A.diff(h)-A==v*(t*(v*v+h*h)-2))
    verify("P t",A.diff(t)==v*(h*h-v*v))
    verify("K h",(h+v)*D(v,b)-(b+v)*D(v,h)==2*(h-b)*(1-t*v*v))
    verify("K v",(h+v)*D(w,h)-(h+w)*D(v,h)==(v-w)*(2-t*(h*h-h*(v+w)-v*w)))
    verify("probability h",b*(1+v)*D(v,1)-(b+v)*D(v,b)==(b-1)*v*(2-t*(b+v*v)))
    verify("probability v",A-(h+w)*D(w,h)==(v-w)*(2+t*(h*h-v*v-v*w-w*w)))
    verify("ratio contraction",4-v*(2+v*(1-v))**2==(1-v)**2*(4+4*v-v**3))
    H,T = h*h-s,t*s
    U = 1-T
    W = 4*U-t*H*T
    N = H*U*U
    # W/U is the source's denominator 4-rT.
    verify("moment h",N.diff(h)*W-N*W.diff(h)==8*h*U**3)
    verify("moment s",N.diff(s)*W-N*W.diff(s)==U*(t*H*(t*H-T*U)-(U+t*H)*W))
    verify("moment t",N.diff(t)*W-N*W.diff(t)==-2*H*s*(2*U-t*H)*U)
    verify("sixth gain",d*(x-w)**2-x*(d-v)**2==
           (d-x)*(d-v)*(x-w)-(d-x+w-v)*(x*(d-v)+d*(x-w)))
    verify("changed denominator",2*(D(w,x)-D(v,d))==
           t*((w+v)*(x-d)+(w-v)*(x+d-2*w-2*v)))
    # Signed 3:1 bias-mass difference, before deleting the clipped square.
    Z=t*w*w
    J=(1+b*b)*(2-Z)+2*b*(1-Z)-(1+b)*w*(2-Z-t*b)-2*w*w
    verify("signed bias difference",
           (1+w)*(b*D(w,1)+1+w)**2*D(w,b)-(b+w)*(D(w,b)+b+w)**2*D(w,1)
           == (1-b)*(1-Z)**2*J)
    M = 4*(1-Z)-t*t*w*w*(1-w*w)
    L = 4*(1-Z)-t*t*w*w*(b*b-w*w)
    verify("tie secant",((1-w*w)*L-(b*b-w*w)*M)*(1-Z)**2==
           4*(1-b*b)*(1-Z)**3)
    # Physical units for the two-trailer-vote comparison.
    def event(a,b):
        D = 2+w*(a-w)
        return (a+w)*(b*D+a+w)*(2*D**2+(a+w)*(b*D-a-w))*(2+w*(b-w))**2
    B=16-2*(x*x+h*h)-12*w*w+2*w**4+w*(x+h)*(8-3*w*w-x*h)+w*w*(x*x+4*x*h+h*h)
    verify("signed probability difference",event(x,h)-event(h,x)==
           (x-h)*(1-w*w)**2*(2*(x+h)+w*(x-w)*(h-w))*B)
    D=2+w*(h-w)
    P=(h+w)*D
    E=4*h*D*(z+w)**2-(h+w)*(z*D+h+w)**2
    verify("copying extension",E.diff(z)==2*(h-w)*D*(z*(2-w*w-h*w)-h+w))


def moment_certificate():
    _,j,r,t = ring("j r t", ZZ)

    def pair(a,b):
        # Conditional moments as squared posterior mean plus variance.
        def side(v):
            d = 2+t*v*(a-v)
            X = (a+v)**2
            A = d**2-t*X
            B = b*b*d**2-X
            W = 4*d**2*A-t*t*X*B
            H = (X*W+B*A**2).exquo(d**2)
            return ((a+v)*d*H, W)
        p,q = side(j)
        n,m = side(-j)
        return p*m+n*q,4*a*q*m

    p,q = pair(r,1)
    m,n = pair(1,r)
    f = 4-t*(2-t+(10-4*t)*j*j)
    C = (64*(p*n-q*m)-(1-r*r)*f*q*n).exquo(r*(1-r*r))
    verify("parity",all(i%2==k%2==0 for i,k,l in C))
    terms = {(i//2,k//2,l):int(c) for (i,k,l),c in C.items()}
    tensor(terms,"six_midcopy",[(0,1,4),(1,4,4),(0,1,1)])
    tensor(terms,"q0sixth",[(0,9,16),(49,64,64),(0,1,1)])


def tensor(terms,label,domain):

    # Direct tensor Bernstein weights on the three physical ranges. For
    # [L/d,H/d], each coefficient is multiplied by d^n times binom(n,i).
    for axis,(L,H,d) in enumerate(domain):
        degree = max(idx[axis] for idx in terms)
        weights = {}
        for k in range(degree+1):
            for i in range(degree+1):
                weights[k,i] = d**(degree-k)*sum(comb(k,m)*L**(k-m)*H**m*comb(degree-k,i-m)
                                               for m in range(max(0,i+k-degree),min(k,i)+1))
        out = Counter()
        for index,c in terms.items():
            for i in range(degree+1):
                w = weights[index[axis],i]
                if w:
                    out[index[:axis]+(i,)+index[axis+1:]] += c*w
        terms = out
    counts = Counter((c>0)-(c<0) for c in terms.values())
    verify(f"{label} coefficient signs {dict(counts)}",counts[-1]==0 and counts[1]>0)
    print(f"[PASS] {label} {counts[1]} positive, {counts[0]} zero, {counts[-1]} negative")


if __name__=="__main__":
    try:
        ranks()
        identities()
        moment_certificate()
    except AssertionError as exc:
        print("[FAIL]",exc)
        raise SystemExit(1)
    print("[PASS] 180 rank words, 8 four-vote histories, 10 live fifth-vote prefixes and secant identities")
