"""Independent checks for ratio-dependent first/second to sixth exchanges. No interval sweep."""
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
HALF=Q(1,2)
S=1<<24
NAMES=tuple(a+b for a in ('first_d','second_d') for b in ('','_below','_close'))


def eq(a,b):assert sp.cancel(a-b)==0


def identities():
    t,C,a,d,b,c,v,w,x,X,z,m,f,g=sp.symbols("t C a d b c v w x X z m f g")
    D=lambda u,h:2+t*u*(h-u)
    K=lambda u,h:(h+u)/D(u,h)
    P=lambda u,h:(h+u)*D(u,h)/(4*h)
    W=lambda u:(C-u)*D(-u,C)
    k=K(-a,C)
    J=W(a)*(c-k)**2/(4*c)
    E=c*D(-a,C)-C+a
    Ep=1-c*t*(C+2*a)
    kp=sp.diff(k,a)
    eq(sp.diff(E,a),Ep)
    eq(J,k*E**2/(4*c))
    eq(sp.diff(J,a,2),k*(Ep+E*kp/k)**2/(2*c)+(kp+t*k*k)*E**2/(2*c*k*D(-a,C))-t*k*E)
    eq((W(a)-W(b))/(b-a),2+t*(C*C-a*a-a*b-b*b))
    eq(sp.diff(P(a,b)*K(a,b),a,2),1/(2*b))
    eq(sp.diff(K(a,b),a),HALF+(t*(3*a*a-b*b)-t*t*a*a*(b-a)**2/2)/D(a,b)**2)
    eq(sp.diff(K(a,b),b),2*(1-t*a*a)/D(a,b)**2)
    eq(sp.diff(P(a,b),b),-a*(2-t*(a*a+b*b))/(4*b*b))
    eq((P(a,d)-P(b,d))/(a-b),(2+t*(d*d-a*a-a*b-b*b))/(4*d))
    eq((K(a,d)-K(b,d))/(a-b),(2-t*(d*d-d*(a+b)-a*b))/(D(a,d)*D(b,d)))
    n=m-(1-X)*f
    eta=(X*w-z)/(1-X)
    eq((m*(1-z)**2-n*X*(1-w)**2)/(1-X),m*(1-z*w+eta*(2-z-w))+f*X*(1-w)**2)
    for i in (1,-1):
        L=i*(t*w*(1+X+eta*(z+X*w))-(w+eta)*(2+t*(1-z*z)))/4
        eq((P(i*z,1)-P(i*X*w,X))/(1-X),L)
        r=i*X*w
        eq((K(i*z,1)-K(r,X))/(1-X),
           2*(1-t*r*r)/(D(r,1)*D(r,X))-i*eta*(K(i*z,1)-K(r,1))/(i*z-r))
    # b is weight with derivative -f; prior z has derivative -g.
    gain=lambda a,z:(a-z)**2/(4*a)
    b1=b-x*f
    z1=z-x*g
    eq(-sp.diff(b1*gain(c,z1),x).subs(x,0),(c-z)/(2*c)*(f*(c-z)/2-b*g))
    r=(d-z)/(2*d)
    eq(-sp.diff(b1*gain(d-x,z1),x).subs(x,0),r*(f*(d-z)/2+b*(1-r-g)))
    # Left curvature at the extra-history corner. All retained terms are active there.
    old=0
    for j,n4 in ((1,1),(-1,1),(-1,-1)):
        u=(1+j*v)/2
        h=(Q(13,8)-n4*u)/2
        old+=(1+j*v)/2*h*(1-h)**2
    eq(sp.diff(old,v,2).subs(v,Q(3,4)),-Q(9,256))
    den=(2-t*a)**2-t*t*a*b
    H=a+(b-a)*(1-t*a)**2/den
    k=(b-a)*t/(1-t*a)
    eq(sp.diff(H,a).subs(a,0),(12-4*t*b+t*t*b*b)/16)
    eq(sp.diff(H,a,2),2*t*(k**3+16-8*k+4*t*a*(1-k))/(4-k*t*a)**3)
    eq(sp.diff(H,b),4*(1-t*a)**3/den**2)
    eq(H.subs({a:v*v,b:c*c}),sum(P(i*v,c)*K(i*v,c)**2 for i in [-1,1]))
    return 'curvature, secants, signed gain derivatives, normalized moments'


