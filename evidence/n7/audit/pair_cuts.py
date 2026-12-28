"""Independent algebra and point/box probes of both active opening exchanges.

    .venv/bin/python3 -B n7/audit/pair_cuts.py --source
    # With a completed central run, append --replay tmp/n7/independent_audit/full01
"""
import argparse
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from random import Random
import subprocess
import tempfile

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
SRC = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
S = 1 << 22
checks = 0


def zero(expr):
    global checks
    assert sp.cancel(expr) == 0
    checks += 1


def nonneg(expr, *box):
    """Homogenize each coordinate separately to the nonnegative orthant."""
    global checks
    n, d = sp.cancel(expr).as_numer_denom()
    if d.subs({x:a for x,a,_ in box}) < 0:
        n,d = -n,-d
    for f in (n, d):
        for x, a, b in box:
            f = sp.cancel(f.subs(x, (a+b*x)/(1+x)) * (1+x)**sp.degree(f, x))
        assert min(sp.Poly(f, *(x for x, a, b in box)).coeffs()) >= 0
    checks += 1


def algebra():
    Q = sp.Rational
    x, t, v, b, m, y = sp.symbols('x t v b m y')
    D = lambda u, h: 2+t*u*(h-u)
    P = lambda u, h: (h+u)*D(u,h)/(4*h)
    K = lambda u, h: (h+u)/D(u,h)
    U, V = K(x/2, 1), K(Q(1,2), x)
    B, f = K(-x/2, 1), K(-Q(1,2), x)
    p, q = P(x/2, 1), P(Q(1,2), x)
    H = 8-t*(1+x*x)
    a = 2*(1+x+x*x)/((1+x)*H)
    zero(q-p-(1-x*x)*H/(32*x))
    zero(q*V-p*U-(q-p)*a)
    zero((1-q)*(B-f)-(q-p)*2*(2*x-1)*(24-t*(2+7*x+2*x*x))/((1+x)*H*(8-t*x*(2+x))))
    zero(p*U**2+(q-p)*a**2-q*V**2-(q-p)*(U-a)*(V-a))
    box = ((x,Q(1,2),1),(t,0,Q(64,169)))
    nonneg((U-V)/(1-x), *box)
    for u, sign in ((U,1), (V,1), (B,-1), (f,1), (a,1)):
        nonneg(sign*sp.diff(u, x), *box)
        nonneg((-1 if u in (U,V) else 1)*sp.diff(u, t), *box)
    for T, A, bound in ((Q(16,49),Q(49,120),Q('.41')), (Q(64,169),Q('.415'),Q('.40'))):
        end = {x:1,t:T}
        assert f.subs(end)<Q(7,24)==a.subs({x:Q(1,2),t:0}) and a.subs(end)<=A
        assert B.subs({x:Q(1,2),t:T})<bound
    W, k = 4*b*P(v,b), K(v,b)
    L = K(-v,b)
    zero(W*k-(v+b)**2)
    zero(W*sp.diff(k,v)**2-k*(1-t*(b-2*v)*k)**2)
    zero(sp.diff(W*(m*k+y),v,2)-2*m+6*t*v*y)
    zero((W*(m*k+y)-v*sp.diff(W*(m*k+y),v))/(4*b)
         -m*(b*b-v*v)/(4*b)-y*(1+t*v**3/b)/2)
    # Jump of the outer confirmation value when c starts copying.
    zero(m-sp.diff(P(v,b)*(m*k+y),v).subs(v,b)+(1-t*b*b)*y/(2*b))
    zero(k+L-4*b*(1-t*v*v)/(4*(1-t*v*v)-t*t*v*v*(b*b-v*v)))
    zero(P(v,b)*k+P(-v,b)*L-(b*b+v*v)/(2*b))
    moment = P(v,b)*k*k+P(-v,b)*L*L
    zero(moment-v*v-(b*b-v*v)*(1-t*v*v)**2/((2-t*v*v)**2-t*t*v*v*b*b))
    # Normalize b=1 with t replaced by t*b^2.
    weak = ((v,0,1),(t,0,Q(19,50)))
    for sg in (-1,1):
        h = sg*sp.diff(K(sg*v,1), v)
        nonneg(h-(Q('.405') if sg>0 else Q('.31')), *weak)
        nonneg((Q('.69') if sg>0 else 1)-h, *weak)
        nonneg(h-(Q(5,12) if sg>0 else Q(1,3)), (v,0,1), (t,0,Q(1,3)))
    nonneg(P(v,1)-2*v*sp.diff(P(v,1),v), *weak)
    nonneg(v-K(v,1)+K(-v,1), *weak)
    nonneg((1-v)/4+P(-v,1)*sp.diff(K(-v,1),v), *weak)
    nonneg(1-v*P(v,1)/K(v,1), *weak)
    nonneg((1+t)/2-sp.diff(K(v,1),v), *weak)
    ratio = P(v,1)*(1-K(v,1))**2/(P(-v,1)*(1-K(-v,1))**2)
    zero(ratio-(1-v)/(1+v)*D(-v,1)/D(v,1)*((1+t*v)/(1-t*v))**2)
    nonneg(1-ratio, *weak)
    l = K(-v,1)
    mg = v/2+P(-v,1)*(l+(y-l)**2/(4*y))
    slope = Q(1,2)-(1-v)*(1+l/y)/4-(2+t*(1-3*v*v))*(y-l*l/y)/16
    zero(sp.diff(mg,v)-slope)
    nonneg(-sp.diff(slope,y,2)*y**3, *weak)
    nonneg((slope.subs(y,1)-3*v/8), *weak)
    # Weighted confirmation, scaled to e=d=1 for the largest log derivative.
    term = P(v,1)*(1-K(v,1))**2
    logder = 1/(1+v)-2/(1-v)+2*t/(1+t*v)-t*(1-2*v)/D(v,1)
    zero(sp.diff(term,v)-term*logder)
    nonneg(-logder,*weak)
    nonneg(-logder-Q('1.7'),(v,Q(3,8),1),weak[1])
    nonneg(1-2*l-Q('.62')*v,*weak)
    nonneg(8-(2+t*(1-3*v*v))*(1+v)**2, *weak)


