"""Independent checks for v3bsmall, v3b0 and v3b1. No interval sweep."""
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
NAMES=('v3bsmall','v3b0','v3b1')


S=1<<26


def partition():
    ranks=[]
    for O in permutations(range(7)):
        x,y,g,w,b,c,e=O
        if g!=6 or not e<b<c<3<=min(x,w) or max(x,w)>=y:continue
        ranks.append(''.join(map(str,O)))
    assert ranks==['3564120','4563120']
    # Units of 1/32 in w,t,c. Closed cells cover all equality faces.
    cells=Counter()
    labels=Counter()
    def panel(name,w,z,t,u,c=2,d=16):
        labels[name]+=1
        for cell in product(range(w,z),range(t,u),range(c,d)):cells[cell]+=1
    for j in range(8,14):panel('v3b1',2*j,27 if j==13 else 2*j+2,0,32)
    for j,k in product((13,14,15),range(4,16,2)):
        if k>4 or j==13:panel('v3b1',max(27,2*j),2*(j+1),2*k,2*(k+2))
    for j,(c,d) in product((27,28),((2,5),(5,8),(8,16))):
        panel('q3mid',j,j+1,0,8 if j==27 else 12,c,d)
    for j,k in product((29,30),range(6)):
        panel('q3top',j,30 if j==29 else 32,2*k,2*k+2)
    assert labels==dict(v3b1=22,q3mid=6,q3top=12)
    assert cells.keys()==set(product(range(16,32),range(32),range(2,16)))
    assert set(cells.values())=={1}
    assert sum(1 for signs in product((-1,1),repeat=3)
               if 1+signs[2]*(1+signs[1]*(1+signs[0]))==0)==3
    return ranks,labels,len(cells)


def algebra():
    r,b,t,x,z,A,e,u,h=sp.symbols('r b t x z A e u h')
    D=lambda v,w:2+t*v*(w-v)
    K=lambda v,w:(w+v)/D(v,w)
    P=lambda v,w:(w+v)*D(v,w)/(4*w)
    def eq(a,c):assert sp.cancel(a-c)==0
    delta=1-b
    k,v=K(r,1),K(r,b)
    p,q=P(r,1),P(r,b)
    U=lambda s:2*(1-t*s*s)/(D(s,b)*D(s,1))
    L=lambda s,z:(2-t*(b*b-b*(s+z)-s*z))/(D(s,b)*D(z,b))
    eq((k-v)/delta,U(r))
    eq((K(r,b)-K(x,b))/(r-x),L(r,x))
    eq(k-r,(1-r)*(1-t*r*r)/D(r,1))
    V=lambda j:4*(1-t*r*r)-t*t*r*r*(j*j-r*r)
    H=lambda j:r*r+(j*j-r*r)*(1-t*r*r)**2/V(j)
    eq((H(1)-H(b))/(1-b*b),4*(1-t*r*r)**3/(V(1)*V(b)))
    eq((q-p)/delta,r*(2-t*(b+r*r))/(4*b))
    eq((P(k,b)-P(v,1))/delta,
       (U(r)*(2+t*(b*b-k*k-k*v-v*v))+v*(2-t*(b+v*v)))/(4*b))
    Z=t*r*r
    W=(1+b*b)*(2-Z)+2*b*(1-Z)-(1+b)*r*(2-Z-t*b)-2*r*r
    eq(W,((1-r)+b*(b-r))*(2-Z)+2*(1-Z)*(b-r*r)+t*r*(b*(1+b)-2*r**3))
    mass=q*P(v,1)
    bias=q*(1+v)**2/4
    eq(4*(p*(b+k)**2/(4*b)-bias)/delta,
       (1-Z)**2*W/(4*b*D(r,1)*D(r,b)))
    pos=16-2*t*(1+b*b)-12*Z+2*Z*Z+t*r*(1+b)*(8-3*Z-t*b)+t*t*r*r*(1+4*b+b*b)
    eq((p*P(k,b)-mass)/delta,
       (1-Z)**2*(2*(1+b)+t*r*(1-r)*(b-r))*pos/(16*b*D(r,1)**2*D(r,b)**2))
    E=16*z*b*D(r,b)*((z+r)**2/(4*z)-q*(z+v)**2/(4*z))/(b-r)
    eq(sp.diff(E,z),2*D(r,b)*(z*(2-t*r*r-t*b*r)-b+r))
    eq(4*p*k,(1+r)**2)
    eq(P(k,b)-1,(k-b)*(2-t*k*(k+b))/(4*b))
    eq((1-h*h/b**2)*(e-2*b*h/(b+h)),(b-h)**2/b+(1-h*h/b**2)*(e-b))
    eq((e-h)**2/e-(e-u)**2/e,2*(u-h)*(1-(u+h)/(2*e)))
    eq(2*x*((b-x)**2/b+35*x*(b-x)/(32*b))+3*x*(b-x)**2/(16*b),35*x*(b-x)/16)
    assert Q(1,28)>Q(1,32)
    assert (Q(1,2)-Q(3,7))/2==Q(1,28)
    assert Q(35,64)==Q(35,16)/4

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




