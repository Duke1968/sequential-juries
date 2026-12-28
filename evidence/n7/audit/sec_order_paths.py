"""Enclose each fourth-history contribution independently by integrating raw densities."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import hashlib, os, shutil, subprocess, sys
from sec_order_wide import mirror,grid

ROOT=Path(__file__).resolve().parents[2]
SRC=ROOT/'n7/six_sec_order'
BASE=ROOT/'tmp/n7/independent_audit/initial/baseline.zip'
ARCHIVE='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
S=1<<24
SIGNS=(1,-1)
zero=F(0)
def require(ok,label):
    if not ok:raise ValueError(label)

# The two unnormalised state masses are A ± M B. Keep A,B even on T=M^2=0.
def step(state,h,T,sign):
    A,B,n=state
    if not A:return zero,zero,n+sign
    cut=min(F(1),max(F(-1),-B/(A*h)))
    u=(1-sign*cut)/2
    v=sign*h*(1-cut**2)/4
    return A*u+T*B*v,B*u+A*v,n+sign

def stopped(state,tail,T,k=4):
    A,B,n=state
    if not A:return zero
    if abs(n)+k>=8:
        require(n*B>=0,'quota direction')
        return abs(B)
    if not tail:return abs(B)
    terms=[step(state,tail[0],T,i) for i in SIGNS]
    require(sum(u[0] for u in terms)==A and sum(u[1] for u in terms)==B,'mass')
    return sum(stopped(u,tail[1:],T,k+1) for u in terms)

def through(x,h,k,w,T):
    origin=(F(1),x/2,1)
    result={}
    for i,j in product(SIGNS,repeat=2):
        v=step(step(origin,h,T,i),k,T,i*j)
        result[i,j]=v
        for e in SIGNS:
            state=step(v,w,T,i*j*e)
            require((not state[0]) or state[1]*i*j*e>0,'favorite')
            result[i,j,e]=state
    require(sum(result[b][0] for b in result if len(b)==3)==1,'total')
    return result

def totals(paths,tail,T):
    J=sum(B*B/A for k,(A,B,n) in paths.items() if len(k)==2 and A)
    mag=sum(abs(v[1]) for k,v in paths.items() if len(k)==3)
    win=sum(stopped(v,tail,T) for k,v in paths.items() if len(k)==3)
    return J,mag,win

def draw():
    rng=Random(710255)
    def interior(a,b):return F(rng.randrange(a,b+1),S)
    for i in range(320):
        x=interior(1,S-1)
        z=interior(3*S//4,S-1)
        w=interior(3*S//4,S-1)
        t=interior(1,S-1)
        c=interior(1,S-1)
        d=interior(1,S-1)
        yield (x,z,t,w,c,d)
    for x,z,t in product((F(1,16),F(3,4),F(31,32),F(1)),
                          (F(3,4),F(13,16),F(15,16),1-F(1,S)),
                          (F(0),F(1,32),F(5,8),F(1))):
        w=F(3,4)
        for h,k in ((F(1),z),(z,F(1))):
            v=through(x,h,k,w,t)
            A,B,_=v[1,1]
            if B/A>=w:
                for r in (-1,0,1):
                    ww=max(w,B/A+F(r,3*S))
                    yield (x,z,t,ww,F(1,7),F(7,8))
            for name in ((-1,-1,1),(1,1,-1),(1,-1,-1)):
                A,B,n=v[name]
                if A and 0<abs(B)<A:
                    c=abs(B)/A
                    yield (x,z,t,w,c,(1+c)/2)
                    yield (x,z,t,w,c/2,c)
                    post=step(v[name],(1+c)/2,t,1 if B<0 else -1)
                    if post[0] and 0<abs(post[1])<post[0]:
                        yield (x,z,t,w,(1+c)/2,abs(post[1])/post[0])
            yield (x,z,t,w,F(1,S),1-F(1,S))
            yield (x,z,t,w,1-F(1,S),F(1,S))

def build(path):
    with BASE.open('rb') as f:require(hashlib.file_digest(f,'sha256').hexdigest()==ARCHIVE,'archive')
    source=['n7/six_sec_order/verify.cpp','n7/six_front/verify.cpp','n7/five_positions/fifth.cpp']
    with ZipFile(BASE) as z:
        for name in source:
            with (ROOT/name).open('rb') as a,z.open(name) as b:
                require(hashlib.file_digest(a,'sha256').digest()==hashlib.file_digest(b,'sha256').digest(),name)
    tree=mirror(path.parent)
    src=subprocess.check_output(['sed','-n','3,78p','verify.cpp'],cwd=tree,text=True)
    subs=[
      ('bool alt=c.h<=d.l;',r'printf("%lld ",ans);'),
      ('R dm=dp*pa+q*dpa;',r'printf("%lld %lld ",dm.l,dm.h);'),
      ('R dmass=dm*P+q*pb*dP;',r'printf("%lld %lld ",dmass.l,dmass.h);'),
      ('ans+=T.d.l+(dmass*T.b).l;',r'R g=T.d+dmass*T.b;printf("%lld %lld %lld %lld ",g.l,g.h,T.a.l,T.a.h);'),
      ('return ans>0||tail>0;',r'printf("%lld %lld %d\n",ans,tail,int(alt));')]
    for old,extra in subs:
        require(src.count(old)==1,'anchor '+old)
        src=src.replace(old,(extra+old if old.startswith('return') else old+extra))
    src+=r"""