def constants():
    r = F
    for close in (False,True):
        cutoff = r(3,8) if close else r(35,192)
        gap = r(3,16) if close else r(1,8)
        tmax = r('.38') if close else r(1,3)
        low, high = (r('.66'),r('.53')) if close else (r('.79'),r('.60'))
        assert (2-gap-cutoff/2)**2/4 > low and (2-gap-cutoff/2)**3/8 > high
        for w in (cutoff,r(7,8)):
            assert (2-gap-w/2)**2/4>r(5,8)*(gap/w+r(1,2))
        for w in (0,cutoff):
            assert low*w*w+high*(cutoff**2-w*w)>r(5,8)*w*(gap+w/2)
        for t in (0,tmax):
            ell = (1+t)**2*r(1,4)
            assert (1+ell+ell**2)/4<=r('.33')+r('.37' if close else '.35')*t
            assert 1+ell+ell**2<=r(21,16)+r('1.1' if close else '1.27')*t
            a = r('.66')+r('2.65' if close else '2.5')*t
            b = r('.39')*(1-r('1.32')*t) if close else r(21,64)*(1-r('1.5')*t)
            g = r('.18' if close else '.084')*t
            base = r('.09') if close else r(1,9)
            s = r('.75' if close else '.80')
            assert 2-s-a*(gap+r(7,16))-g>0
            lam = r('.477' if close else '.48')
            for z,u in ((1,r(1,2)),(r(1,2),lam*r(19,24)),(1,lam*r(31,24))):
                assert base+(s*z+(2-s)*u-a*(gap+u/2)**2-b-g*u)/(2*z)>r('.43' if close else '.57')
        c,u = (r(13,8),r('.592')) if close else (r(7,4),r('.71'))
        assert 1/(c-u)+(c+2*u)/(2*c*c-u*(c+u)) < r('1.7')
        lipschitz = r('1.24' if close else '1.23')
        assert 1+(2+tmax/4)**2*((1+tmax)/2)**2/4<lipschitz**2
        assert (lipschitz*(r('.25') if close else r('.33')*r('.56')))**2 < r('.097' if close else '.052')
    assert (r(1,2)+r(9,8)*r(16,49))*(r(1,2)-r('.387')*r(16,49))<r('.33')
    assert r(9,32)*(2-r(9,16)*r(15,8))<r('.266')