def tally():
    rows=[]
    for i,j,q in product((1,-1),repeat=3):
        # Absolute ballot signs, starting with the positive first voter.
        s=[1,i,i*j,i*j*q]
        if abs(sum(s))==4:
            assert i==j==q==1
            continue
        agree=(i==-q)
        assert agree==(abs(sum(s))==2)
        for l in (1,-1):
            fifth=s[-1]*l
            live=abs(sum(s)+fifth)<3
            assert live==(not agree or l==(j if q<0 else -1))
            if not live:continue
            for a in (1,-1):
                assert (sum(s)+fifth*(1+a)==0)==(a==-i*q)
            rows.append((i,j,q,l))
    assert len(rows)==10
    assert sum(r[2]<0 for r in rows)==6
    return len(rows)


def constants():
    t=Q(64,169)
    K=lambda v,h:(v+h)/(2+t*v*(h-v))
    U=lambda v:K(K(v,1),Q(13,8))
    assert U(Q(15,128))>Q(97,100) and U(Q(17,64))>1
    assert U((Q(15,32)-Q(3,40))/2)>Q(49,50)
    assert Q(3,2)-Q(13,8)+t*Q(9,16)<Q(1,10)
    assert 1-t*Q(3,4)>Q(7,10) and Q(13,16)**2/4<Q(1,5)
    assert 1/(2-2*t)<Q(13,16) and (1+t)/2<Q(13,16)
    assert Q(1,5)/(2-2*t)+Q(13,16)**3/4<HALF
    assert 2*(1-t)/(2+t/4)**2-Q(13,16)**4/4>0
    assert HALF+2*t/(2-2*t)**2<1 and 2/(2-3*t/4)**2<Q(7,10)
    assert 2*(1-t)>Q(7,20)*(2+2*t)
    assert Q(3,16)/(2-2*t)<Q(15,32)
    assert Q(9,4)/(2+Q(16,49)*Q(3,4))>1
    b=Q(11,16)
    s=Q(111,160)
    y=Q(3,10)
    f=lambda j:s*(1-s)*(2-Q(3,4)**(j-1)*(1+s))
    U=(1+Q(5,8)**2+Q(5,8)**4)*s*(1-s)**2
    assert U<f(3)
    assert (U+3*f(3))/4<Q(192,1000)<Q(199,1000)<b/4+b*b*s*s/4-Q(21,64)*y*y
    assert (s*(1-s)**2+f(2))/2<Q(111,1000)<Q(132,1000)<b/4-(Q(21,64)-b*b/4)*(y/s)**2
    assert Q(49,288)<Q(171,1000)
    return 'three scale bands, small second, extra path'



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



def test_source(name):
    j=NAMES.index(name)
    end=(151,184,145,131,135,27)[j]
    src=kernel(name+'/verify.cpp',end)
    if j==1:src+='#endif\n'
    src=re.sub(r'bool (?:prove|exchange|test)\(Box ([bp])\)\{',r'I margin(Box \1){',src)
    if j<3:
        src=re.sub(r'if\(total<([^\n]+?)\)return true;',r'if(total<\1)return \1-total;',src)
        src=re.sub(r'return total<([^\n]+?);',r'return \1-total;',src)
        src=src.replace('if(v.l<S/4)return false;','if(v.l<S/4)return primary.l-total;')
        src=src.replace('if(v.l<15*S/64)return false;','if(v.l<15*S/64)return primary.l-total;')
        src=src.replace('if(d.l<=0)return false;','if(d.l<=0)return primary.l-total;')
    else:src=src.replace('return target.l>a.h;','return a.h;')
    return src+r"""
int main(){
  Box b;
  while(true){
    for(auto &a:b) if(std::scanf("%lld %lld",&a.l,&a.h)!=2)return 0;
    std::printf("%lld\n",margin(b));
  }
}
"""


