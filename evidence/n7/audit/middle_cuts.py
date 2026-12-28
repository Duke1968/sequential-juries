"""Independent checks for middle_below and middle_close. No interval sweep."""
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
from sympy.polys import ring,ZZ
from math import comb,prod,factorial

ROOT=Path(__file__).resolve().parents[2]
SHA='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
Qr=Q
HALF=Q(1,2)
S=1<<24
NAMES=('middle_below','middle_close')


def bernstein(p,top):
    # Power to Bernstein after x=(a+b q)/d; scale each axis by n! d^n.
    data={k:int(c) for k,c in p.items()}
    shape=[]
    for axis,(a,b,d) in enumerate(((0,1,2),(1,1,2),(0,top.numerator,top.denominator))):
        n=max(k[axis] for k in data)
        shape.append(n+1)
        M=[[sum(comb(i,j)*comb(k,j)*a**(i-j)*b**j*(factorial(n)//comb(n,j))
                for j in range(min(i,k)+1))*d**(n-i) for k in range(n+1)] for i in range(n+1)]
        out=Counter()
        for idx,coef in data.items():
            for k,s in enumerate(M[idx[axis]]):
                out[idx[:axis]+(k,)+idx[axis+1:]]+=coef*s
        data=out
    assert min(data.values())>=0 and len(data)==prod(shape)
    return len(data),sum(x==0 for x in data.values())


def polynomials():
    F,v,w,t=ring('v,w,t',ZZ)
    one=F.one
    def pair(u,a,b):
        D=2+t*u*(a-u)
        h=a+u
        pos=2*D**2+t*h*(b*D-h)
        neg=2*D**2-t*h*(b*D+h)
        support=(h*(b*D+h)*pos,16*D**2)
        n=h*((b*D+h)**3*neg+(b*D-h)**3*pos)
        m=n.exquo(4*b)
        assert m==h*D*(b*b*D**4+(3-2*t*b*b)*h*h*D**2-2*t*h**4)
        return support,(m,4*a*pos*neg)
    def combine(left,right,sgn):
        a,b=left
        c,d=right
        return a*d+sgn*b*c,b*d
    margins=[]
    moments=[]
    for u in (v,-v):
        old,m0=pair(u,one,w)
        new,m1=pair(u,w,one)
        n,d=combine(old,new,-1)
        margins.append(((1-w*w)*d-8*n).exquo(t*(1-w)))
        moments.append(combine(m1,m0,-1))
    n,d=combine(*moments,1)
    margins.append((320*n-(1-w*w)*(20-23*t)*d).exquo(1-w))
    results=[]
    for top in (Q(1,3),Q(64,169)):
        row=[bernstein(p,top) for p in margins]
        assert [k for k,_ in row]==[240,240,9504]
        results.append(row)
    return results


def eq(x,y):
    assert sp.cancel(x-y)==0


def identities():
    a,b,c,d,x,t,C,y=sp.symbols('a b c d x t C y')
    D=lambda s,h:2+t*s*(h-s)
    P=lambda s,h:(h+s)*D(s,h)/(4*h)
    K=lambda s,h:(h+s)/D(s,h)
    eq((K(a,c)-K(a,d))/(c-d),2*(1-t*a*a)/(D(a,c)*D(a,d)))
    eq((K(a,c)-K(b,c))/(a-b),(2-t*(c*c-c*(a+b)-a*b))/(D(a,c)*D(b,c)))
    eq((P(a,c)-P(a,d))/(c-d),-a*(2-t*(c*d+a*a))/(4*c*d))
    eq((P(a,c)-P(b,c))/(a-b),(2+t*(c*c-a*a-a*b-b*b))/(4*c))
    W=lambda s:(C+s)*D(s,C)
    H=lambda s:W(s)*(c-K(s,C))
    L=2+t*(C*C-a*a-a*b-b*b)
    eq((H(-b)-H(-a))/(b-a),2*C-a-b-c*L)
    eq((H(a)-H(b))/(b-a),2*C+a+b-c*L)
    eq((W(-a)-W(-b))/(b-a),L)
    eq((W(a)-W(b))/(a-b),L)
    eq(sp.diff(P(a,c)*(x*K(a,c)+y),a,2),(x-3*t*a*y)/(2*c))
    U=2*(1-t*x)**2/D(-x,1)
    eq(P(-x,1)*(1-K(-x,1))**2/4,(1-x)*(1+x)**2*U/32)
    eq(4*x+1-2*x-3*x*x-(1-y)*(1-x)*(1+x)**2,(1-x)*(x*(1-x)+y*(1+x)**2))
    eq(d-K(a,d),(d-a)*(1+t*d*a)/D(a,d))
    eq(9-16*(1-x)*(4*x-1),(8*x-5)**2)
    return 'secants, hinges, support, slope'


def constants():
    t=Q(379,1000)
    assert Q(64,169)<t
    assert Q(1,2)*(1+t*Q(9,16))/(1-t*Q(9,16))<1
    assert 2/(2-t*Q(3,4))**2*(1+t/4)/(1-t/4)<1
    assert 2*t/(1-t)-t<1 and 2*t/(1-t/2)<1
    assert (2+t*(1-3*Q(7,16)**2))/4<Q(55,100)
    assert Q(9,64)<Q(45,100)*Q(7,16)
    assert Q(1,8)>Q(3,16)*Q(9,16)
    for u,slope,rate,weight,power in [(t,446,455,476,1500),(Q(1,10),485,930,Q(605,2),1740)]:
        assert (2-u*Q(7,64))/(2+u/4)**2>Q(slope,1000)
        assert 4*Q(slope,1000)/(1+u)-Q(5,6)>Q(rate,1000)
        assert (1+u)**2/4<=Q(weight,1000)
        assert (2000+Q(rate,1000)*weight)/(1000+weight)>Q(power,1000)
    assert 2*Q(7,4)-3-Q(4,7)+3*Q(4,7)**2/(4*Q(7,4)**2)>0
    assert (1-Q(3,4)**2/3)/2>HALF/(2-Q(3,4)*Q(7,4)/3)
    return 'support and derivative constants'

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


def active_kernel(name,end):
    # Recover the computed lower margin without changing any bound.
    body=kernel(name,end).replace('bool prove(Box p){','I margin(Box p){')
    body=body.replace('return true;','return 0;').replace(').l>0;',').l;')
    assert 'return false;' not in body and 'I margin(' in body
    return body+"""
int main(){
 Box b;
 while(scanf("%lld%lld",&b[0].l,&b[0].h)==2){
   for(int i=1;i<6;i++)if(scanf("%lld%lld",&b[i].l,&b[i].h)!=2)return 1;
   auto [v,w,y,t,C,c]=b;
   Path d=path(v,w,y,t*sq(y),true);
   printf("%lld %lld %lld %lld %lld %lld %lld %lld %lld\\n",margin(b),d.a.l,d.a.h,d.b.l,d.b.h,d.s.l,d.s.h,d.d.l,d.d.h);
 }
}
"""


def active(name,end):
    unit=name.endswith("unit.cpp")
    close=name.startswith("middle_close")
    Cmin=Q(13,8) if close else (Q(7,4) if unit else Q(31,16))
    Cmax=Q(7,4) if close else Q(2)
    one=Q(1)
    cases=[]
    useful=0
    for C in (Cmin,Cmax):
        for M in (Q(1,8),Q(9999,10000)/C):
            t=M*M
            K=lambda v,h:(h+v)/(2+t*v*(h-v))
            P=lambda v,h:(h+v)*(2+t*v*(h-v))/(4*h)
            for y,v in product((one,) if unit else (Q(5,8),one),(Q(1,1024),Q(1,4),Q(7,16))):
                x=2*y*v
                r=K(x/2,y)
                for z in (r,(r+y)/2,y*(1-Q(1,1<<26))):
                    aA=K(r,z)
                    aB=K(K(-x/2,y),z)
                    a=K(-r,z)
                    rn=K(x/2,z)
                    b=K(-rn,y)
                    p=P(x/2,y)*P(-r,z)
                    q=P(x/2,z)*P(-rn,y)
                    delta=1-z/y
                    truth=[a,b,(b-a)/delta,(p-q)/delta]
                    i,k=K(-aA,C),K(-aB,C)
                    for c in (i,k,(1+k)/2,Q(999,1000),one):
                        if c>1 or c<max(i,Q(3,8) if close else (Q(7,16) if unit else HALF)):continue
                        if y<1 and c!=1 and c<=k:continue
                        d=one if y<1 and c<1 else min(c*Q(9,10),Q(17,20))
                        e=d*Q(3,4)
                        point=v,z/y,y,t,C,c
                        suffix=C,c,d,e
                        old=(x,y,z)+suffix
                        new=(x,z,y)+suffix
                        actual=4*C*(score(new,M)-score(old,M))/delta
                        assert actual>0
                        useful+=int(2*C-a-b-c*(2+t*(C*C-a*a-a*b-b*b))<0)
                        cases.append((encoded(point,point,S),actual,truth))
    rows=probe([r[0] for r in cases],active_kernel(name,end))
    for (_,actual,truth),row in zip(cases,rows):
        assert row[0]<=S*actual
        for lo,hi,x in zip(row[1::2],row[2::2],truth):assert lo<=S*x<=hi
    if close:assert useful
    return len(rows),useful


def lower_active():
    return active('middle_below/active.cpp',121)


def lower_unit():
    return active('middle_below/unit.cpp',141)


def close_unit():
    return active('middle_close/unit.cpp',154)

def copying(name):
    close=name=='middle_close'
    src=kernel(name+'/copy.cpp',124)
    src=src.replace('bool prove(Box a,Box b){','void inspect(Box a,Box b){')
    src=src.replace('if(m(U,c,s,false)>=D)return true;','')
    src=src.replace('return rival<bound;','printf("%lld %lld\\n",rival,bound);')
    assert 'inspect(' in src and 'return true' not in src
    src+="""
int main(){
 Box a,b;
 while(scanf("%lld%lld",&a[0],&b[0])==2){
   for(int i=1;i<7;i++)if(scanf("%lld%lld",&a[i],&b[i])!=2)return 1;
   inspect(a,b);
 }
}
"""
    Cmin,Cmax=(Q(13,8),Q(7,4)) if close else (Q(7,4),Q(2))
    tiny=Q(1,1<<22)
    one=Q(1)
    cases=[]
    for C in (Cmin,Cmax):
        for M in (Q(1,10),Q(999,1000)/C):
            K=lambda v,h:(h+v)/(2+M*M*v*(h-v)) if v<h else v
            for x,y in ((Q(5,6),one),(one,HALF),(one,HALF+tiny),(one,Q(1,3)),(Q(3,4),Q(5,8)),(Q(1,4),Q(7,8))):
                u=K(x/2,y)
                for z in (u,u-tiny):
                    for b in ((one,) if max(x,y)<one else (K(-u,C),Q(31,32))):
                        if b>1:continue
                        h,l=Q(3,4)*b,Q(1,4)*b
                        point=x,y,z,b,h,C,M*M
                        a,i,r,q,o=sorted((x,y,z,b,h))
                        assert o==1
                        new=r,q,o,C,i,a,l
                        gain=lambda seq:4*C*score(seq,M)-C*C
                        top=max(gain((x,y,z,C)+p) for p in permutations((b,h,l)))
                        comp=gain(new)
                        assert top<comp
                        cases.append((encoded(point,point,S),top,comp))
    rows=probe([s for s,_,_ in cases],src)
    for (_,old,new),(hi,lo) in zip(cases,rows):
        assert hi>=S*old and lo<=S*new
    return len(rows)


def copies():
    return tuple(copying(n) for n in NAMES)



def digest(p):
    with p.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def source(path):
    files=['core/exact.py','topfive/coefficients.py','middle_below/active.cpp',
           'midseven/README.md','splitseven/stronger.md','agreeseven/README.md',
           'early_two/README.md','moment/README.md','suffix/README.md','small_open/README.md']
    for name in NAMES:
        files.extend(f'{name}/{fn}' for fn in ('README.md','copy.md','unit.md','copy.cpp','unit.cpp','signs.py','run.sh','check.py'))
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
    assert '[PASS] probability and moment coefficients [240, 240, 9504]' in lines
    copy=[]
    subs=[]
    for line in lines:
        if 'copying case' in line:
            copy.append(tuple(map(int,re.findall(r'\d+',line))))
        if 'unit subdomain' in line:
            subs.append(tuple(map(int,re.findall(r'\d+',line))))
    assert [p[:2] for p in copy]==[(1,0),(3,0),(0,1),(3,1)]
    for a,b in zip(copy[::2],copy[1::2]):
        assert 0<a[2]<b[2] and a[3]<=b[3]
    if name=='middle_below':
        assert [p[2:] for p in copy]==[(185669,35),(255115,35),(85739,36),(121011,36)]
        assert '[PASS] active 1371163 leaves depth 41' in lines
        assert '[PASS] unit second 3273936 leaves depth 41' in lines
        assert len(lines)==10
    else:
        assert [p[2:] for p in copy[1::2]]==[(4098940,52),(1827725,51)]
        assert [p[:2] for p in subs]==[(2,0),(2,1),(1,0),(1,1),(0,0),(0,1)]
        assert all(a[2]<b[2] and a[3]<=b[3] for a,b in zip(subs,subs[1:]))
        assert subs[-1][2:]==(22357669,41)
        assert '[PASS] unit second 22357669 leaves depth 41' in lines
        assert len(lines)==16
    return len(lines)

if __name__=='__main__':
    stage='assertions enabled'
    try:
        if not __debug__:raise RuntimeError
        for f in (identities,constants,polynomials,copies,lower_active,lower_unit,close_unit):
            stage=f.__name__
            print('[PASS]',stage,f(),flush=True)
        if len(sys.argv)>1:
            path=Path(sys.argv[1])
            stage='baseline sources'
            print('[PASS]',stage,source(path),flush=True)
            for name in sys.argv[2:] or NAMES:
                if name=='--archive-only':continue
                stage='full01/'+name
                print('[PASS]',stage,replay(path,name),flush=True)
    except Exception as exc:
        import traceback
        print('[FAIL]',stage,type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