def frozen():
    """Optional frozen-suffix theorem, in units a7/2, covered separately."""
    x,t = sp.symbols('x t')
    q = sp.Rational
    box = ((x,0,q(1,2)),(t,0,q(16,49)))
    p = (2+x)*(8+t*x*(2-x))/32
    U = 2*(2+x)/(8+t*x*(2-x))
    B = 2*(2-x)/(8-t*x*(2+x))
    a = (q(1,2)-p*U)/(1-p)
    nonneg((U-q(1,2))/x,*box)
    nonneg(a,*box)
    nonneg(B-a,*box)
    box = ((x,q(1,2),1),box[1])
    H = 8-t*(1+x*x)
    a = 2*(1+x+x*x)/((1+x)*H)
    V = 2*(1+2*x)/(8+t*(2*x-1))
    f = 2*(2*x-1)/(8-t*(2*x+1))
    R = (2*x-1)*(8-t*(2*x+1))/((1-x*x)*H)
    nonneg(V-3*a/2,*box)
    nonneg(3*B/2-a,*box)
    nonneg(R*(B**2-f**2)-6*B*(a-B),*box)
    W = (2-x)*(2-t*x*(2+x))
    k = (2-x)/(2-t*x*(2+x))
    I = x-x*x+x**3/4
    nonneg(sp.diff(W*(1-k)-I,x),(x,0,q('.81')),(t,0,q(1,4)))
    assert 3*(I.subs(x,q(2,3))-I.subs(x,q(1,2)))+4*(I.subs(x,q('.81'))-I.subs(x,q(2,3)))>0
    ell = (1+t)**2/4
    nonneg(q(21,32)-q('.62')*t-(1-q('1.18')*t)**2*(1+ell+ell**2)/2,(t,0,q(1,4)))
    assert q('.77')*q(85,64)+(q('1.2')*q(3,8)*q('.56'))**2<q(85,64)
    assert q('.54')*q(12,5)+q(15,64)*q(9,20)>q(85,64)


# Values conditional on a ballot count and signed posterior. This recursion has
# no hard-coded sign rules for continuation or dissent at votes five and six.
def vote(v, h, t, sign):
    u = sign*v
    if abs(v) >= h:
        return (F(1),v) if u >= 0 else (F(0),F(0))
    d = 2+t*u*(h-u)
    return (h+u)*d/(4*h), sign*(h+u)/d


def fav(seq, v, lead, t):
    if abs(lead)>len(seq):
        return v if lead>0 else -v
    total = F(0)
    for sign in (-1,1):
        p,u = vote(v,seq[0],t,sign)
        if p:
            total += p*fav(seq[1:],u,lead+sign,t)
    return total


def mixed(v, z, C, c, d, e, t, split):
    """Enumerate the verifier's permitted paths including copies."""
    gain = lambda h,u: max(0,h-u)**2/(4*h)
    score = F(0)
    for j in (-1,1):
        p,u = vote(v,z,t,j)
        u = abs(u)
        score += p*u*u
        for s in (-1,1):
            if not split and s==j==1:
                continue
            q,k = vote(u,C,t,s)
            k = abs(k)
            w = 4*C*p*q
            score += w*gain(c,k)
            h = (-1 if s>0 else 0) if split else (0 if s>0 else j)
            for sign in ([h] if h else [-1,1]):
                p5,v5 = vote(k,c,t,sign)
                v5 = abs(v5)
                p6,v6 = vote(v5,d,t,1 if h else -1)
                score += w*p5*(gain(d,v5)+p6*gain(e,abs(v6)))
    direct = 2*C*fav((z,C,c,d,e),v,0 if split else 2,t)-C*C
    assert score == direct
    return score