def conditional():
    lines=[]
    tests=[]
    counts=Counter()
    for h,r in product((Q(1,25),HALF),(Q(0),Q(1,9),Q(1,3),HALF,Q(7,8),1-Q(1,10**10))):
        K=lambda v,j:(v+j)/(2+h*h*v*(j-v))
        for b in (Q(1,8),Q(1,4),Q(3,5),1-Q(1,10**10),r,K(r,1),K(-r,1)):
            if not Q(1,8)<=b<1:continue
            v=K(-min(b,r),b)
            u=K(-v,1)
            k=K(-r,1)
            z=K(-min(k,b),b)
            knots=[b/3,b,min((u+z)/2,b),min(2*b*z/(b+z),b)]
            for e in knots:
                if e<=0:continue
                data=r,b,h*h,e
                lines.append(encoded(data,data))
                tests.append((data,h))
                counts['first equality']+=int(r==b)
                counts['second equality']+=int(K(r,1)==b or K(-r,1)==b)
    src="""
#define V3B0_PROBE
#include "n7/v3b0/verify.cpp"
int main(){
    R w,b,t,e;
    while(scanf("%lld%lld%lld%lld%lld%lld%lld%lld",&w.l,&w.h,&b.l,&b.h,&t.l,&t.h,&e.l,&e.h)==8)
      printf("%lld %lld %lld\\n",vs::T(w,b,t,e).l,vs::F(w,b,t,1).l,vs::F(w,b,t,-1).l);
}
"""
    for row,((r,b,t,e),h) in zip(probe(lines,src),tests):
        for bound,lead in zip(row,(0,-2,2)):
            gain=score((1,b,e),h,r,lead)-score((b,1,e),h,r,lead)
            assert Q(bound,S)<=4*gain/(1-b)
            if lead:assert (gain>0)==(-1<(r if lead<0 else -r)<b)
            if lead==0 and r>=b:assert gain>=0
            counts['bound']+=1
    return dict(counts)


def kernels():
    counts=Counter()
    def coords(v):return (*v[:-1],v[-1]**2)
    def orders(a,mode,small):
        x,y,w,b,c,e,M=a
        i,j=(x,w) if mode else (w,x)
        first=(x,y,1,w,b,c,e)
        high=[(i,j,y,1,c,b,e),(c,j,y,1,i,b,e),(c,i,y,1,j,b,e)]
        if small:return [first,*high]
        if mode:return [first,high[2],high[0],high[1]]
        return [first,(w,y,1,x,b,c,e),*high]
    for name in NAMES:
        small=name=='v3bsmall'
        lines=[]
        tests=[]
        for mode,M in product((0,1) if small else [int(name[-1])],(Q(1,7),Q(99,100))):
            x,y=(Q(53,100) if mode else Q(9,10)),Q(49,50)
            K=lambda u,h:(u+h)/(2+M*M*u*(h-u))
            s=K(K(-x/2,y),1)
            u=K(K(x/2,y),1)
            pairs=((Q(1,64),Q(3,128)),(Q(1,32),Q(1,4)),(Q(1,16),Q(7,16))) if small else (
                  (Q(1,16),Q(1,4)),(Q(11,32),Q(7,16)))
            band=[s,s+Q(1,1000),u,Q(7,8)]
            if not small:band.append(y-Q(1,4096) if mode else x-Q(1,4096))
            for w,(b,c) in product(band,pairs):
                assert x<w<y if mode else w<x<y
                data=x,y,w,b,c,b/3,M
                for j in range(7):
                    end=list(data)
                    end[j]+=Q(1,10**8) if j!=3 else -Q(1,10**8)
                    end=tuple(end)
                    lines.append((str(mode)+' ' if small else '')+str(j)+' '+encoded(coords(data),coords(end)))
                    tests.append((mode,j,data,end))
        for row,(mode,j,data,end) in zip(probe(lines,f'#include "n7/{name}/probe.cpp"\n'),tests):
            A,B=[orders(v,mode,small) for v in (data,end)]
            def contains(i,g):assert Q(row[i],S)<=g<=Q(row[i+1],S)
            for k,(r,z) in enumerate(zip(A,B)):
                o=4*score(r,data[-1])-1
                q=4*score(z,end[-1])-1
                contains(4*k,o);contains(4*k,q)
                contains(4*k+2,(q-o)/(coords(end)[j]-coords(data)[j]))
                counts['secant']+=1
            for v,arr in ((data,A),(end,B)):
                x,y,w,b,c,e,M=v
                old=score(arr[0],M)
                rivals=max(score(seq,M) for seq in arr[1:])
                if small:
                    cp=score((x,y,1,w,Q(0),c,e),M)
                    contains(16,4*cp-1)
                    if b<=Q(1,32):
                        assert 4*(old-cp)<=Q(35,64)*b*b
                        counts['forced copy']+=1
                    if row[-1]:
                        assert rivals>old
                        if min(data[3],end[3])<Q(1,32):
                            high=max(score(seq[:5],M) for seq in arr[1:])
                            up=score((x,y,1,w,Q(0),max(c,Q(1,32)),e),M)
                            assert 4*(high-up)>Q(35,64)*data[3]**2
                            counts['truncated win']+=1
                else:
                    sorted_gain=score((x,y,1,w,c,b,e),M)-old
                    if row[-3]:
                        assert sorted_gain>0
                        counts['sorted']+=1
                    if mode:
                        if row[-2]:assert sorted_gain>0 or rivals>old
                        if row[-1]:
                            assert score((x,w,1,y,b,c,e),M)>old
                            counts['swap24']+=1
                    elif row[-1]:assert sorted_gain>0 or rivals>old
            counts[name]+=1
    return dict(counts)


