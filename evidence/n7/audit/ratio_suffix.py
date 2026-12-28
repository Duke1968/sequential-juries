"""Local algebra and independent stopped observations for the three ratio suffixes."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import permutations, product, combinations
import json
from math import comb
from pathlib import Path
from random import Random
import subprocess
import sys
import tempfile
import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
SRC = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
DIRECTORIES = ('suffix_below','suffix_ordered','suffix_close')
S = 2**24
ONE = Q(1)
symbolic = 0


def identity(x):
    global symbolic
    assert sp.cancel(x)==0
    symbolic += 1


def algebra():
    x,a,b,h,y,z,t = sp.symbols('x a b h y z t')
    D = lambda r,s: 2+t*r*(s-r)
    K = lambda r,s: (r+s)/D(r,s)
    P = lambda r,s: (r+s)*D(r,s)/(4*s)
    s,d = K(a,b),K(-a,b)
    identity(1-b/(s+d)-t*t*a*a*(b*b-a*a)/(4*(1-t*a*a)))
    identity(sp.diff(-sp.log(P(-a,b)),a)-1/(b-a)-t*(b+2*a)/D(-a,b))
    identity((b/2-d).subs(t,1/b**2)-a/(4+2*a/b))
    identity((s-b/2-a/4)*4*D(a,b)-a*(2-t*(2*b+a)*(b-a)))
    identity((s-d-a/2)*D(a,b)*D(-a,b)-a*(2*(1-t*b*b)+t*t*a*a*(b*b-a*a)/2))
    identity(P(a,b)-sp.Rational(1,2)-a*(2+t*(b*b-a*a))/(4*b))
    # Secant from x=a to x=b, at the tied prior h.
    gain = lambda c,r: (c-r)**2/(4*c)
    identity(gain(b,h)-gain(a,h)-(b-a)*(1-h*h/(a*b))/4)
    identity(P(-h,b)-P(-h,a)-(b-a)*h*((2-t*h*h)/(a*b)-t)/4)
    for j in (-h,h):
        identity(K(j,b)-K(j,a)-(b-a)*2*(1-t*j*j)/(D(j,b)*D(j,a)))
    identity(1-K(h,a)-(1-a)-(a-h)*(1+t*h*a)/D(h,a))
    L,V = y-h,z*D(-h,y)
    identity(16*(gain(y,h)+P(-h,y)*gain(z,K(-h,y)))-L/y*(V+2*L+L*L/V))
    identity(16*gain(y,h)-L/y*(V+2*L+L*L/V-(L-V)**2/V))
    # Compact secant for V+2L+L^2/V, inputs (a,x) and (b,y).
    expr = lambda l,v: v+2*l+l*l/v
    identity(expr(b,y)-expr(a,x)-(y-x)*(1-a*b/(x*y))-(b-a)*(2+a/x+b/y))
    # Trailer at magnitude h. j is the bias after one confirmation.
    d = 1-h
    X = h+d*y
    F = D(h,X)
    j = K(h,X)
    J = (1-t*h*h)*y/F
    identity(j-h-d*J)
    identity(1-K(j,1)-d*(1-J)*(1+t*j)/D(j,1))
    T = ((1+t*h)**2*d*y**2+2*y*(h**3*t*(t-2)+3*h+2)-4*(1+h)*(1-t*h*h))/(16*X*F)
    identity(P(h,X)*(1+j)**2/4-(1+h)**2/4-d*d*y*T)
    # Log-cost and loss factors, all decimal constants converted to rationals.
    for gamma,pts in (
        (Q(15,8),[(Q(7,8),2)]),
        (Q(7,4),[(Q(7,8),Q(21,10)),(Q(1,2),Q(27,20))]),
        (Q(13,8),[(Q(7,8),Q(5,2)),(Q(3,4),Q(21,10)),(Q(1,2),Q(8,5))])):
        for v,limit in pts:
            assert 1/(gamma-v)+(gamma+2*v)/(2*gamma**2-v*(gamma+v))<=limit
        tmax = 1/gamma**2
        assert (gamma-Q(3,4))/(2-Q(3,4)*(gamma+Q(3,4))*tmax)<gamma/2
        assert Q(9,7)-tmax/(2-2*tmax)>Q(1,2)
    for c,r,j,er,ej in ((Q(7,10),Q(2,5),Q(1,10),Q(19,20),1),
                         (Q(2,3),Q(9,20),Q(1,5),Q(9,10),1),
                         (Q(3,5),Q(14,27),Q(5,14),Q(4,5),Q(9,10))):
        assert (1-r)*(1+c*r)**2 >= er and (1-j)*(1+c*j)**2>=ej
    assert Q(1,4)*Q(5,2)**2/12< Q(1,7)
    assert Q(9,16)*(1+Q(9,16))/2>=Q(7,16)
    assert (1-Q(7,16))/(2-Q(64,169)*Q(7,16)*(1+Q(7,16)))<Q(7,16)
    assert 2-Q(64,169)*Q(3,4)*Q(7,4)>Q(3,2)


# Enumerate raw signal-threshold probabilities under each state separately.
# Bias is normalized by c; g denotes physical c, not its square.
def children(state, x, g):
    mass,lead,path = state
    u = (mass[0]-mass[1])/(g*sum(mass))
    if abs(u)>=x:
        i = 1 if u>0 else -1
        yield mass,lead+i,path+(i,)
        return
    cut = -u/x
    for i in (1,-1):
        m = tuple(p*((1-i*cut)/2+i*theta*g*x*(1-cut**2)/4)
                  for theta,p in zip((1,-1),mass))
        yield m,lead+i,path+(i,)


def bias(state,g):
    m = state[0]
    return (m[0]-m[1])/(g*sum(m))


def value(seq,state,g):
    if abs(state[1])>len(seq):
        return state[0][int(state[1]<0)]
    return sum(value(seq[1:],p,g) for p in children(state,seq[0],g))


def posterior(v,x,t):
    return (x+v)/(2+t*v*(x-v))


def profile(pref,a,b,g,mode):
    states = [((Q(1,2),Q(1,2)),0,())]
    for x in pref:
        states = [u for s in states for u in children(s,x,g)]
    live = [s for s in states if abs(s[1])<=3]
    ties = [abs(bias(s,g)) for s in live if not s[1]]
    t = g*g
    active = any(abs(bias(s,g))<a for s in live)
    A,B,E = (a,ONE,b),(b,ONE,a),(ONE,b,a)
    scores = {f:sum(value(f,s,g) for s in states) for f in permutations(A)}
    top = max(scores.values())
    assert top==max(scores[B],scores[E])
    assert not active or scores[A]<top
    # Threshold mode may omit B only if it copies on every tie.
    omit = mode==2 and b<=min(ties)
    if omit:
        assert scores[B]<=scores[E]
    got = {f for f in ((E,) if omit else (B,E)) if scores[f]==top}
    if E in got:
        for f in ((A,B) if omit else (A,)):
            s = f[0]
            def equal(row):
                v = bias(row,g)
                u = abs(v)
                if u>=1:
                    return True
                if row[1]:
                    return v*row[1]<0 and u>=s
                w = posterior(-u,ONE,t)
                return u>=s and posterior(u,ONE,t)>=b and (w>=b or (s==a and posterior(-w,b,t)>=a))
            if all(map(equal,live)):
                got.add(f)
    for f,h,j in list(got):
        fifth = [u for s in live for u in children(s,f,g) if abs(u[1])==1]
        if all(not -h < -u[1]*bias(u,g) < j for u in fifth):
            got.add((f,j,h))
    assert got=={f for f,v in scores.items() if v==top}
    assert all(0<abs(bias(s,g)) for s in live)
    return active, len(got)>1, any(abs(bias(s,g)) in (a,b) for s in live)


def examples():
    rng = Random(7513)
    data = []
    for mode,gamma in enumerate((Q(15,8),Q(7,4),Q(13,8))):
        for i in range(48):
            z = Q(65+i%3,64)
            C = (gamma+Q(i%5,32))*z
            x = Q(rng.randrange(1,60),64)
            y = Q(rng.randrange(32,64),64)
            if mode!=2 and i%5 in (0,1):
                y = x/(2+i%5)
            if mode==2 or y==x:
                x = y*Q(rng.randrange(1,32),32)
            if mode==0 and i%3:
                z = posterior(x/2,y,Q(1,64)) if y>x/2 else x/2
                if i%3==2:
                    z /= 2
            pref = x,y,z,C
            g = Q(1,8) if mode==0 else Q(1,4+i%3)
            v = posterior(x/2,y,g*g) if y>x/2 else x/2
            h = posterior(-max(v,posterior(v,z,g*g)),C,g*g)
            assert 0<h<1
            # Include exact vote-five thresholds at trailer and split ties.
            m = posterior(-x/2,y,g*g) if y>x/2 else 0
            r = posterior(-max(m,posterior(m,z,g*g)),C,g*g)
            a,b = ((h,(1+h)/2),(h/4,h/2),(r,(1+r)/2),
                   (h/2,r),((1+h)/2,(3+h)/4),(Q(1,4),Q(3,4)))[i%6]
            if not 0<a<b<1:
                a,b = h/2,h
            if len(set(pref+(a,b,ONE)))!=7:
                continue
            data.append(profile(pref,a,b,g,mode))
    assert len(data)>85 and all(sum(col)>4 for col in zip(*data))
    return len(data),sum(r[2] for r in data)


def ranks():
    assert len(set(permutations(range(6),3)))==120
    prefixes = [(x,y,5,6) for x,y in combinations(range(5),2)]
    assert len(prefixes)==10
    reduced = []
    for pre in prefixes:
        a,b,c = sorted(set(range(7))-set(pre))
        if pre[0]>b:
            reduced.extend([pre+(c,b,a),pre+(b,c,a)])
    assert {''.join(map(str,w[:4])) for w in reduced}=={'3456','2356','2456'}
    assert {''.join(map(str,w)) for w in reduced if w[4]>w[5] or w[:2]==(3,4)}=={
        '3456210','3456120','2456310','2356410'}
    for m,n in enumerate([20,20,15,7,4,1]):
        if m<5:
            bound = lambda j:min(2,max(1,3-j))
            assert comb(5-m,2)*bound(m)+m*(5-m)*bound(m-1)==n
        caps = [Q((432 if i<m else 985)+i,1000) for i in range(5)]
        assert sum(x<=Q(7,16) for x in caps)==m
        uniform = 13>=4+2*caps[4]+17*caps[3]
        count = 0
        for i,j,_,_ in prefixes:
            if caps[j]<=Q(15,32):
                continue
            u = posterior(-caps[i]/2,caps[j],Q(1,4))
            r = posterior(-posterior(u,ONE,Q(1,4)),Q(13,8),Q(1,4))
            a,b,c = [x for k,x in enumerate(caps) if k not in (i,j)]
            count += 1+(b>r)
        assert (1 if uniform else count)==n


CPP = r"""
#include <iostream>
#define main archived_driver
#include "n7/DIRECTORY/verify.cpp"
#undef main
int main() {
  int tag;
  while(std::cin>>tag) {
    Box p;
    for(R &x:p)std::cin>>x.l>>x.h;
    if(tag==0) {
      R l=p[0],k=p[1],v=p[2],t=p[3];
      R a=1-(1-l)*(1-k),b=1-(1-a)*(1-v);
      for(bool desc:{false,true}){
        R u=tied_score(l,k,a,b,v,t,desc);
        std::cout<<u.l<<" "<<u.h<<" ";
      }
      std::cout<<TIE(p)<<"\n";
    } else if(tag==1) {
      std::cout<<TRAILER(p)<<"\n";
    }
    PROBABILITY
  }
}
"""


def run(source,queries):
    sdk = []
    if sys.platform=='darwin':
        sdk = ['-isystem',subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()+'/usr/include/c++/v1']
    with tempfile.TemporaryDirectory() as tmp:
        prog = str(Path(tmp)/'probe')
        comp = subprocess.run(['clang++',*sdk,'-std=c++17','-I',str(ROOT),'-ftrapv','-O1','-x','c++','-','-o',prog],
                              text=True,capture_output=True,input=source)
        if comp.returncode:
            raise RuntimeError(next((s for s in comp.stderr.splitlines() if 'error:' in s),'compiler'))
        lines = ''.join(' '.join(map(str,q))+'\n' for q in queries)
        answers = subprocess.run([prog],text=True,capture_output=True,input=lines,check=True).stdout.splitlines()
    assert len(answers)==len(queries)
    return [list(map(int,x.split())) for x in answers]


def val(v,g,suffix,lead):
    return value(suffix,(((1+v*g)/2,(1-v*g)/2),lead,()),g)/g


def probes():
    rng = Random(70515)
    totals = [0,0,0,0]
    for mode,name in enumerate(DIRECTORIES):
        code = CPP.replace('DIRECTORY',name).replace('TIE',['tied_new','tie_test','tie20'][mode])
        code = code.replace('TRAILER',['trailer_new','trailer_test','trailer'][mode])
        code = code.replace('PROBABILITY','else std::cout<<probabilities(p,tag)<<"\\n";' if mode==2 else '')
        inputs,outputs = [],[]
        def send(tag,*p):
            inputs.append((tag,*(v for u in p for v in (S*u//1,-(-S*u//1)))))
        for i in range(95):
            g = Q(rng.randrange(1,13),32)
            t = g*g
            l = Q(rng.randrange([36,32,28][mode],60),64)
            k = Q(rng.randrange(1,64),64)
            v = Q(rng.randrange(1,64),64)
            if mode==2 and i<12:
                g = Q(1,64)
                t = g*g
                l,k,v = Q(7,16)+Q(i,2048),Q(1,64),Q(1,64)
            a = l+(1-l)*k
            b = a+(1-a)*v
            A,B,E = (a,ONE,b),(b,ONE,a),(ONE,b,a)
            U = (val(l,g,B,0)-val(l,g,A,0))/(b-a)
            W = (val(l,g,E,0)-val(l,g,A,0))/(1-a)
            exact_prices(mode,l,k,a,b,g,U,W)
            send(0,l,k,v,t)
            outputs.append((U,W))
            if mode==2 and i<12:
                assert posterior(-posterior(-l,a,t),ONE,t)>b or posterior(-posterior(-l,ONE,t),b,t)>a or posterior(-posterior(-l,b,t),ONE,t)>a
            # Trailer with h in the certified range.
            h = l
            send(1,h,k,k+(1-k)*v,t)
            outputs.append(None)
            if mode==2:
                for which,m in ((2,Q(rng.randrange(15,49),64)),(3,Q(rng.randrange(33),64))):
                    C = Q(rng.randrange(26,29),16)
                    mass_test(m,C,t,which)
                    send(which,m,C,t,Q(0))
                    outputs.append(None)
        for q,want,got in zip(inputs,outputs,run(code,inputs)):
            if want is not None:
                u,w = want
                assert got[0]<=S*u<=got[1] and got[2]<=S*w<=got[3]
                totals[0]+=1
            if got[-1]:
                totals[min(q[0]+1,3)]+=1
    assert totals[1]>200 and totals[2]>200 and totals[3]>120
    return totals


def exact_prices(mode,l,k,a,b,g,U,W):
    t = g*g
    lh = max(Q(0),(Q(23,20) if mode==2 else Q(11,10))*(1-k)/k-1)
    a1,b1,e1 = (a,ONE,b),(b,ONE,a),(ONE,b,a)
    u = (val(l,g,b1,-2)-val(l,g,a1,-2))/(b-a)
    w = (val(l,g,e1,-2)-val(l,g,a1,-2))/(1-a)
    md = coefficients(l)
    discount = lambda q:max(Q(0),1-q*lh*max(0,2*a-b)**2/(8*a*(1-a)))
    if mode==0:
        p = max(a,Q(15,16))
        M = (1-p)*(1+min(8*(p-Q(15,16)),4*(p-l)))
        d = max(0,Q(11,4)-4*l)
        rate = min(1,(1-d)*(1+8*d/9)*16*l/(9*(1+d)))
        tie = rate*min(1-a,Q(5,16))*discount(Q(19,20))
        G = Q(0)
    elif mode==1:
        M = min(Q(1,7),5*(1-a)/2,5*max(Q(0),Q(4,5)-l)/2)
        r0 = r1 = max(Q(0),Q(7,4)-2*l)
        for _ in range(2):
            r1 = r0+t*l*r1*(Q(7,4)+r1)
        r1 = min(Q(3,4),r1)
        rate = min(1,4*l*(1-r1)/(Q(7,4)-r1))
        tie = rate*min(1-a,Q(3,8),l-Q(1,4))*discount(Q(9,10))
        G = (1-l)/64 if l<=Q(5,8) else Q(0)
    else:
        M = md[0]*(1-l) if l<Q(13,16) else Q(0)
        rate = min(1,15*l/4-Q(109,100))
        L = min(1-a,Q(7,16),l-Q(1,8))
        D = discount(Q(4,5))
        v = L*L/(4*a*b)
        tie = rate*(1-7*t/16)*L*min(D,max(D-v,2*v))
        G = md[1]*(1-l)
        assert l<=Q(9,16) or U+lh*W>0
    assert U>0 and U+lh*W+G>tie/8
    assert u+lh*w>G+M*discount(Q(9,10) if mode==2 else ONE)/8


def coefficients(l):
    return next((Q(m,400),Q(d,200)) for end,m,d in
                [(17,72,9),(18,72,8),(19,88,7),(20,100,4),(21,125,3),(22,160,1),(32,160,0)]
                if 32*l<=end)


def mass_test(m,C,t,which):
    P = lambda a,b:(b+a)*(2+t*a*(b-a))/(4*b)
    H = posterior(m,ONE,t)
    D = posterior(-m,ONE,t)
    h,J = posterior(-H,C,t),posterior(D,C,t)
    left = P(m,ONE)*P(-H,C)
    if which==2:
        assert P(-m,ONE)*P(D,C)*max(0,1-J) <= coefficients(h)[0]*left*(1-h)
    else:
        assert P(-m,ONE)*P(-D,C)<=min(1,15*h/4-Q(109,100))*left


SMALL = r"""
#include <iostream>
#define main archived_driver
#include "n7/suffix_close/small.cpp"
#undef main
int main() {
  I j,h,r,l,c,t;
  while(std::cin>>j>>h>>r>>l>>c>>t){
    I x=min(S/2,l);
    I b=basis(r,h,t)+extra(r,r,h,h,l,c,c,t,t);
    I u=j?upper3(l,r,S,t,c,c,h,l,l):upper3(x,x,S,t,c,c,h,r,l);
    std::cout<<b<<" "<<u<<"\n";
  }
}
"""


def small_points():
    queries, values = [], []
    for j,m,n in product((0,1),range(3),range(4)):
        h,r,l = (Q(63,64),Q(15+m,32),Q(n+1,32)) if j else (Q(63,64),Q(60+m,64),Q(3+n,8))
        C = Q(26+n%3,16)
        g = Q(1+m,8)
        queries.append((j,*(int(w*S) for w in (h,r,l,C,g*g))))
        x = min(Q(1,2),l)
        suffix = (l,r,ONE,C,h,l,l) if j else (x,x,ONE,C,h,r,l)
        def score(seq,stopped):
            # ADO truncated after five, or unrestricted seven observations.
            def go(row,left):
                if not left:
                    return max(row[0])
                if stopped and abs(row[1])>7-len(seq)+len(left):
                    return max(row[0])
                return sum(go(u,left[1:]) for u in children(row,left[0],g))
            return 4*C*(go(((Q(1,2),Q(1,2)),0,()),seq)-Q(1,2))/g-C*C
        values.append((score((r,h,ONE,C,l),True),score(suffix,False)))
    for (L,U),(lower,upper) in zip(values,run(SMALL,queries)):
        assert lower<=S*L and upper>=S*U
    return len(values)


def receipts(path, jobs):
    expected = {
        'suffix_below': ['trailer 112305 nodes 56153 leaves depth 25',
                         'tied 30203271 nodes 15101636 leaves depth 33'],
        'suffix_ordered': ['trailer 313871 nodes 155881 leaves depth 38',
                           'tied 80958675 nodes 40479338 leaves depth 39'],
        'suffix_close': ['large sixth ability 171 boxes depth ', 'small sixth ability 1 boxes depth ',
                         'suffix check 2 leaves 2895 depth ', 'suffix check 3 leaves 439 depth ',
                         'suffix check 0 leaves 225910 depth ', 'suffix check 1 leaves 53932936 depth ']
    }
    for job in jobs:
        folder = path/(job+'--run')
        info = json.loads((folder/'result.json').read_text())
        log = (folder/'replay.log').read_bytes()
        driver = 'n7/'+job+'/run.sh'
        assert info['job']==job+'/run' and info['command']=='sh '+driver
        assert info['source_sha256']==SRC and info['exit_code']==0
        assert info['result'] in ('PASS','PANELS','EXECUTED')
        assert info['driver_sha256']==sha256((ROOT/driver).read_bytes()).hexdigest()
        assert info['log_sha256']==sha256(log).hexdigest() and b'[FAIL]' not in log
        lines = [line for line in log.decode().splitlines() if line.startswith('[PASS]')]
        assert lines==info['evidence'] and len(lines)==1+len(expected[job])
        for want in expected[job]:
            assert sum(s.startswith('[PASS] '+want) for s in lines)==1
    return sum(len(expected[j]) for j in jobs)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source',action='store_true')
    parser.add_argument('--replay',type=Path)
    parser.add_argument('--jobs',choices=DIRECTORIES,nargs='+',default=DIRECTORIES)
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError('enable assertions')
    algebra()
    ranks()
    n,e = examples()
    report = [f'{symbolic} identities plus endpoints, ranks, {n} exact profiles incl. {e} copying equalities']
    if args.source:
        a,b,c,d = probes()
        report.append(f'{a} pairs of secants, {b} tied, {c} trailer, {d} mass, {small_points()} cap probes')
    if args.replay:
        count = receipts(args.replay,args.jobs)
        report.append(f'{count} proof rows across {len(args.jobs)} replays')
    print('[PASS] ratio suffixes',', '.join(report))


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        loc = traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL] ratio suffixes',type(exc).__name__,loc.name,loc.lineno,str(exc)[:110])
        raise SystemExit(1)