def examples():
    rng = Random(7465)
    records = []
    for i in range(120):
        close = bool(i%2)
        C = F(rng.randrange(26,29) if close else rng.randrange(28,33),16)
        t = F(rng.randrange(1,17),16*C*C)
        x = F(rng.randrange(9,16),16)
        Y = F(rng.randrange(7,17),16) if i%4<2 else F(1)
        p,U = vote(Y*x/2,Y,t,1)
        q,V = vote(Y/2,x*Y,t,1)
        z = F(1) if i%4<2 else V if i%8<4 else F(rng.randrange(12,17),16)
        f = abs(vote(Y/2,x*Y,t,-1)[1])
        b = abs(vote(x*Y/2,Y,t,-1)[1])
        a = (q*V-p*U)/(q-p)
        cut = abs(vote(vote(f,z,t,1)[1],C,t,-1)[1])
        c = cut if i%5==0 else F(rng.randrange(6,17),16)
        d = F(rng.randrange(2,17),16)
        e = F(rng.randrange(1,int(d*16)),16)
        old = fav((Y,x*Y,z,C,c,d,e),F(0),0,t)
        if c<d and c<=cut:
            c,d,e = sorted((c,d,e),reverse=True)
        new = fav((x*Y,Y,z,C,c,d,e),F(0),0,t)
        assert new>old
        A = mixed(a,z,C,c,d,e,t,False)
        E = mixed(b,z,C,c,d,e,t,True)
        curve, lam = (F('.215'),F('.37')) if close else (F('.28'),F('.42'))
        assert curve*(V-a)*(U-a)+lam*(1-q)/(q-p)*(b*b-f*f)+E-A>0
        if close:
            records.append((int(z==1),x,Y if z==1 else z,t,C,c,d))
    return records


WRAPPER = r"""
#include <iostream>
#define main archived_driver
#include "n7/pair_close/verify.cpp"
#undef main
int main(){
  int id;
  while(std::cin >> id) {
    if (id==1) {
      I a,b,c,d,e,f;
      std::cin>>a>>b>>c>>d>>e>>f;
      R x(a,b),y(c,d),t(e,f);
      for(R u:{mag(x,y,t,1),mag(x,y,t,-1),prob(x,y,t,1),prob(x,y,t,-1),gain(y,x)})
        std::cout<<u.l<<" "<<u.h<<" ";
      std::cout<<"\n";
    } else if(id==2){
      I n,end,m,x,y;
      Value v;
      std::cin>>n>>end>>m;
      v.net=R(n,n);
      for(int i=0;i<m;i++){
        std::cin>>x>>y;
        v.pts[v.size++]={x,y};
      }
      std::cout<<v.ok(end)<<"\n";
    } else {
      std::cin>>unit;
      Box p;
      for(R &u:p)std::cin>>u.l>>u.h;
      std::cout<<test(p)<<"\n";
    }
  }
}
"""


def vertex(n, end, events):
    """Check the roots of each derivative in the open segment directly."""
    if n<=0:
        return False
    pts = sorted({0,end,*[x for x,y in events if 0<x<end]})
    def h(u):
        return sum(y*max(0,u-x)**2 for x,y in events)-4*S*n*u
    for l,r in zip(pts,pts[1:]):
        if h(r)>=0:
            return False
        a = sum(y for x,y in events if x<=l)
        if a:
            u = F(2*S*n+sum(x*y for x,y in events if x<=l),a)
            if l<u<r and h(u)>=0:
                return False
    return True


