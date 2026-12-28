"""Independent checks for weak openings before the strongest at slot four. No interval sweep."""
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
S=1<<26
NAMES=('weak_triple','u7x','u7xy','u3weak','u7yx')


def ranks():
    cnt=Counter()
    modes={k:set() for k in ('xy','xyH','yx','yxH','both','ww','wwH')}
    for q in range(1,5):
        for x,y,z,c,d,e in permutations(range(6)):
            if d<e:continue
            H,W=max(c,d),min(c,d)
            if x<q and y<q and z<q:
                assert q>=3 and d>=q and H==5
                assert c>=q or e>=q
                cnt['weak',q]+=1
            if q>=4: continue
            if min(x,y)<q<=max(x,y) and z<q:
                assert d>=q and (c>=q or e>=q) and max(x,y,H)==5
                cnt['one',q]+=1
            if e>=W and not(q==2 and x<q and y<q):continue
            label=None
            if x>=q and y>=q and z<q:
                assert H>=q
                label='xyH' if W>=q else 'xy'
                assert (q==3)==(W<q)
                a,b=x,y
            elif x<q and y<q and z>=q:
                assert W>=q
                label='wwH' if e>=q else 'ww'
                assert (q==2)==(e>=q)
                assert max(z,c,d)==5
                k=4*sum(z<r for r in (c,d))+2*(x<y)+(c<d)
                modes[label].add(k)
                cnt[label,q]+=1
                if q==2:
                    prefix=(*sorted((z,c,d)),6,e,max(x,y),min(x,y))
                    assert ''.join(map(str,prefix)) in '3456210 2456310 2356410'.split()
            elif y<q<=min(x,z) and H>=q:
                label='yxH' if W>=q else 'yx'
                a,b=x,z
            elif q==2 and x>y>=q and z>=q:
                assert H>=q>W
                label='both'
                a,b=x,z
            if label and not label.startswith('ww'):
                assert max(a,b,H)==5
                k=4*sum(H<r for r in (a,b))+2*(a>b)+(c<d)
                modes[label].add(k)
                cnt[label,q]+=1
    assert [cnt['yx',i]+cnt['yxH',i] for i in (3,2,1)]==[36,48,40]
    assert [cnt['ww',3],cnt['wwH',2],cnt['both',2]]==[36,24,24]
    assert all(m==set(range(12)) for m in modes.values())
    return sorted(cnt.items())


def eq(a,b):assert sp.cancel(a-b)==0


def symbols():
    x,y,z,u,v,w,t,X,k,s=sp.symbols('x y z u v w t X k s')
    m=lambda h:(12-4*t*h*h+t*t*h**4)/16
    T=t*X
    H=lambda h:h*h-X
    D=lambda h:4*(1-T)-t*t*X*H(h)
    M=lambda h:X+H(h)*(1-T)**2/D(h)
    eq(M(v)-M(y),4*(v*v-y*y)*(1-T)**3/(D(v)*D(y)))
    eq(m(w)+t*(w*w-z*z)/4-m(z),t*t*(w**4-z**4)/16)
    eq(D(s)-4*(1-T)**2,t*X*(4-t*s*s-3*t*X))
    p=(s+x)*(2+t*x*(s-x))/(4*s)
    l=(s+x)/(2+t*x*(s-x))
    eq(sp.diff(p*l*l,s)*4*s*s*(2+t*x*(s-x))**2/(s+x)**2,4*s-2*x+t*x*(s*s-4*s*x+x*x))
    eq(s*s-4*s*x+x*x+2*s*s,(s-x)*(3*s-x))
    a=t*(s*s-k*k)/(1-t*k*k)
    b=4-a*t*k*k
    J=(M(s)-X).subs(X,k*k)
    eq(sp.diff(J,s),8*s*(1-t*k*k)/b**2)
    eq(sp.diff(J,k),2*k*(1-t*k*k)*(a*(a-t*k*k)/b**2-(1+a)/b))
    eq(sp.diff(J,t),-2*(s*s-k*k)*k*k*(2-a)/b**2)
    j,h,f=u*u-x*x,v*v-y*y,w*w-z*z
    r=1-t*x*x/4
    A=(4*v*v+3*u*u)/16
    B=1-t*A
    Z=m(z)
    G=m(v)*j+r*h
    phi=(Z*G+B*f)/4
    g=lambda s:(t*s*s-2)/8
    partials=(-Z*x*(m(v)+t*h/4)/2,-Z*y*r/2,z*(g(z)*t*G-B)/2,
              (z*z*g(z)*G+Z*(v*v*g(v)*j-x*x*h/4)-A*f)/4,
              u*(Z*m(v)-3*t*f/16)/2,v*(Z*(r+t*g(v)*j)-t*f/4)/2,w*B/2)
    for var,q in zip((x,y,z,t,u,v,w),partials):eq(sp.diff(phi,var),q)
    for var,q in zip((x,s,t),((2+t*(s*s-3*x*x))/(4*s),x*(t*(x*x+s*s)-2)/(4*s*s),x*(s*s-x*x)/(4*s))):
        eq(sp.diff(p,var),q)
    return 'moment increments, support derivatives, all 7 opening partials'


