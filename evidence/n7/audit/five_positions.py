"""Independent checks for five-list position, decreasing opener and third/fourth exchanges. No interval sweep."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import permutations,product
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
import sympy as sp

ROOT=Path(__file__).resolve().parents[2]
SHA='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
Qr=Q
HALF=Q(1,2)
NAMES=('five_positions','five_inc','five_third')
S=1<<24


def eq(a,b):assert sp.cancel(a-b)==0


def ranks():
    words=[''.join(p) for p in permutations('23456')]
    f=[s for s in words if s[3]=='6']
    g=[s for s in words if s[2]=='6' and s[0]<max(s[1],s[3])]
    assert len(words)==120 and len(f)==24 and len(g)==16
    assert sum(s[0]>s[1] for s in f)==12
    j=[s for s in g if s[3]>max(s[:2]) and s[4]>min(s[:2])]
    assert j=='23645 23654 24653 32645 32654 42653'.split()
    assert all(s[:2]+s[3]+s[2]+s[4] in f for s in j)
    return len(g),len(f),len(j)


def opening():
    X,T,x,y,h,A=sp.symbols('X T x y h A')
    D=lambda u,h:2+T*u*(h-u)
    K=lambda u,h:(h+u)/D(u,h)
    p=lambda u,h:(h+u)*D(u,h)/(4*h)
    V,U,b,f=K(HALF,X),K(X/2,1),K(-X/2,1),K(-HALF,X)
    P,B=p(X/2,1),p(HALF,X)
    E,F,G=8-T*(1+X*X),8-T*X*(2+X),8-T*(2*X+1)
    delta=(1-X*X)*E/(32*X)
    a=2*(X*X+X+1)/((1+X)*E)
    eq(B-P,delta)
    eq((B*V-P*U)/delta,a)
    eq((1-B)/delta,(2*X-1)*G/((1-X*X)*E))
    eq((U-V)/(1-X),2*(8-T*(2*X*X+X+2))/((8+T*(2*X-X*X))*(8+T*(2*X-1))))
    eq((b-f)/(1-X),2*(24-T*(2*X*X+7*X+2))/(F*G))
    eq((a-b)*(1+X)*E*F/2,(8-5*T)*(2*X*X-1)+T*(1-X)*(2*X**3+4*X**2-4*X-3))
    eq(45*(24-11*T)*(8-2*T)-3*(8-5*T)*(8-3*T)*(45+13*T),3*T*(8+487*T-195*T*T))
    assert all(Q(7,40)*(3-t/4)*(1+13*t/45)>HALF for t in (Q(0),Q(1)))
    assert Q(34)/Q(15,4)**3<Q(13,20)


def algebra():
    t,v,w,h,z,q,e=sp.symbols('t v w h z q e')
    D=lambda v,h:2+t*v*(h-v)
    K=lambda v,h:(h+v)/D(v,h)
    p=lambda v,h:(h+v)*D(v,h)/(4*h)
    M=lambda v,h:v+(h*h-v)*(1-t*v)**2/((2-t*v)**2-t*t*v*h*h)
    A=v*v
    rw,r=K(v,w),K(v,1)
    sw,s=K(-v,w),K(-v,1)
    eq(K(q,h)-rw,((1-rw*t*q)*(h-w)+(1-rw*t*(w-v-q))*(q-v))/D(q,h))
    eq(4*w*(p(q,h)-p(v,w)),(2+t*(w*w-A-v*q-q*q))*(q-v)+q*(t*w-(2-t*q*q)/h)*(h-w))
    eq(p(v,w)*rw**2+p(-v,w)*sw**2,M(A,w))
    eq((v-rw+sw)*D(v,w)*D(-v,w),t*v*(w*w-A)*(2-t*A))
    eq(rw+sw,w*(1+t*t*A*(w*w-A)/(D(v,w)*D(-v,w))))
    beta=(12-4*t+t*t)/16
    u=t*z
    k=t*(1-z)/(1-u)
    eq(sp.diff(M(z,1),z).subs(z,0),beta)
    eq(sp.diff(M(z,1),z),1-(1-u)*(1+k)/(4-k*u)+k*(1-u)*(k-u)/(4-k*u)**2)
    eq(sp.diff(M(z,1),z,2),2*t*(k**3+16-8*k+4*u*(1-k))/(4-k*u)**3)
    d,b=D(-v,1),2-t*(1+2*v-A)
    g=e-s
    H=(1+A)/2+p(-v,1)*g*g/(2*e)
    eq(sp.diff(H,v)/v,1+g/(e*v)*((1-v)*b/(4*d)-(2+t*(1-3*A))*g/8))
    eq(sp.diff(H,v,2),1-g*(1-3*t*v*(e+s)/2)/(2*e)+(1-v)*b*b/(4*d**3*e))
    Dw=D(v,w)*D(-v,w)
    a=(1-t*A)**2/(D(v,1)*d)
    loss=(p(v,1)*(w-r)**2+p(-v,1)*(w-s)**2)/w
    eq((loss-M(A,w)+A)*w/(1-w),a*(1+w+w*w-A+w*(w*w-A)*t*t*A*(1+w)/Dw)-w+A)
    B=(1+w*w)*(2-t*A)+2*w*(1-t*A)+(1+w)*v*(2-t*(A+w))-2*A
    eq((p(-v,1)*(w+s)**2/w-p(-v,w)*(1+sw)**2)/(1-w),
       (1-t*A)**2*B/(4*w*d*D(-v,w)))
    L=(D(v,w)*D(v,1))**2
    J=(1-w)*(1-t*A)**2
    j=1+w
    B=8+t*(5*v*(j-v)-2*w*w-w-2)+t*t*(A*((v-j)**2+w)-v*w*j)
    C=16+t*(8*j*v-12*A-2*w*w-2)+t*t*(A*(2*A-3*j*v+w*w+4*w+1)-v*w*j)
    eq(L*((1+rw)*D(r,w)-(w+r)*D(rw,1)),2*J*B)
    eq(16*w*L*(p(v,1)*p(r,w)-p(v,w)*p(rw,1)),J*(2*j+t*v*(w-v)*(1-v))*C)
    assert (1+Q(30,117))*(HALF+Q(1,128))<Q(16,25) and 36*36>64*19
    assert Q(3,2)+Q(3,5)**2*Q(9,2)+3*Q(5,8)**2<5
    assert Q(7,8)**2/4-Q(17,16)**2/8>Q(1,256)

@lru_cache(maxsize=None)
def score(seq,M,v=Q(0),lead=None,unstopped=False):
    """State likelihoods under the two states, score measured by (rho-1/2)/M."""
    initial=3 if lead is not None else 0
    def go(p,q,i,j):
        if not unstopped and i==4:return p
        if not unstopped and j==4:return q
        n=i+j-initial
        if n==len(seq):return max(p,q)
        d=seq[n]*M
        bias=(p-q)/(p+q)
        if abs(bias)>=d:return go(p,q,i+(bias>=0),j+(bias<0))
        avg=(1+bias/d)/2
        shift=(d*d-bias*bias)/(4*d)
        a=p*(avg+shift)
        b=q*(avg-shift)
        return go(a,b,i+1,j)+go(p-a,q-b,i,j+1)
    m=lead or 0
    value=go((1+v*M)/2,(1-v*M)/2,(initial+m)//2,(initial-m)//2)
    return (value-HALF)/M


def probe(lines,src):
    with TemporaryDirectory() as d:
        exe=Path(d)/'probe'
        cc=[os.environ.get('CXX','c++'),'-std=c++17','-I.','-O1','-ftrapv']
        if shutil.which('xcrun'):
            sdk=subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
            cc+=['-isystem',sdk+'/usr/include/c++/v1']
        cc+=['-x','c++','-','-o',str(exe)]
        run=subprocess.run(cc,input=src,cwd=ROOT,capture_output=True,text=True)
        if run.returncode:
            for line in run.stderr.splitlines():
                if 'error:' in line:print(line)
            raise RuntimeError
        ans=subprocess.check_output([str(exe)],input='\n'.join(lines)+'\n',text=True).splitlines()
    assert len(lines)==len(ans)
    return [tuple(map(int,line.split())) for line in ans]


def encoded(vals,other,S=1<<26):
    return ' '.join(f'{min(a,b)*S//1} {-(-max(a,b)*S//1)}' for a,b in zip(vals,other))





def witnesses(prefix,M):
    """Return posterior magnitudes and favorite vote leads on all possible sign paths."""
    v=prefix[0]/2
    paths=[(Q(1),v,1)]
    for h in prefix[1:]:
        live=[]
        for p,v,m in paths:
            if v>=h:live.append((p,v,m+1))
            else:
                for i in (1,-1):
                    den=2+M*M*i*v*(h-i*v)
                    live.append((p*(h+i*v)*den/(4*h),(h+i*v)/den,1+i*m))
        paths=live
    assert sum(p for p,v,m in paths)==1
    return paths


def kernel(name,end):
    """Compile just the named C++ functions, with the repository-relative includes resolved."""
    path=Path('n7')/name
    result=subprocess.run(['sed','-n',f'1,{end}p',str(path)],cwd=ROOT,check=True,text=True,capture_output=True)
    return re.sub(r'#include "([^"]+)"',lambda m:f'#include "{path.parent}/{m[1]}"',result.stdout)


def direct():
    a=Counter()
    one=Q(1)
    for M in (Q(1,1000),Q(2,3),Q(99,100)):
        for x in (Q(1,8),Q(4,5)):
            for y in (x/3,x/2,3*x/4,Q(9,10)):
                for _,v,_ in witnesses((x,y),M):
                    for z in (v,v/2,Q(1,4),Q(3,5)):
                        for e in (Q(1,8),Q(3,4)):
                            s=score((x,y,z,one,e),M)
                            if y<x:
                                assert s<score((y,x,z,one,e),M)
                                a['inc']+=1
                            if max(x,y)<Q(15,16):
                                w=Q(15,16)
                                end=max(min(x,y),e)
                                assert score((x,y,w,one,end),M)>score((x,y,one,w,end),M)
                                a['third']+=1
                            w=e
                            last=score((x,y,z,w,one),M)
                            if y<=x/2:
                                assert score((x,z,w,one,y),M)>last
                            else:
                                assert max(score((y,z,w,one,x),M),score((x,y,z,one,w),M))>last
                            a['fifth']+=1
    x,y,w,e=map(Q,(240,998,999,241))
    x,y,w,e=(v/1000 for v in (x,y,w,e))
    M=Q(1,100)
    v=witnesses((x,y),M)[0][1]
    # With agreement on the first two, the only possible stop is agreement on both next votes.
    def conditional(i,j):
        ret=score((i,j,e),M,v,unstopped=True)
        for p,u,m in witnesses_after(v,i,j,M):
            if m==4:ret-=p*max(0,e-u)**2/(4*e)
        return ret
    assert conditional(w,one)<conditional(one,w)
    assert score((x,y,w,one,e),M)>score((x,y,one,w,e),M)
    return dict(a)


def witnesses_after(v,i,j,M):
    # Artificial first vote with magnitude v leaves the posterior needed here.
    for p,u,m in witnesses((2*v,i,j),M):
        yield p,u,m+1


def compile_rows(path,last,fields,body,points,scale=S):
    inp=f'R b[{len(fields)}]; while(scanf("%lld%lld",&b[0].l,&b[0].h)==2){{'
    for i,c in enumerate(fields):
        if i: inp+=f'if(scanf("%lld%lld",&b[{i}].l,&b[{i}].h)!=2)return 1;'
        inp+=f'R {c}=b[{i}];'
    src=kernel(path,last)+'\n#include <cstdio>\nint main(){'+inp+body+'}return 0;}'
    return probe([encoded(row,row,scale) for row in points],src)


def position():
    one=Q(1)
    old=[]
    upp=[]
    for M,x in product((Q(1,8),Q(5,6),Q(997,1000)),(Q(1,32),HALF,Q(57,64),Q(61,64))):
        (_,U,_),(_,b,_)=witnesses((x,one),M)
        for z in (b,(b+U)/2,U,Q(7,10),Q(49,50),x):
            if z<b:continue
            if z<=U or z<=Q(7,10):
                old.append((x,z,M*M,Q(z<=U)))
            if z>=U:
                u=x/z if x<=z else (x-z)/(1-z)
                upp.append((u,z,M*M,Q(x>z)))
            v,w=sorted((x,z))
            for e in (Q(1,3),Q(17,19)):
                for free in (False,True):
                    assert score((v,w,one,b,e),M,unstopped=free)>score((x,one,z,b,e),M,unstopped=free)
    a=compile_rows('five_positions/second.cpp',43,'xzth',
                   'printf("%d\\n",rotation({x,z,t},h.l>0));',old)
    b=compile_rows('five_positions/transport.cpp',132,'uzth',
                   'printf("%d\\n",pass({u,z,t},h.l>0));',upp,1<<26)
    assert all(i==1 for i, in a+b)
    return len(a),len(b)


def terminal():
    one=Q(1)
    points=[]
    for M,v in product((Q(1,8),Q(5,6),Q(31,32)),(Q(0),Q(1,4),HALF,Q(11,16),Q(7,8))):
        (_,r,_),(_,s,_)=witnesses((2*v,one),M)
        for w in (Q(1,8),Q(31,32),v,r,s,s+Q(1,S),r-Q(1,S)):
            if Q(1,8)<=w<1:points.append((v,w,M*M,M))
    a=compile_rows('five_positions/fifth.cpp',97,'vwtM',
                   'printf("%lld %lld\\n",bound(v,w,t,true),bound(v,w,t,false));',points)
    for (v,w,_,M),row in zip(points,a):
        for j,lo in zip((3,1),row):
            true=(score((one,w),M,v,j)-score((w,one),M,v,j))/(1-w)
            assert true*S>=lo
    return 2*len(a)

def third():
    points=[]
    one=Q(1)
    for M,v in product((Q(1,16),Q(15,16)),(Q(1,8),Q(1,4),Q(3,8),Q(9,16))):
        (_,r,_),(_,s,_)=witnesses((2*v,one),M)
        for w in (s,r,r-Q(1,S),Q(15,16)):
            if w<=v*4/3:continue
            for e in (Q(1,16),HALF,Q(15,16),witnesses((2*v,w,one),M)[0][1]):
                points.append((v,w,M*M,e,M))
    rows=compile_rows('five_third/verify.cpp',112,'vwteM',
        'Score c=sweep(v,w,t); R a=c.diff(e); R L(e.l/2,e.h);'
        'printf("%lld %lld %d %d\\n",a.l,a.h,quick(v,w,t,L),'
        'c.positive(L.l,L.h,c.endpoint(L.l),c.endpoint(L.h),4));',points)
    good=[0,0]
    for (v,w,_,e,M),(l,h,q,g) in zip(points,rows):
        for f in (e,e/2,e*3/4):
            value=4*(score((w,one,f),M,v,unstopped=True)-score((one,w,f),M,v,unstopped=True))/(1-w)
            if e==f: assert l<=value*S<=h
            if q or g: assert value>0
        good[0]+=q
        good[1]+=g
    assert all(good)
    return len(rows),good


def inc():
    v,t,e=sp.symbols('v t e')
    H=v*0
    points=[]
    derivatives=[]
    for i in (-1,1):
        d=2+t*i*v*(1-i*v)
        r=(1+i*v)/d
        H+=(1+i*v)*d/4*(r+sp.symbols('u' if i>0 else 'l')*(e-r)**2/(2*e))
    for order in (1,2):
        f=sp.diff(H,v,order)/(v if order==1 else 1)
        derivatives.append(f)
    for M,b in product((Q(1,32),Q(31,32)),(Q(1,S),Q(1,4),HALF,Q(3,4))):
        (_,r,_),(_,s,_)=witnesses((2*b,Q(1)),M)
        for E in (s,HALF,r,Q(15,16),Q(1,64)):points.append((b,M*M,E,r,s))
    rows=compile_rows('five_inc/verify.cpp',48,'vteaf',
        'I j=(v.l-1)/(S/64); Estimates k=values(R(j*S/64,(j+1)*S/64),t,e);printf("%lld %lld %lld %lld\\n",k.low,k.high,k.phi,k.curve);',points)
    for (b,T,E,r,s),(lo,hi,phi,curve) in zip(points,rows):
        for test in (lambda x:x<E,lambda x:x<=E):
            f,g=[fn.xreplace(dict(zip(sp.symbols('v t e u l'),map(sp.Rational,(b,T,E,int(test(r)),int(test(s))))))) for fn in derivatives]
            assert lo<=f*S<=phi<=hi and lo<=curve<=g*S<=hi
    return len(rows)


def slope():
    t,y=sp.symbols('t y')
    b=(12-4*t+t*t)/16
    d=2-t*y*(1+y)
    s=(1-y)/d
    c=(1-y)*(2+t*(y*y-2*y-1))/(4*d)
    p=(2+t*(1-3*y*y))/4
    F=1+2*(HALF-s)/y*(c-p*(HALF-s)/2)
    h=1-t
    poly=(9*(1-y)**2*(1+3*y+y*y)+y*(1-y)*(19+29*y+12*y*y)*h+
          (3+3*y+4*y*y+7*y**3+3*y**4)*h*h+y*(1+y)**2*h**3)
    eq(16*d*d*(F-b-HALF+3*y/8),t*y*poly)
    f=(4+y-3*y*y)/8-b*(1-y)*(1+t*y)
    eq(f-f.subs(y,Q(1,3)),(y-Q(1,3))*(-3*y/8+b*(1-2*t/3+t*y)))



def digest(p):
    with p.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def source(path):
    files=['five/verify.py','core/exact.py','five_slope/README.md','five_slope/check.py',
           'five_pair/README.md','five_pair/verify.py','five_positions/fifth.cpp',
           'five_positions/second.cpp','five_positions/transport.cpp','five_positions/fifth.md',
           'five_positions/transport.md','five_positions/endpoints.py','five_inc/verify.cpp',
           'five_third/verify.cpp']
    for name in NAMES:files.extend(f'{name}/{s}' for s in ('README.md','check.py','run.sh'))
    archive=path/'initial'/'baseline.zip'
    assert digest(archive)==SHA
    with zipfile.ZipFile(archive) as z:
        for fn in files:
            with z.open('n7/'+fn) as h:
                assert digest(ROOT/'n7'/fn)==file_digest(h,'sha256').hexdigest()
    return len(files)


def replay(path,name):
    assert name in NAMES
    job=name if '/' in name else name+'/run'
    folder=path/'full01'/job.replace('/','--')
    with (folder/'result.json').open() as f:
        rec=json.load(f)
    driver='n7/'+job+'.sh'
    assert rec['exit_code']==0 and rec['source_sha256']==SHA
    assert rec['driver_sha256']==digest(ROOT/driver) and rec['log_sha256']==digest(folder/'replay.log')
    assert rec['command']=='sh '+driver and rec['result'] in {'PASS','PANELS','EXECUTED'}
    with (folder/'replay.log').open() as f:
        lines=[]
        for line in f:
            assert '[FAIL]' not in line
            if line.startswith('[PASS]'): lines.append(line.strip())
    assert lines==rec['evidence']
    required={
        'five_positions':['fifth 258378 depth30','rotation herd1 997082 depth27',
                          'rotation herd0 279036 depth31','mode0 visits 416175 depth35',
                          'mode1 visits 545199 depth34','two-vote identity','copying equalities',
                          'exact 120-order scans'],
        'five_inc':['curvature 155 boxes depth 11','585 exact first-pair comparisons, 499'],
        'five_third':['third-fourth swap: 18171 split and 3725595 general nodes','agreement obstruction']}
    assert len(lines)==len(required[name])
    for item in required[name]:
        assert sum(item in s for s in lines)==1
    return len(lines)


if __name__=='__main__':
    stage='rank and algebra'
    try:
        if not __debug__:raise RuntimeError
        algebra()
        opening()
        slope()
        print('[PASS]',stage,ranks(),flush=True)
        if len(sys.argv)>1:
            path=Path(sys.argv[1])
            stage='baseline files'
            print('[PASS]',stage,source(path),flush=True)
            for name in sys.argv[2:] or NAMES:
                if name=='--archive-only':continue
                stage='replay '+name
                print('[PASS]',stage,replay(path,name),flush=True)
        for func in (direct,position,terminal,third,inc):
            stage=func.__name__
            print('[PASS]',stage,func(),flush=True)
    except Exception as e:
        import traceback
        print('[FAIL]',stage,type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