int main(){
 Box b;I l,r;
 while(scanf("%lld %lld",&l,&r)==2){
   b[0]={l,r};
   for(int i=1;i<6;i++){
     check(scanf("%lld %lld",&l,&r)==2);
     b[i]={l,r};
   }
   larger_than_i64=0;
   Sec{}.yes(b);
   printf("%lld\n",larger_than_i64);
 }
}"""
    cmd=[os.environ.get('CXX','c++'),'-std=c++17','-O2','-ftrapv','-I.']
    if sys.platform=='darwin' and shutil.which('xcrun'):
        sdk=subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
        cmd+=['-isystem',sdk+'/usr/include/c++/v1']
    p=subprocess.run(cmd+['-x','c++','-','-o',str(path)],input=src,cwd=tree,capture_output=True,text=True)
    if p.returncode:
        raise ValueError(next((s for s in p.stderr.splitlines() if 'error:' in s),'compiler'))
def box(row,rng):
    radius=rng.choice([0,0,1,17,4096,100000,300000])
    cuts=[]
    for v,m in zip(row,[0,3*S//4,0,3*S//4,0,0]):
        i,j=int(S*v),-((-S*v)//1)
        l=max(m,i-rng.randint(0,radius))
        h=min(S,j+rng.randint(0,radius))
        require(l<=v*S<=h,'containment')
        cuts.extend((l,h))
    return cuts

def audit(row,nums,ctr):
    x,z,t,w,c,d=row
    old=through(x,F(1),z,w,t)
    new=through(x,z,F(1),w,t)
    J0,M0,A=totals(old,(c,d),t)
    J1,M1,B=totals(new,(c,d),t)
    delta=1-z
    seq=iter(nums)
    def pair(target,label):
        l,h=next(seq),next(seq)
        if target is not None:
            require(l<=target*S<=h,label)
            ctr[label]+=1
    before=next(seq)
    require(before<=S*(J1-J0)/(2*w*delta),'before')
    corr=zero
    for p,sgn in [(new,1),(old,-1)]:
        for key in product(SIGNS,repeat=2):
            a,b,n=p[key]
            if a and abs(b)>=a*w:
                require(key==(1,1),'non-unanimous clipping')
                ctr['fourth tie' if abs(b)==a*w else 'fourth copy']+=1
                corr+=sgn*(abs(b)-a*w)**2/a
    require(2*w*(M1-M0)==J1-J0-corr,'clip identity')
    for i,j in product(SIGNS,repeat=2):
        pair((new[i,j][0]-old[i,j][0])/delta,'third mass')
        for e in SIGNS:
            if i==j==e==1:continue
            v0,v1=old[i,j,e],new[i,j,e]
            pair((v1[0]-v0[0])/delta,'fourth mass')
            g0=stopped(v0,(c,d),t)-abs(v0[1])
            g1=stopped(v1,(c,d),t)-abs(v1[1])
            pair((g1-g0)/delta,'continuation')
            pair(g0/v0[0] if v0[0] else None,'old gain')
            if v0[0] and abs(v0[1])==c*v0[0]:ctr['fifth tie']+=1
            for k in SIGNS:
                a,b,n=step(v0,c,t,k)
                if a and abs(b)==d*a and abs(n)<3:ctr['sixth tie']+=1
    ans,tail,alt=next(seq),next(seq),next(seq)
    require(next(seq,None) is None,'record size')
    require(ans<=S*(B-A)/delta,'whole score')
    C=totals(old,(d,c),t)[2]
    if alt:
        require(c<=d and tail<=8*d*(C-A)*S,'last reversal')
        ctr['reversal']+=1
    else:require(tail==0,'ineligible')
    if ans>0 or tail>0:ctr['accepted']+=1
    if x<1 and t<1 and t>0 and c!=d:
        require(max(B,C)>A and (c<d or B>A),'winner')

def main():
    rng=Random(17929)
    rows=list(dict.fromkeys(draw()))
    boxes=[box(row,rng) for row in rows]
    require(grid()==76 and boxes[649]==[12582911,12582913,12582912,12582912,0,0,12582912,12582913,1,1,16777214,16777216],'off-tree input')
    data=''.join(' '.join(map(str,b))+'\n' for b in boxes)
    with TemporaryDirectory() as work:
        exe=Path(work)/'trace'
        build(exe)
        p=subprocess.run([exe],input=data,text=True,capture_output=True)
        out=p.stdout.splitlines()
        require(not p.returncode and len(out)==2*len(rows),'driver '+str(p.returncode))
    wide=[i for i,n in enumerate(out[1::2]) if int(n)]
    require(649 in wide and all(0<boxes[i][8]<2048 for i in wide),'overflow confinement')
    print('[PASS]',len(wide),'off-tree boxes require wider products, including the original trap')
    ctr=Counter()
    for row,line in zip(rows,out[::2]):
        try:audit(row,list(map(int,line.split())),ctr)
        except Exception as exc:raise ValueError(str(exc)+' '+str(tuple(map(str,row)))) from exc
    require(all(ctr[k] for k in ('fourth tie','fourth copy','fifth tie','sixth tie','reversal','accepted')),'coverage')
    require(ctr['continuation']==7*len(rows),'seven branches')
    print('[PASS]',len(rows),'asymmetric and boundary boxes, 3 baseline sources')
    print('[PASS]',dict(ctr))
if __name__=='__main__':
    try:main()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:210])
        raise SystemExit(1)