def direct():
    count=Counter()
    unit=Q(1)
    tiny=Q(1,1<<20)
    for j,name in enumerate(NAMES):
        lines=[]
        expected=[]
        Cset=[(Q(2),Q(123,50)),(Q(7,4),Q(2)),(Q(13,8),Q(7,4))][j%3]
        Y=[HALF if j==0 else Q(3,10),HALF,Q(15,32)][j%3]
        C0=[Q(9,16),Q(7,16),Q(3,8)][j%3]
        for C in Cset:
            for p in (Q(1,12),Q(999,1000)/C):
                for y in (Y,Q(17,32),Q(3,4)):
                    if j<3:
                        for x,d,c in [(Q(1,64),Q(1,30),Q(49,50)),
                                      (Q(1,2)-tiny,Q(1,2),Q(9,10)),
                                      (y-tiny,min(Q(9,10),2*y-tiny),1-tiny),
                                      (tiny,2*tiny,C0),
                                      (Q(9,20),Q(79,100),1-tiny)]:
                            if not (x<y and x<d<c and d<2*y):continue
                            cvals=[c]
                            for prob,k,m in witnesses((x,y,unit,C),p):
                                if max(C0,d)<k<1 and abs(m)<4:
                                    cvals.append(k)
                            for c in cvals:
                                e=d*Q(7,8)
                                old=(x,y,unit,C,c,d,e)
                                new=(d,y,unit,C,c,x,e)
                                r=4*C*(score(new,p)-score(old,p))/(d*(d-x))
                                assert r>0
                                coords=(x/d,y,c,d/c,p*p,C)
                                lines.append(encoded(coords,coords,S))
                                expected.append(r*S)
                                count['e>x']+=e>x
                                count['k=c']+=c!=cvals[0]
                    else:
                        for x in (y-tiny,y/5):
                            D=Q(15,16)
                            for c in [C0,Q(2,3),D-tiny]+[k for prob,k,m in witnesses((x,y,unit,C),p)
                                                      if C0<k<D and abs(m)<4]:
                                e=c*Q(9,10)
                                order=lambda l:(x,y+l,unit,C,c,D-l,e)
                                assert score(order(D-y),p)>score(order(Q(0)),p)
                                coords=lambda l:(x/(2*(y+l)),y+l,D-l,p*p,C,c)
                                tail=lambda l:score(order(l),p)-score(order(l)[:4],p)
                                for l in (Q(0),(D-y)/2,D-y-tiny):
                                    r=-4*C*(tail(l+tiny)-tail(l))/tiny
                                    lines.append(encoded(coords(l),coords(l+tiny),S))
                                    expected.append(r*S)
                                    count['e>d']+=e>D-l
        answers=probe(lines,test_source(name))
        for m,(row,actual) in enumerate(zip(answers,expected)):
            if not (row[0]<=actual if j<3 else row[0]>=actual):
                raise AssertionError((name,m,row[0],float(actual)))
        count[name]=len(answers)
    return dict(count)


def ranks():
    pfx=set()
    survivors=set()
    for x,y,a,b,c in permutations('01234'):
        if not (x<y and a<b<c):continue
        for descending in (True,False):
            if descending and x<b:continue
            if not descending and y<c:continue
            if not descending and x<b:
                # b<=r reduces to descending. b>r needs the first_b exchange.
                continue
            p=x+y+'56'
            pfx.add(p)
            survivors.add(p+(c+b if descending else b+c)+a)
    assert pfx=={'2356','2456','3456'}
    assert survivors=={'2356410','2456310','2456130','3456210','3456120'}
    assert {s for s in survivors if s[:2]!='23' and s!='2456130'}=={'2456310','3456210','3456120'}
    return sorted(survivors)


def digest(p):
    with p.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def source(path):
    files=['second_d_below/witnesses.py','sixend/README.md','moment/README.md','suffix_close/small.md',
           'late/early.md','suffix/README.md','four/README.md','four_close/README.md','three/README.md']
    for name in NAMES:files.extend(f'{name}/{s}' for s in ('README.md','verify.cpp','run.sh','check.py'))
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
    panels=['0','1','2','3','4a','4b','4c','4d','5','6']
    stats=[(8327,25),(256321,35),(506813,34),(7223262,64),(4810387,57),
           (4120387,55),(3529989,52),(3137337,51),(9451393,51),(6176371,43)]
    required={
        'first_d':['518 boxes depth 17','638249 boxes depth 39'],
        'first_d_below':['627 exact comparisons','355/4096','7804 boxes depth 24','4902703 boxes depth 63'],
        'first_d_close':[f'part {i}, {n} boxes depth {h}' for i,(n,h) in zip(panels,stats)]+['396 rational exchanges'],
        'second_d':['762073 nodes 381037 leaves depth 30','94 tree derivatives'],
        'second_d_below':['3311157 nodes 1655567 leaves depth 33','241 derivatives','five strict 5040-order scans'],
        'second_d_close':['6712639 nodes 3356296 leaves depth 39','exact swaps and four-order probes']}
    assert len(lines)==len(required[name])
    for item in required[name]:
        assert sum(item in s.replace(' ,',',') for s in lines)==1
    return len(lines)

if __name__=='__main__':
    stage='assertions enabled'
    try:
        if not __debug__:raise RuntimeError
        for f in (identities,constants,tally,ranks,direct):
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
