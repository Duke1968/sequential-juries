"""Exact proof checks for frontier/README.md, using rational interpolation and state likelihoods."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations
import json
from math import factorial
from pathlib import Path
import shlex


ROOT = Path(__file__).resolve().parents[2]
BASE = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
ONE = Q(1)
HALF = Q(1,2)
A = Q(3,4)
B = Q(59,100)
UB = Q(3,20)
C0 = 1+UB
ORDERS = tuple('3456'+''.join(x) for x in permutations('012'))


def interp(fun,n):
    """Standard-power coefficients from n+1 integer samples by Newton differences."""
    vals = [fun(Q(i)) for i in range(n+1)]
    result = [Q(0)]*(n+1)
    term = [ONE]
    for i in range(n+1):
        coeff = vals[0]/factorial(i)
        for j,r in enumerate(term):
            result[j]+=r*coeff
        vals = [y-x for x,y in zip(vals,vals[1:])]
        term = [x-i*y for x,y in zip([Q(0)]+term,term+[Q(0)])]
    for u in (Q(1,3),Q(n+1)):
        assert sum(x*u**i for i,x in enumerate(result))==fun(u)
    return result


def cap(C):
    return (8*C-4)/19


def basics():
    assert 2*cap(ONE)<1 and 3*cap(Q(2))<2
    assert cap(Q(8,5))<HALF and Q(8,5)/cap(Q(8,5))==Q(38,11)
    assert Q(1,27)<Q(1,25)   # square of the uniform q-bound factor
    z = Q(15,16)
    assert z*(1-z)**2<Q(1,256)
    assert z*(1-z)*(3-z)**2/8<Q(1,32)
    # Exhaust counts of weak observations and the omitted strongest cost.
    best = []
    for k in range(6):
        for m in range(min(2,5-k)+1):
            ell = 5-k-m
            residual = (Q(0),Q(1,256),Q(1,32))[m]
            assert residual<=A**ell*(1-A**m)/5
            bound = A*(1-A**k)-Q(9,64)+(1-A**(5-k))/5
            assert A*(1-A**k)-Q(9,64)+(1-A**ell)/5+residual<=bound
            best.append(bound)
    assert max(best)==Q(1767,4096)<Q(225,512)
    assert max(best)+Q(32,135)<Q(27,11)**2/8
    assert Q(4,27)*Q(8,5)==Q(32,135)
    # Pair reversal even when the unit copies.
    for i in range(3):
        C = ONE+Q(i,2)
        assert C*(3-C)>=2
    # The displayed bound on quartic perturbation uses two split intervals.
    assert Q(15,8)**2*Q(4,27)<Q(73,100)**2
    assert (1-Q(15,16))/(2*cap(Q(15,8)))+Q(7,32)==Q(3,11)
    assert Q(6,11)<Q(73,100)
    assert (1-C0/2)/cap(C0)+Q(7,16)<2
    assert Q(3,4)-Q(400,529)/4+Q(400,529)**2/16>B
    assert Q(83,52)-2+Q(7,8)*cap(Q(83,52))==0
    assert 1-Q(83,104)+Q(7,16)*cap(Q(83,52))==Q(21,52)<HALF
    for k in range(4):
        ell = A**(4-k)
        m = 1-A**k-(B/4 if k else 0)-(B*B/4 if k>=2 else 0)
        if k:
            assert m>0
        if k>1:
            assert (k-1)*A**(k-1)>B*B
        assert m+Q(73,100)*(A-ell)<Q(11,32)
    assert A*(1-A**3)-Q(9,64)==Q(75,256)


def small():
    H = cap(C0)
    assert H==Q(26,95)
    for k in range(3):
        m = 1-Q(1,2**k)
        ell = A**(4-k)
        assert 2-3*ell>=0
        loss = 2*(1-ell)*C0*H*max(0,A-(A-m)*H/(4*UB))
        assert (1-3*m*m*H*H)/4-loss>Q(1,250)
    assert (2-A)**2/(4*A)==Q(25,48)
    assert 1-7*H/8-UB>0
    def price(d):
        C = 1+d
        H = cap(C)
        m = Q(7,8)
        omitted = (1-(C+m*H)/2)**2/8
        pair = d*(1-3*(m*H)**2)/4
        residual = Q(25,48)*C*H*((m-A)*H/4+3*d/4)
        return omitted+pair-residual-H**2*(A*(1-A**3)-Q(9,64))
    c = interp(price,3)
    assert c[2:]==[-Q(6025,17328),-Q(583,2166)]
    assert price(Q(0))==Q(983,138624)
    assert price(UB)==Q(31493,34656000)>Q(9,10000)


def entries(C):
    H = cap(C)
    u,V = 1-C/2,7*H/8
    N = Q(1,4)-Q(11,32)*H*H
    def f(x):
        # Signed algebraic continuation of the expression on the active side.
        r = x/(2*H)
        return x*x+H*H*r*(1-r)*(2-A*(1+r))
    def both(v):
        return sum((C-s*v)*f(u+s*v/2)/2 for s in (1,-1))
    q = interp(both,4)
    assert q[1]==q[3]==0 and q[4]==-Q(3,256)/H
    assert q[2]==C/8-(5*H/8+u)/2+9*u*(C-2*u)/(128*H)
    one_sign = (1-u-V/2)*f(u+V/2)
    return [H*(N-e) for e in (q[0],q[0]+q[2]*V**2,one_sign)]


def quartics():
    lower = ((179,3250,9799,13100,7129),
              (369,4264,11240,12931,6114),
              (256,11712,16635,7337,256))
    for j,row in enumerate(lower):
        def polynomial(w):
            return 100000*(1+w)**4*entries(2-(2-C0)/(1+w))[j]
        q = interp(polynomial,4)
        assert all(coef>=a>0 for coef,a in zip(q,row))
        assert q[4]==100000*entries(Q(2))[j]
        # Published integer lower bounds need not equal the floors.
        extras = ({3:1},{0:1},{0:2181})[j]
        assert all(int(x)-b==extras.get(i,0) for i,(x,b) in enumerate(zip(q,row)))


def exact(profile,name):
    """Integrate the two conditional signal densities with prior state weights."""
    def evaluate(i,lead,u,v):
        if abs(lead)>7-i:
            return u if lead>0 else v
        h = profile[int(name[i])]
        z = (v-u)/(h*(u+v))
        if abs(z)>=1:
            return evaluate(i+1,lead+(1 if z<0 else -1),u,v)
        p = (1-z)/2
        b = h*(1-z*z)/4
        return (evaluate(i+1,lead+1,u*(p+b),v*(p-b))+
                evaluate(i+1,lead-1,u*(1-p-b),v*(1-p+b)))
    return evaluate(0,0,HALF,HALF)


def scan(profile,optimum,bits=160):
    """Independent prefix search with floors on decision masses only.

    Conditional on a positive first vote, state masses are (A,B)*L/T.
    Each live prefix expands using a normalized threshold, integrating both
    signal tails under both states. The objective is a sum over terminal leaves.
    """
    ab = [(a.numerator,a.denominator) for a in profile]
    candidates = set(ORDERS)
    target = optimum*(1<<bits)
    tally = 0
    best = -1
    def walk(word,left,live,subtotal):
        nonlocal tally,best
        n = len(word)+1
        for i in left:
            nxt = []
            score = subtotal
            a,b = ab[i]
            for A,B,L,T,k in live:
                c,d = a*(A+B),b*(A-B)
                if abs(d)>=c:
                    if d>0:
                        if k==3:
                            score+=(L*A<<bits)//T
                        else:
                            nxt.append((A,B,L,T,k+1))
                    elif n-k==4:
                        score+=(L*B<<bits)//T
                    else:
                        nxt.append((A,B,L,T,k))
                    continue
                # Threshold -d/c and state-conditional tail factors.
                h = 2*b*(A+B)
                den = 2*h*c*T
                U,V = L*(c+d),L*(c-d)
                if k==3:
                    score+=(U*A*(h+c-d)<<bits)//den
                else:
                    nxt.append((A*(h+c-d),B*(h-c+d),U,den,k+1))
                if n-k==4:
                    score+=(V*B*(h+c+d)<<bits)//den
                else:
                    nxt.append((A*(h-c-d),B*(h+c+d),V,den,k))
            s = word+str(i)
            if n==7:
                assert not nxt
                tally+=1
                if s in candidates:
                    assert score<=target<score+35
                    candidates.remove(s)
                else:
                    best = max(best,score)
            else:
                walk(s,left-{i},nxt,score)
    for i,(a,b) in enumerate(ab):
        walk(str(i),set(range(7))-{i},[(2*b+a,2*b-a,1,4*b,1)],0)
    assert not candidates and tally==5040
    # Also verify the separation at the archival scale of 135 fractional bits.
    assert best+35+(35<<(bits-135))<target


def cases(full):
    ratios = (Q(10001,10000),C0,Q(5,4),Q(4,3),Q(3,2),Q(8,5),
              Q(27,16),Q(7,4),Q(19999,10000))
    count = 0
    for c in ratios:
        H = cap(c)
        for p in (Q(1,10000),Q(999,1000)/c):
            for row in ((1,2,3,4,5),(996,997,998,999,1000)):
                profile = tuple(p*H*i/row[-1] for i in row)+(p,p*c)
                assert 0<profile[0] and profile[-1]<1 and all(x<y for x,y in zip(profile,profile[1:]))
                assert 2*profile[2]<profile[-1] and 8*profile[6]==4*profile[5]+19*profile[4]
                table = {exact(profile,o) for o in ORDERS}
                assert len(table)==1
                if full:
                    scan(profile,table.pop())
                count+=1
        e,p = Q(1,10**12),Q(1,100000)
        profile = tuple(p*(H+(10000-i)*e) for i in range(4,-1,-1))+(p,p*c)
        assert 8*c<4+19*profile[4]/p and exact(profile,'3456210')>exact(profile,'3456201')
    assert count==36


def receipt(path):
    folder = path/'frontier--check'
    info = json.loads((folder/'result.json').read_text())
    log = (folder/'replay.log').read_bytes()
    driver = 'n7/frontier/check.py'
    assert info['job']=='frontier/check' and shlex.split(info['command'])[-2:]==['-B',driver]
    assert info['source_sha256']==BASE and info['exit_code']==0 and info['result']=='EXECUTED'
    assert info['driver_sha256']==sha256((ROOT/driver).read_bytes()).hexdigest()
    assert info['log_sha256']==sha256(log).hexdigest() and b'[FAIL]' not in log
    lines = [line for line in log.decode().splitlines() if line.startswith('[PASS]')]
    assert lines==info['evidence'] and len(lines)==2
    assert 'three quartic expansions' in lines[0] and '36 full frontier scans' in lines[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--replay',type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError('enable assertions')
    basics()
    small()
    quartics()
    cases(args.full)
    if args.replay:
        receipt(args.replay)
    print('[PASS] full frontier, cubic and 15 quartic coefficients, 36 equality profiles, 9 strict comparisons,',
          36*int(args.full),'independent 5040-order scans,',int(bool(args.replay)),'receipt')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        loc = traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL] full frontier',type(exc).__name__,loc.name,loc.lineno,str(exc)[:110])
        raise SystemExit(1)