@lru_cache(maxsize=None)
def score(seq,M,v=Q(0),lead=None):
    """State likelihoods under the two states, score measured by (rho-1/2)/M."""
    initial=4 if lead is not None else 0
    def go(p,q,i,j):
        if i==4:return p
        if j==4:return q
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






KERNEL=r"""
#define U7YX_PROBE
#include "n7/u7yx/verify.cpp"
int main(){
 int path;
 while(scanf("%d",&path)==1){
    uw::Arr p;
    for(auto &q:p)if(scanf("%lld%lld",&q.l,&q.h)!=2)return 1;
    auto [x,y,z,t,c,d,e]=p;
    A a{x,y,z,1,c,d};
    uw::G w=path?uw::Engine{a,t,e}.go():ex::Tree{a,t,e}.go();
    auto out=[](R r){printf(" %lld %lld",r.l,r.h);};
    out(w.g);
    for(auto j:w.d)out(j);
    out(w.de);
    printf(" %d\n",path==0&&y.h<x.l?ex::flip(p):0);
 }
}
"""


def accuracy(a,M,tail=False):
    t=4*score(a,M)
    return t-(4*score(a[:4],M) if tail else 1)


def derivatives():
    cases=[]
    for M in (Q(1,7),Q(15,16)):
        K=lambda x,h:(h+x)/(2+M*M*x*(h-x))
        x=Q(27,32)
        y=Q(21,32)
        one=Q(1)
        sequences=[
            (0,x,y,K(x/2,y),one,Q(5,8),Q(7,8),Q(2,3)),
            (0,x,y,K(-x/2,y),one,Q(7,8),Q(1,128),Q(1,128)),
            (0,x,x/2,Q(7,8),one,Q(3,4),Q(5,8),Q(1,4)),
            (0,x,x/2+Q(1,1024),Q(7,8),one,Q(1,3),Q(5,8),Q(1,3)),
            (1,Q(31,64),HALF,Q(8,13),one,Q(33,64),HALF,Q(31,64)),
            (1,Q(1,4),Q(1,7),Q(3,4),one,Q(15,16),Q(4,5),Q(7,8))]
        for tail,*s in sequences:
            a=tuple(s)
            args=s[:3]+[M*M]+s[4:]
            base=accuracy(a,M,tail)
            for i in range(7):
                for sign in (-1,1):
                    h=sign*Q(1,1<<19)
                    b=s[:]
                    if i!=3:b[i]+=h
                    if b[0]>2*b[1]:continue
                    N=M+h if i==3 else M
                    args2=b[:3]+[N*N]+b[4:]
                    sec=(accuracy(tuple(b),N,tail)-base)/(args2[i]-args[i])
                    cases.append((f'{tail} '+encoded(args,args2),base,sec,i,a,M))
    rows=probe([case[0] for case in cases],KERNEL)
    flips=0
    for row,(_,value,diff,i,a,M) in zip(rows,cases):
        assert row[0]<=S*value<=row[1]
        assert row[2*i+2]<=S*diff<=row[2*i+3]
        if row[-1]:
            flips+=1
            assert score((a[1],a[0])+a[2:],M)>score(a,M)
    assert flips>0
    return len(rows),flips