def examples():
    # Ancillary obstruction. Only the restricted maxima and strict defeats are needed here.
    for k,p,old,new in ((55,(173228,173267,173553,809872,810145,836950,1000000),'3564120','2356410'),
                      (140,(198921,201165,201954,711028,781271,831721,1000000),'4563120','2456310')):
        M=Q(k,1000)
        value=lambda word:score(tuple(Q(p[int(i)],10**6) for i in word),M)
        rep=value(old)
        assert rep<value(new)
        hits=0
        for front,tail in product(permutations('3456'),permutations('012')):
            word=''.join(front+tail)
            if word!=old:assert value(word)<rep
            hits+=1
        assert hits==144
    return 2


def exchange14():
    src="""
#define V3B0_PROBE
#include "n7/v3b0/verify.cpp"
int main(){
    B b;
    while(true){
       for(auto &r:b)if(scanf("%lld%lld",&r.l,&r.h)!=2)return 0;
       R W=hull(b[0],b[2]);b[0]=b[2]=W;
       auto d=trial::old(b);
       printf("%lld %lld\\n",d.d[3].l-d.d[0].h,d.d[3].h-d.d[0].l);
    }
}
"""
    cases=[]
    lines=[]
    for M,x,b,c in product((Q(1,5),Q(19,20)),(Q(13,20),Q(4,5),Q(19,20)),(Q(1,16),Q(1,4)),(Q(5,16),Q(7,16))):
        y=(1+x)/2
        w=x-Q(1,512)
        data=x,y,w,b,c,b/3,M*M
        lines.append(encoded(data,data))
        cases.append((4*(score((w,y,1,x,b,c,b/3),M)-score((x,y,1,w,b,c,b/3),M))/(x-w)))
    success=0
    for (lo,hi),v in zip(probe(lines,src),cases):
        assert Q(lo,S)<=v<=Q(hi,S)
        success+=int(lo>0)
    return len(cases),success



def digest(p):
    with p.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def source(path):
    files=['five_last/witnesses.py','pair/rule.py','v3third/acb.cpp','v3third/acb.md',
           'u7xy/verify.cpp','u3weak/verify.cpp','t4zc/verify.cpp','t4zc/bonus.hpp',
           'seven_deep/verify.cpp','six_positions/bounds.cpp','early_two/verify.cpp',
           'v3b0/suffix.hpp','v3b0/suffix.md','v3late/check.py','v3late/README.md',
           'suffix/README.md','v3b1/obstructions.py','core/exact.py','sorted_three/pair.md',
           'q3mid/verify.cpp','q3top/verify.cpp']
    for name in NAMES:files.extend(f'{name}/{s}' for s in ('README.md','check.py','probe.cpp','run.sh','verify.cpp'))
    archive=path/'initial'/'baseline.zip'
    assert digest(archive)==SHA
    with zipfile.ZipFile(archive) as z:
        for fn in files:
            with z.open('n7/'+fn) as h:
                assert digest(ROOT/'n7'/fn)==file_digest(h,'sha256').hexdigest()
    return len(files)


