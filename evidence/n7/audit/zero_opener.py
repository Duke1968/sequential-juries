"""Independent likelihood and right Taylor probes of four five-list jobs, including a fair opener."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import NamedTuple
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile

ROOT=Path(__file__).resolve().parents[2]
SHA='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
NAMES=['five_last','five_inc','five_close','five_third']
if not __debug__: raise RuntimeError("Assertions required")


class J(NamedTuple):
    """Coefficients in Q[s]/(s³), choosing s -> 0+ at switches."""
    c: Q
    d: Q=Q(0)
    h: Q=Q(0)

    def __neg__(self):return J(-self.c,-self.d,-self.h)
    def __add__(self,y):
        a,b,c=jet(y)
        return J(self.c+a,self.d+b,self.h+c)
    __radd__=__add__
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return y+(-self)
    def __mul__(self,y):
        a,b,c=jet(y)
        return J(self.c*a,self.c*b+self.d*a,self.c*c+self.d*b+self.h*a)
    __rmul__=__mul__
    def __rtruediv__(self,y):return jet(y)/self
    def __truediv__(self,y):
        a,b,c=jet(y)
        inv=Q(1)/a
        return self*J(inv,-b*inv**2,b*b*inv**3-c*inv**2)


def jet(x):return x if isinstance(x,J) else J(Q(x))
zero=jet(0)


def value(row,t,prior=0,stop=False):
    # m = total history mass. d = state-mass difference divided by scale.
    # Integrate over the part of [-1,1] producing a yes vote.
    def walk(i,m,d,yes):
        if i==len(row) or (stop and max(yes,i-yes)>=4):
            return (d if jet(d)>=zero else -d)/2
        b=row[i]
        if jet(b)==jet(d)==zero:
            assert i==0 and jet(prior)==zero
            alpha=Q(1,2)
            shift=Q(0)
        else:
            if jet(d)>=jet(m*b):return walk(i+1,m,d,yes+1)
            if jet(-d)>=jet(m*b):return walk(i+1,m,d,yes)
            numer,denom=-d,m*b
            # A previously zero mass turns on one-sidedly. Remove common s powers
            # only from the ratio, since the subsequent product restores the order.
            while jet(denom).c==0:
                assert jet(numer).c==0 and jet(denom)!=zero
                numer,denom=J(numer.d,numer.h),J(denom.d,denom.h)
            cut=numer/denom
            alpha=(1-cut)/2
            shift=b*(1-cut*cut)/4
        m1=m*alpha+t*d*shift
        d1=d*alpha+m*shift
        return walk(i+1,m1,d1,yes+1)+walk(i+1,m-m1,d-d1,yes)
    return walk(0,Q(1),prior if isinstance(prior,J) else Q(prior),0)


def K(x,b,t):return (b+x)/(2+t*x*(b-x))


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


def kernel(name,end):
    """Compile just the named C++ functions, with the repository-relative includes resolved."""
    path=Path('n7')/name
    result=subprocess.run(['sed','-n',f'1,{end}p',str(path)],cwd=ROOT,check=True,text=True,capture_output=True)
    return re.sub(r'#include "([^"]+)"',lambda m:f'#include "{path.parent}/{m[1]}"',result.stdout)




def run(name,last,body,pts,S=1<<24,source=None):
    if source is None:source=kernel(name,last)
    src=source+"""