def comparisons():
    one=Q(1)
    counts=Counter()
    for M in (Q(1,5),Q(19,20)):
        s=Q(29,32)
        for high in (False,True):
            for a,b,h in permutations((Q(57,100),Q(8,13),s)):
                for lo,hi in ((Q(7,16),HALF),(Q(35,128),Q(18,64))):
                    e=Q(33,64) if high else Q(3,16)
                    for c,d in ((h,Q(17,32)),(Q(17,32),h)):
                        # Two weak openers. Include common-boundary points separately below.
                        for x,y in ((lo,hi),(hi,lo)):
                            rival=(*sorted((a,c,d)),one)+((e,hi,lo) if high else (hi,lo,e))
                            assert score(rival,M)>score((x,y,a,one,c,d,e),M)
                            counts['ww']+=1
                W=Q(17,32) if high else Q(13,32)
                e=Q(1,3)
                for c,d in ((h,W),(W,h)):
                    for why in ('xy','yx','both'):
                        if why=='both' and high:continue
                        if why=='xy':
                            x,y=a,b
                            z=HALF
                            p1=(z,min(x,y),max(x,y),one,h,W)
                            p2=(*sorted((x,y,h)),one,*((W,z) if high else (z,W)))
                        else:
                            x,z=a,b
                            y=HALF if why=='yx' else Q(17,32)
                            p1=(y,min(x,z),max(x,z),one,h,W)
                            p2=(*sorted((x,z,h)),one,*((W,y) if high else (y,W)))
                        old=x,y,z,one,c,d,e
                        rival=max(score(p1,M),score(p2,M))
                        if why!='xy':rival=max(rival,score((y,x)+old[2:],M))
                        assert rival>score(old,M)
                        counts[why]+=1
        for y,x in permutations((Q(31,64),HALF)):
            for c,d in permutations((Q(513,1024),Q(33,64))):
                for e in (Q(31,64),Q(1025,2048)):
                    z=Q(8,13)
                    rival=(*sorted((z,c,d)),one)+((e,max(x,y),min(x,y)) if e>HALF else (max(x,y),min(x,y),e))
                    assert score(rival,M)>score((x,y,z,one,c,d,e),M)
                    counts['face']+=1
    return dict(counts)

def panels():
    src="""
#define N7_TOP_COMPONENTS_ONLY
#include "n7/seven_twohigh/top.cpp"
int main(){
 B b;
 while(scanf("%lld%lld",&b[0].l,&b[0].h)==2){
    for(int i=1;i<7;i++)if(scanf("%lld%lld",&b[i].l,&b[i].h)!=2)return 1;
    printf("%d\\n",lowfour::compare(b));
 }
}
"""
    points=[]
    one=Q(1)
    L,H,T,B=Q(7,16),Q(9,16),Q(8,13),Q(17,32)
    rows=[(L,HALF,Q(3,8),*tail) for tail in
          [(T,H,Q(1,4)),(H,T,Q(1,4)),(Q(31,64),T,H),(T,H,B),(H,T,B)]]
    for x,c,d,e in ((T,H,B,Q(1,4)),(B,T,H,Q(1,4)),(B,H,T,Q(1,4)),(T,L,H,Q(33,64)),(B,L,T,H)):
        for a,b in ((x,HALF),(HALF,x)):
            rows.append((a,b,Q(3,8),c,d,e))
    for M in (Q(1,16),Q(999,1000)):
        for row in rows:
            a=sorted((*row,one))
            assert len(set(a))==7
            full=(*row[:3],one,*row[3:])
            rivals=[tuple(a[int(i)] for i in word) for word in ('3456','345621','245631','235641')]
            assert max(score(r,M) for r in rivals)>score(full,M)
            points.append(encoded((*row,M*M),(*row,M*M)))
    result=probe(points,src)
    assert all(r==(1,) for r in result)
    return len(points)



