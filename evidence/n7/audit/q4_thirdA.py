"""Independent checks for the q=4 strongest-third suffix exclusions."""
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import permutations, product
from math import floor, ceil
from pathlib import Path
from tempfile import TemporaryDirectory
import json, re, shutil, subprocess, sys, zipfile
from sympy import symbols, cancel, together

ROOT = Path(__file__).resolve().parents[2]
SHA = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
S = 1<<26


def D(v,h,t): return 2+t*v*(h-v)
def K(v,h,t): return (v+h)/D(v,h,t)
def P(v,h,t): return (v+h)*D(v,h,t)/(4*h)


def zero(x):
    assert cancel(together(x))==0


def identities():
    a,b,t,r,w,v,x,y,q,h,Z,A,B,L = symbols('a b t r w v x y q h Z A B L')
    # Informative tie, including the third observation after dissent.
    def F(d):
        return (d*d-r*r)*(1-t*r*r)**2/(4*D(r,d,t)*D(-r,d,t))
    zero((F(b)-F(a))/(b-a)-(a+b)*(1-t*r*r)**3/
         (D(r,a,t)*D(-r,a,t)*D(r,b,t)*D(-r,b,t)))
    zero((P(-r,b,t)-P(-r,a,t))/(b-a)-r*((2-t*r*r)/(a*b)-t)/4)
    for sign in [1,-1]:
        zero((K(sign*r,b,t)-K(sign*r,a,t))/(b-a)-
             2*(1-t*r*r)/(D(sign*r,a,t)*D(sign*r,b,t)))
    zero((K(r,a,t)-r)/(a-r)-(1-t*r*r)/D(r,a,t))
    zero(P(-v,w,t)*(b-K(-v,w,t))**2/(4*b)-
         (w-v)*(b*D(-v,w,t)-w+v)**2/(16*b*w*D(-v,w,t)))
    # Third-voter copy cost. The quadratic attains its largest value at p before clipping.
    zero((1-v)*(1+v-2*x)-(1-x)**2+(v-x)**2)
    zero(1-t*a*(b+v)-(1-2*t*a*b)-t*a*(b-v))
    # Direct prefix comparison.
    den = (2-t*v)**2-t*t*h*h*v
    gain = v+(h*h-v)*(1-t*v)**2/den
    k = t*(h*h-v)/(1-t*v)
    I = v*(h*h-v)*(1-t*(h*h-v)/(4-t*v*k))
    zero(4*gain-3*v-h*h+t*I)
    zero(gain.diff(v,2)-2*t*(k**3+16-8*k+4*t*v*(1-k))/(4-t*v*k)**3)
    zero(gain.diff(v).subs(v,0)-(12-4*t*h*h+t*t*h**4)/16)
    def psi(i,j,e): return (4*j*j+3*i*i+9*q*q)/16-t*e/4
    incumbent = (w*w+psi(y,1,A)-Z)/(4*w)
    for s,h,plus in [(y,w,0),(w,y,y*y-w*w)]:
        rival = (1+psi(s,h,B))/4
        eq = ((1-w)*(12*w-4-4*w*w-9*q*q)-3*(1-w)*y*y+w*plus
              +4*t*(A-w*B)+16*Z)
        zero(64*w*(rival-incumbent)-eq)
    zero(((1-w)*(12*w-4-4*w*w-9*q*q)).diff(w,2)-(24*w-32))
    # The lower-bound table uses relaxed coefficients in the higher w band.
    for W,inp,gap,factor in [
            (Q(7,8),Q(13,16),Q(1,16),Q(351,128)),
            (Q(7,8),Q(3,4),Q(1,8),Q(624,256)),
            (Q(27,32),Q(25,32),Q(1,16),Q(325,128)),
            (Q(27,32),Q(23,32),Q(1,8),Q(575,256))]:
        assert W-inp==gap and 2*inp*(W+inp)==factor
        assert 1-Q(1,4)*factor>0
    assert min(Q(3,8)*(2-Q(27,32)*T)-Q(5,16)*(2-Q(65,64)*T) for T in [0,1])>=0