def source(records):
    rng = Random(7241)
    inputs, targets = [], []
    for i in range(150):
        a,b = sorted(rng.choices(range(17), k=2))
        c,d = sorted(rng.choices(range(1,17), k=2))
        if i%3==0:
            b=d
            a=c
        elif i%3==1:
            a=b=c
        t,T = sorted(rng.choices(range(25), k=2))
        inputs.append((1,a*S//16,b*S//16,c*S//16,d*S//16,t*S//64,T*S//64))
        values = []
        for x,y,g in product((a,b),(c,d),(t,T)):
            x,y,g = F(x,16),F(y,16),F(g,64)
            p,r = vote(x,y,g,1)
            q,s = vote(x,y,g,-1)
            values.append((r,abs(s),p,q,max(0,y-x)**2/(4*y)))
        targets.append(values)
    # Linear, upward, downward and repeated breakpoints. The second test
    # has vertex at 3S/4 with H=0 and strictly negative endpoint values.
    tests = [(1,S,[]),(3,S,[(0,20),(S//2,-36)])]
    tests.extend((rng.randrange(0,16), rng.randrange(1,S+1),
                  [(rng.randrange(17)*S//16, rng.randrange(-120,121))
                   for _ in range(10)]) for i in range(900))
    for n,end,events in tests:
        inputs.append((2,n,end,len(events),*(v for xy in events for v in xy)))
        targets.append(vertex(n,end,events))
    for flag,*point in records:
        inputs.append((3,flag,*(v for x in point for v in (x*S//1,-(-x*S//1)))))
    with tempfile.TemporaryDirectory() as tmp:
        prog = str(Path(tmp)/'local')
        import sys
        sdk = []
        if sys.platform=="darwin":
            root = subprocess.check_output(["xcrun","--show-sdk-path"],text=True).strip()
            sdk = ["-isystem",root+"/usr/include/c++/v1"]
        proc = subprocess.run(['clang++',*sdk,'-std=c++17','-O1','-ftrapv','-I',str(ROOT),
                               '-x','c++','-','-o',prog],input=WRAPPER,text=True,capture_output=True)
        if proc.returncode:
            raise RuntimeError(next((x for x in proc.stderr.splitlines() if 'error:' in x),'compiler error'))
        query = ''.join(' '.join(map(str,row))+'\n' for row in inputs)
        answers = subprocess.run([prog],text=True,input=query,capture_output=True,check=True).stdout.splitlines()
    assert len(inputs)==len(answers)
    for line,target in zip(answers,targets):
        nums = list(map(int,line.split()))
        if isinstance(target,bool):
            assert nums==[int(target)]
        else:
            assert len(nums)==10
            for row in target:
                assert all(nums[2*j]<=u*S<=nums[2*j+1] for j,u in enumerate(row))
    acc = sum(map(int,answers[len(targets):]))
    assert acc==len(records)
    return f'{len(targets)-len(tests)} interval probes, {len(tests)} quadratics, {acc} mixed boxes'


def receipts(path, jobs):
    expected = {
        'open_pair': ['forward curvature > 33/25 169 boxes depth 18',
                      'reverse curvature > 1 23 boxes depth 7',
                      'z=1 net gap 554 boxes depth 15', 'Y=1 net gap 2486 boxes depth 21'],
        'pair_close': ['unit=0 leaves 551410 depth 28','unit=1 leaves 46883547 depth 37',
                       'forward curvature > 6/5 204 boxes depth ','reverse curvature > 49/50 223 boxes depth ',
                       'signed slope deficit < .023, 34 boxes depth ','pair-close endpoints and 256 small-opening rectangles']
    }
    total = 0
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
        assert lines==info['evidence'] and len(lines)==7
        for want in expected[job]:
            assert sum(s.startswith('[PASS] '+want) for s in lines)==1
        total += len(expected[job])
    return f'{total} proof rows, {len(jobs)} replay(s)'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source',action='store_true')
    parser.add_argument('--replay',type=Path)
    parser.add_argument('--open-only',action='store_true')
    args = parser.parse_args()
    if not __debug__:
        raise RuntimeError('enable assertions')
    algebra()
    constants()
    frozen()
    records = examples()
    results = [f'{checks} identities/sign checks plus rational endpoints, 120 stopped comparisons, 240 sign tables']
    if args.source:
        results.append(source(records))
    if args.replay:
        results.append(receipts(args.replay,['open_pair'] if args.open_only else ['open_pair','pair_close']))
    print('[PASS] pair cuts',', '.join(results))


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        loc = traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL] pair cuts',type(exc).__name__,loc.name,loc.lineno,str(exc)[:110])
        raise SystemExit(1)