def digest(p):
    with p.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def source(path):
    files=['core/exact.py','five_last/witnesses.py','seven_twohigh/top.cpp','t4zc/verify.cpp',
           'seven_deep/verify.cpp','six_positions/bounds.cpp','early_two/verify.cpp',
           'seven_fourinc/verify.cpp','seven_fourinc/exchange.md','seven_first/high.cpp',
           'seven_first/low.cpp','six_front/verify.cpp','six_front/direct.hpp','five_positions/fifth.cpp',
           'u7yx/both.cpp','u7yx/both.md','u3weak/high.md','u7xy/high.md']
    for name in NAMES:
        files.extend(f'{name}/{fn}' for fn in ('README.md','run.sh','verify.cpp','check.py'))
        if name in NAMES[2:]:
            files.extend(f'{name}/{fn}' for fn in ('probe.cpp','high.cpp'))
    archive=path/'initial'/'baseline.zip'
    assert digest(archive)==SHA
    with zipfile.ZipFile(archive) as z:
        for fn in files:
            with z.open('n7/'+fn) as h:
                assert digest(ROOT/'n7'/fn)==file_digest(h,'sha256').hexdigest()
    return len(files)


EXTENSIONS=('u7xy:high','u3weak:high','u7yx:high','u7yx:both')
def replay(path,task):
    assert task in NAMES+EXTENSIONS
    name,_,opt=task.partition(':')
    job=name+'/run'
    folder=path/'full01'/task.replace(':','--run--') if opt else path/'full01'/(task+'--run')
    with (folder/'result.json').open() as f:
        rec=json.load(f)
    driver='n7/'+job+'.sh'
    assert rec['exit_code']==0 and rec['source_sha256']==SHA
    assert rec['driver_sha256']==digest(ROOT/driver) and rec['log_sha256']==digest(folder/'replay.log')
    assert rec['command']==('sh '+driver+' '+opt).strip() and rec['result'] in {'PASS','PANELS','EXECUTED'}
    with (folder/'replay.log').open() as f:
        lines=[]
        for line in f:
            assert '[FAIL]' not in line
            if line.startswith('[PASS]'): lines.append(line.strip())
    assert lines==rec['evidence']
    def nums(line):
        return tuple(map(int,re.findall(r'\d+',line.split('panel ')[-1])))
    if name=='weak_triple':
        rows=[nums(s) for s in lines if 'sector' in s]
        assert [r[:3] for r in rows]==[(0,5602105,41),(1,2387224,36),(2,408632,33),(3,1167425,36),(4,996408,33)]
        assert len(lines)==6 and all(0<r[3]<=r[1] for r in rows)
    elif name=='u7x':
        rows=[nums(s) for s in lines if 'panel ' in s]
        assert [r[0] for r in rows]==list(range(1,11))
        assert len(lines)==11 and sum(r[1] for r in rows)==59971733
        assert sum(r[2] for r in rows)==29800726
    elif name=='u3weak':
        rows=[nums(s) for s in lines if 'mode=' in s]
        assert sorted(r[:2] for r in rows)==list(product(range(12),range(4,8)))
        assert sum('common derivative comparison ' in s for s in lines)==1
        assert all(0<sum(row[3:6])<=row[2] and row[6]<66 for row in rows)
    else:
        rows=[nums(s) for s in lines if s.startswith('[PASS] mode')]
        assert sorted(r[0] for r in rows)==list(range(12))
        assert all(0<sum(r[2:-1])<=r[1] for r in rows)
    return len(rows)


if __name__=='__main__':
    stage='assertions enabled'
    try:
        if not __debug__:raise RuntimeError
        for f in (symbols,ranks,panels,comparisons,derivatives):
            stage=f.__name__
            result=f()
            print('[PASS]',stage,len(result) if f==ranks else result,flush=True)
        if len(sys.argv)>1:
            path=Path(sys.argv[1])
            stage='baseline sources'
            print('[PASS]',stage,source(path),flush=True)
            for name in sys.argv[2:] or NAMES+EXTENSIONS:
                if name=='--archive-only':continue
                stage='full01/'+name
                print('[PASS]',stage,replay(path,name),flush=True)
    except Exception as exc:
        import traceback
        print('[FAIL]',stage,type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