def ranks():
    prefixes = set()
    representatives = set()
    for row in permutations(range(7)):
        x,y,z,w,a,c,b = row
        if z!=6 or x>3 or y<4 or w<4: continue
        prefixes.add(row[:4])
        if a>b and c>b: representatives.add(row)
    assert len(prefixes)==8 and len(representatives)==16
    assert all(p[1:] in [(4,6,5),(5,6,4)] for p in prefixes)
    # Tally reachability after four and the two signs that reach the last ballot.
    cases = {}
    for s1,s2,s3 in product([1,-1],repeat=3):
        m = 1
        for sign in [s1,s2,s3]: m=1+sign*m
        cases[s1,s2,s3]=m
        if m==4: continue
        for i,j in product([1,-1],repeat=2):
            n = 1+i*m
            assert (abs(n)==1)==(m*i<=0)
            if abs(n)==1: assert (1+j*n==0)==(j==(1 if m else -1))
    assert [k for k,v in cases.items() if v==-2]==[(1,1,-1)]
    assert {k for k,v in cases.items() if v==0}=={(-1,1,-1),(-1,-1,-1),(1,-1,1)}
    # Cartesian cover of the signs of w-27/32, w-7/8 and y-w-1/32.
    for code,dy in product(range(5),[-1,0,1]):
        w = [Q(3,4),Q(27,32),Q(55,64),Q(7,8),Q(15,16)][code]
        fixed = w>=Q(7,8) or (w>=Q(27,32) and dy<=0)
        direct = w<=Q(7,8) and (w<=Q(27,32) or dy>=0)
        assert fixed or direct


def value(seq,p,n=7):
    """Direct integration of conditional linear signal densities until a stop."""
    active = set()
    def visit(i,a,u,w):
        if i==n or a==4 or i-a==4: return max(u,w)
        h = p*seq[i]
        v = (w-u)/((u+w)*h)
        if v>=1: return visit(i+1,a,u,w)
        if v<=-1: return visit(i+1,a+1,u,w)
        active.add(i)
        b,d = (1-v)/2,h*(1-v*v)/4
        return visit(i+1,a+1,u*(b+d),w*(b-d))+visit(i+1,a,u*(1-b-d),w*(1-b+d))
    return visit(0,0,Q(1,2),Q(1,2)),active


def obstruction():
    abilities = [Q(i,14) for i in (1,2,3,4,10,12,14)]
    words = ['3564'+''.join(row) for row in permutations('012')]
    scores = {word:value([abilities[int(j)] for j in word],Q(1,2)) for word in words+['3456210']}
    main,active = scores['3564021']
    assert len(active)==7
    assert all(main-scores[w][0]>Q(34,10**9) for w in words if w!='3564021')
    assert scores['3456210'][0]-main>Q(3,1000)


def histories(x,y,w,t):
    v,m = K(x/2,y,t),K(-x/2,y,t)
    u,s,d = K(v,1,t),K(m,1,t),K(-m,1,t)
    assert m<v and d<s<u
    return v,m,u,s,d


def fixed():
    for p,x,(y,w) in product([Q('.05'),Q('.7'),Q('.999')],[Q('.16'),Q('.5')],
            [(Q(7,8),Q(27,32)),(Q('.93'),Q(7,8)),(Q('.69'),Q('.96'))]):
        t,c = p*p,Q('.48')
        v,m,u,s,d = histories(x,y,w,t)
        h,r,R = [K(-q,w,t) for q in (u,s,d)]
        assert 0<h<r<R and K(K(-v,1,t),w,t)>=Q(1,2)
        for a in [r,(r+c)/2]:
            b = (2*a+c)/3
            prefix = (x,y,1,w)
            A,active = value(prefix+(a,c,b),p)
            B = value(prefix+(b,c,a),p)[0]
            E = value(prefix+(c,b,a),p)[0]
            assert 4 in active and max(B,E)>A
            if a==r: assert E>A
            else:
                coef = max(0,6*(c-a)/(5*(a-r))-1)
                assert (B-A)/(b-a)+coef*(E-A)/(c-a)>0


PROBE = r"""
#define THIRD_DIRECT_PROBE
#include "n7/q4thirddirect/verify.cpp"
int main(){
  using namespace third_direct;
  while(scanf("%d",&chart)==1){
    B box;
    for(auto& v:box) if(scanf("%lld %lld",&v.l,&v.h)!=2)return 1;
    B contracted=box;
    bool kept=contract(contracted);
    auto [x,y,w,a,c,b,t]=box;
    R q=half(x),s(min(y.l,w.l),min(y.h,w.h)),h(max(y.l,w.l),max(y.h,w.h));
    printf("%d %lld %lld %lld %lld %lld\n",int(kept),lead(q,y,w,s,h,t),
      y.l>=w.h?insert(q,y,w,t):(-S),
      tail(q,y,1,w,a,c,b,t,true),tail(q,s,h,1,c,b,a,t,false),margin(box));
  }
}
"""