#include <iostream>
int main() { R x,y,z,a,t;
while (std::cin>>x.l>>x.h>>y.l>>y.h>>z.l>>z.h>>a.l>>a.h>>t.l>>t.h) {
""" + body + "\n}}\n"
    return probe([encoded(p,p,S) for p in pts],src)


def opener():
    S=1<<26
    tiny=Q(1,2**35)
    pts=[]
    for t,z,lam in product([Q(0),Q(4,9),Q(1)],
            [Q(1,4)-tiny,Q(1,4),Q(1,2),Q(8,13),Q(3,4),Q(1)-tiny],
            [Q(1,3),Q(1)-tiny]):
        y=lam*z
        if z==Q(1,4) and lam==Q(1,3):y=tiny
        U=K(K(y/2,z,t),Q(1),t)
        for a in sorted({max(Q(8,13),z+tiny),z,U,U-tiny,U+tiny,Q(1)}):
            if a>1 or a<max(z,Q(8,13)):continue
            for x in [Q(0),y/3]:pts.append((x,y,z,a,t))
    out=run("five_last/last.cpp",105,r"""
    for(int i=0;i<4;i++){
        R X=i==1?y:x,Y=(i==1||i==3)?z:y,Z=i?a:z,E=i==1?x:(i==2?z:(i==3?y:a));
        std::cout<<score(X,Y,Z,E,t,false)<<" "<<score(X,Y,Z,E,t,true)<<" ";
    }
    I l=0;
    if(z.l>=S/4){
       R v=half(x),p0=prob(v,y,t);
       if(y.l<=v.h)p0.h=min(p0.h,27*S/32);
       I L=cond(kp(v,y,t),z,a,t,true).l,H=cond(km(v,y,t),z,a,t,false).l;
       I b=L>H?p0.l:p0.h;l=b*L+(S-b)*H;
    }
    std::cout<<l<<" "<<positive(x,y,z,a,t)<<"\n";
    """,pts,S)
    cnt=Counter()
    for (x,y,z,a,t),r in zip(pts,out):
        rows=[(x,y,z,1,a),(y,z,a,1,x),(x,y,a,1,z),(x,z,a,1,y)]
        vs=[value(row,t,stop=True) for row in rows]
        for val,lo,hi in zip(vs,r[:8:2],r[1:8:2]):assert lo<=S*val<=hi
        g,Qpos=r[-2:]
        assert Qpos==(g>0)
        if z>=Q(1,4):
            if a>z:gap=(vs[2]-vs[0])/(a-z)
            else:
                aa=J(a,Q(-1))
                gap=-(value((x,y,aa,1,a),t,stop=True)-value((x,y,a,1,aa),t,stop=True)).d
                cnt['diagonal']+=1
            assert g<=4*gap*S*S,tuple(map(float,(x,y,z,a,t,Q(g,S*S),4*gap)))
            cnt['secant']+=1
        if x==0:
            cnt['coin']+=1
            for val,row in zip(vs,rows):
                core=tuple(b for b in row if b!=0)
                full=value(core,t)
                if row[-1]==0:
                    assert val==full
                else:
                    c,h,j,e=core
                    v=K(c/2,h,t)
                    u=K(v,j,t)
                    def p(d,b):return (b+d)**2/(4*b*K(d,b,t))
                    assert full-val==p(c/2,h)*p(v,j)*max(0,e-u)**2/(8*e)
            U=K(K(y/2,z,t),Q(1),t)
            if z<a<=U:
                assert max(vs[1:])>vs[0]==value((y,z,1,a),t)
                cnt['onU' if a==U else 'belowU']+=1
        cnt['rows']+=1
    assert min(cnt[k] for k in ('diagonal','coin','onU','belowU'))>0
    return dict(cnt)


def compare():
    S=1<<26
    pts=[]
    for w,t in product([Q(1,4),Q(1,2),Q(3,4),Q(1)],[Q(0),Q(1,4),Q(1)]):
        for a in (w/2,w,Q(1,2)):
            if a>Q(3,4):continue
            for e in (Q(0),w/2,w):
                pts.append((a,w,e,Q(0),t))
    out=run("five_last/pair.cpp",70,r"""
    R q=deriv(x,y,z,t);
    std::cout<<q.l<<" "<<q.h<<"\n";
    """,pts,S)
    for (v,w,e,_,t),(lo,hi) in zip(pts,out):
        for side in (-1,1):
            f=value((w,e),t,J(v,Q(side)))
            assert lo<=2*side*w*f.d*S<=hi
    return 2*len(pts)


def close():
    S=1<<23
    pts=[]
    for C,y,u in product([Q(13,8),Q(7,4),Q(2)],[Q(15,32),Q(1,2),Q(1)],[Q(0),Q(1,8),Q(1,2)]):
        for t in (Q(0),1/(C*C)):
            v=u*y
            hi=K(v,y,t)
            seam=K(-K(hi,Q(1),t),C,t)
            for e in sorted({Q(15,32),Q(1),y,seam}):
                if Q(15,32)<=e<=1:pts.append((u,y,e,C,t))
    source="#include <iostream>\n"+kernel("five_close/verify.cpp",74)+r"""
      std::cout<<L.l<<" "<<L.h<<"\n";
      return;
    }
    std::abort();
}
"""
    out=run("",0,'visit({x,y,z,a,t});',pts,S,source)
    hits=0
    for (u,y,e,C,t),(lo,hi) in zip(pts,out):
        # Velocities produce d(y²)=+1, d(e²)=-1.
        f=value((2*u*y,J(y,1/(2*y)),1,C,J(e,-1/(2*e))),t,stop=True)
        assert lo<=4*C*S*f.d
        hits+=e==K(-K(K(u*y,y,t),Q(1),t),C,t)
    assert hits
    return len(pts),hits


def inc():
    S=1<<24
    pts=[]
    for v,t in product([Q(1,1<<29),Q(1,64),Q(1,2),Q(3,4)],[Q(0),Q(1,4),Q(1)]):
        h=K(v,Q(1),t)
        l=K(-v,Q(1),t)
        for e in (Q(0),l/2,l,Q(1,2),h,(h+1)/2,Q(1)):
            pts.append((v,e,Q(0),Q(0),t))
    out=run("five_inc/verify.cpp",48,r"""
    auto j=values(x,t,y);
    std::cout<<j.low<<" "<<j.high<<" "<<j.phi<<" "<<j.curve<<"\n";
    """,pts)
    seams=0
    for (v,e,_,_,t),(lo,hi,phi,curve) in zip(pts,out):
        phi0=[]
        for side in (-1,1):
            f=value((1,e),t,J(v,Q(side)))
            a,b=2*f.d*side*S/v,4*f.h*S
            assert lo<=a<=phi<=hi and lo<=curve<=b<=hi
            phi0.append(a)
        assert phi0[0]==phi0[1]
        seams+=e in (K(v,Q(1),t),K(-v,Q(1),t))
    return len(pts)*2,seams


def third():
    S=1<<24
    tiny=Q(1,1<<30)
    pts=[]
    for w,u,t in product([Q(4,11),Q(1,2),Q(7,8),1-tiny,Q(1)],
             [Q(0),Q(119,250),Q(21,40),Q(3,4)],[Q(0),Q(1,6),Q(1)]):
        v=w*u
        for e in {tiny,Q(3,8),max(tiny,(4*u-2)*w),Q(1)}:
            if e>=(4*u-2)*w:pts.append((u,w,e,Q(0),t))
    # Include an interior exact copying switch w=K(+v,1).
    for t in (Q(0),Q(1,6),Q(1)):
        v=Q(1,4)
        w=K(v,Q(1),t)
        for e in (Q(3,8),w):pts.append((v/w,w,e,Q(0),t))
    out=run("five_third/verify.cpp",112,r"""
    R u=x,w=y,e=z,v=u*w;
    if (4*u.l>2*S+up(e.h*S,w.l)) std::abort();
    e.l=max(e.l,((4*u-2)*w).l);
    if(e.h<e.l||v.h>w.l)std::abort();
    bool skip=w.h<=bias(v,1,t,-1).l;
    bool quicktest=quick(v,w,t,e);
    Score c=sweep(v,w,t);
    I lo=c.endpoint(e.l),hi=c.endpoint(e.h);
    R h=c.diff(e);
    std::cout<<e.l<<" "<<e.h<<" "<<h.l<<" "<<h.h<<" "<<lo<<" "<<hi<<" "
             <<skip<<" "<<quicktest<<" "<<c.positive(e.l,e.h,lo,hi,4)<<"\n";
    """,pts)
    count=Counter()
    for (u,w,e,_,t),(L,H,lo,hi,a,b,skip,quick,interp) in zip(pts,out):
        v=u*w
        def actual(h):
            if w==1:
                ww=J(Q(1),Q(-1))
                return 4*(value((ww,1,h),t,v)-value((1,ww,h),t,v)).d
            return 4*(value((w,1,h),t,v)-value((1,w,h),t,v))/(1-w)
        A=actual(e)
        assert L<=e*S<=H
        assert lo<=S*A<=hi
        assert a<=S*actual(Q(L,S)) and b<=S*actual(Q(H,S))
        if w<1 and skip:
            assert w<=K(-v,Q(1),t) and A>0
            count["copy"]+=1
        if quick:
            assert A>0
            count["quick"]+=1
        if interp:
            assert A>0 and L>0
            count["interpolated"]+=1
        if w>=Q(7,8) and t<=Q(1,6) and e<=Q(3,8) and u<=Q(119,250):
            assert A>Q(36,1000)*w*w
            count["split"]+=1
        if w>=Q(7,8) and t<=Q(1,6) and e<=Q(3,8) and u>=Q(21,40):
            assert A>-Q(19,1000)*w*w
            count["offset"]+=1
        else:assert A>0
        count["rows"]+=1
    assert min(count[k] for k in ("copy","quick","interpolated","split","offset"))>0
    return dict(count)



def digest(p):
    with p.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def source(path):
    files=['five_positions/fifth.cpp','early_two/verify.cpp','five_last/last.cpp','five_last/pair.cpp',
           'five_last/last.md','five_last/pair.md']+[n+'/verify.cpp' for n in NAMES[1:]]
    for name in NAMES:files.extend(f'{name}/{s}' for s in ('README.md','run.sh'))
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
    folder=path/job.replace('/','--')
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
        'five_close':['derivative 1714118 boxes, depth 34'],
        'five_inc':['curvature 155 boxes depth 11'],
        'five_third':['third-fourth swap: 18171 split and 3725595 general nodes'],
        'five_last':['58673 visits depth 28','fifth rank exclusion, 105664851 visits depth 41 secant 11400285']}
    for item in required[name]:assert sum(item in s for s in lines)==1
    return name,len(lines)


if __name__=='__main__':
    for test in [opener,compare,close,inc,third]:
        print('[PASS]',test.__name__,test())
    if len(sys.argv)>1:
        p=Path(sys.argv[1])
        print('[PASS] archive',source(p))
        if len(sys.argv)>2:
            for name in (sys.argv[3:] or NAMES):
                print('[PASS] evidence',replay(p/sys.argv[2],name))