def replay(path,name):
    assert name in NAMES
    folder=path/'full01'/(name+'--run')
    with (folder/'result.json').open() as f:
        rec=json.load(f)
    driver='n7/'+name+'/run.sh'
    assert rec['exit_code']==0 and rec['source_sha256']==SHA
    assert rec['driver_sha256']==digest(ROOT/driver) and rec['log_sha256']==digest(folder/'replay.log')
    assert rec['command']=='sh '+driver and rec['result'] in {'PASS','PANELS','EXECUTED'}
    with (folder/'replay.log').open() as f:
        lines=[]
        for line in f:
            assert '[FAIL]' not in line
            if line.startswith('[PASS]'): lines.append(line.strip())
    assert lines==rec['evidence']
    out={}
    if name=='v3bsmall':
        assert lines[0]=='[PASS] 138 likelihood boxes and 552 directional secants'
        for line in lines[1:]:
            m=re.fullmatch(r'\[PASS\] mode (\d+) high (\d+) visits (\d+) accepted (\d+) depth (\d+)',line)
            j,k,n,a,d=map(int,m.groups())
            assert (j,k) not in out
            out[j,k]=(n,a,d)
        assert out=={(0,0):(126298,59121,43),(1,0):(52334,24214,41),
                     (0,1):(483651,237478,34),(1,1):(194207,95167,33)}
    elif name=='v3b0':
        assert lines[0]=='[PASS] 140 likelihood boxes, 700 secants, 960 conditional tie bounds'
        for line in lines[1:]:
            m=re.fullmatch(r'\[PASS\] BCA (\d+)/16 visits (\d+) depth (\d+) sort (\d+) centered (\d+)',line)
            j,n,d,a,c=map(int,m.groups())
            assert j not in out and a+c<=n
            out[j]=(n,a,c,d)
        assert out.keys()==set(range(8,16)) and sum(v[0] for v in out.values())==6030005
        assert max(v[-1] for v in out.values())==35
    else:
        assert re.fullmatch(r'\[PASS\] 280 boxes, 1120 exact secants, \d+ sorting, \d+ centered, 76 exchange tests',lines[0])
        for line in lines[1:]:
            m=re.fullmatch(r'\[PASS\] 3564120 slab (\d+)(?: t (\d+))? visits (\d+) depth (\d+) center (\d+) sort( or swap)? (\d+)',line)
            j,k,n,d,c,tag,a=m.groups()
            assert bool(k)==bool(tag)
            key=int(j),int(k or 0)
            assert key not in out
            out[key]=tuple(map(int,(n,c,a,d)))
        assert out.keys()=={(j,0) for j in range(8,14)}|{(13,4)}|set(product(range(13,16),range(6,16,2)))
        lower=[out[j,0] for j in range(8,14)]
        assert [v[0] for v in lower]==[151955,225484,345967,718759,1077521,2104563]
        assert [sum(v[i] for v in lower) for i in range(3)]==[4624249,2162688,149362]
        assert max(v[-1] for v in lower)==41
        upper=[r for (j,k),r in out.items() if k>=6]
        assert sum(v[0] for v in upper)==4582421 and max(v[-1] for v in upper)==33
        assert out[13,4][0]==4840003 and out[13,4][-1]==49
    return len(out),sum(r[0] for r in out.values()),max(r[-1] for r in out.values())


if __name__=='__main__':
    stage='rank and algebra'
    try:
        if not __debug__:raise RuntimeError
        algebra()
        print('[PASS]',stage,partition(),flush=True)
        if len(sys.argv)>1:
            path=Path(sys.argv[1])
            stage='baseline files'
            print('[PASS]',stage,source(path),flush=True)
            for name in sys.argv[2:] or NAMES:
                if name=='--archive-only':continue
                stage='replay '+name
                print('[PASS]',stage,replay(path,name),flush=True)
        for func in (conditional,kernels,exchange14,examples):
            stage=func.__name__
            print('[PASS]',stage,func(),flush=True)
    except Exception as e:
        import traceback
        print('[FAIL]',stage,type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