def examples():
    x,y,c = Q('.22'),Q('.94'),Q('.48')
    for p in [Q('.05'),Q('.8'),Q('.999')]:
        t = p*p
        _,_,_,u,v = histories(x,y,Q('.85'),t)
        for w in [u-Q('1e-8'),u,u+Q('1e-8'),Q(3,4),Q(27,32),Q(7,8),Q('.745')]:
            yy = Q('.68') if w==Q('.745') else Q(29,32) if w==Q(7,8) else y
            _,_,_,s,d = histories(x,yy,w,t)
            r = K(-s,w,t) if w>s else K(-d,w,t)
            assert 0<r<c
            for a in [r,(r+c)/2]:
                b = (2*a+c)/3
                assert 15*b<=7*a+8*c
                original = (x,yy,1,w,a,c,b)
                competitor = (x,min(yy,w),max(yy,w),1,c,b,a)
                A4 = value(original,p,4)[0]
                E4 = value(competitor,p,4)[0]
                A = value(original,p)[0]
                E = value(competitor,p)[0]
                if w<=Q(7,8) and a>r: assert E>A
                chart = 0 if w<=Q(3,4) else 1 if w<=Q(27,32) else 2
                args = [chart]
                for h in (x,yy,w,a,c,b,t):
                    args.extend((floor(S*h),ceil(S*h)))
                yield ' '.join(map(str,args)),(w<=Q(7,8),(E4-A4)/p,(A-A4)/p,(E-E4)/p,(E-A)/p)


def probe():
    rows = list(examples())
    assert len(rows)==42
    with TemporaryDirectory() as d:
        binary = Path(d)/'direct'
        command = ['clang++','-std=c++17','-O1','-ftrapv','-I',str(ROOT)]
        if shutil.which('xcrun'):
            sdk = subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
            command.extend(['-isystem',sdk+'/usr/include/c++/v1'])
        subprocess.run(command+['-x','c++','-','-o',str(binary)],input=PROBE,text=True,check=True)
        answer = subprocess.check_output([str(binary)],input='\n'.join(row[0] for row in rows)+'\n',text=True)
    lines = answer.splitlines()
    assert len(lines)==len(rows)
    for line,(_,expected) in zip(lines,rows):
        kept,base,ins,old,new,margin = [Q(int(a),S) for a in line.split()]
        inside,prefix,A,E,gap = expected
        if inside: assert kept>0
        assert base<=prefix and ins<=prefix and old>=A and new<=E and margin<=gap


def evidence(path):
    dirs = {'q4thirda':['bounds.md'],'q4thirddirect':['probe.cpp']}
    names = [f'n7/{name}/{base}' for name,t in dirs.items()
             for base in ['README.md','run.sh','verify.cpp','check.py']+t]
    names.extend(['n7/suffix_ordered/verify.cpp','n7/seven_deep/verify.cpp',
                  'n7/six_positions/bounds.cpp','n7/early_two/verify.cpp',
                  'n7/core/exact.py','n7/five_last/witnesses.py'])
    src = path/'initial'/'baseline.zip'
    with src.open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()==SHA
    with zipfile.ZipFile(src) as z:
        for name in names:
            with z.open(name) as s,(ROOT/name).open('rb') as f:
                assert file_digest(s,'sha256').digest()==file_digest(f,'sha256').digest(),name
    assert len(names)==16
    expected = {
        'q4thirda':{'lower-band-mass':(5644820,2822424,47),'mass':(2139274,1069651,38),
                     'trailer':(505550,251676,29),'tie':(62669404,31334716,31)},
        'q4thirddirect':{'0':(8628534,4311561,45),'1':(20669641,10334457,37),'2':(2606173,1302926,28)}}
    for name in dirs:
        folder = path/'full01'/(name+'--run')
        with (folder/'result.json').open() as f:
            rec = json.load(f)
        assert rec['command']==f'sh n7/{name}/run.sh' and rec['source_sha256']==SHA
        assert rec['exit_code']==0 and rec['result'] in ('EXECUTED','PANELS','PASS')
        actual = {}
        with (folder/'replay.log').open() as f:
            for line in f:
                assert '[FAIL]' not in line
                if ' visits ' not in line: continue
                m = re.fullmatch(r'\[PASS\] (?:q4thirda|third direct chart) (\S+) visits (\d+) leaves (\d+) depth (\d+)',line.strip())
                assert m and m[1] not in actual
                actual[m[1]] = tuple(map(int,[m[2],m[3],m[4]]))
        assert actual==expected[name]
        visits,leaves,depth = zip(*actual.values())
        print('[PASS]',name,len(actual),'panels',sum(visits),'visits',sum(leaves),'leaves',max(depth),'depth')


if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    try:
        for f in [identities,ranks,obstruction,fixed,probe]:
            f()
            print('[PASS]',f.__name__,flush=True)
        if len(sys.argv)==2:
            evidence(Path(sys.argv[1]))
    except Exception as exc:
        import traceback
        where = traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL]',type(exc).__name__,where.lineno,str(exc)[:95])
        sys.exit(1)
