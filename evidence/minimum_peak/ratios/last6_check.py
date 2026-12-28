"""Exact signed-history tests for the 7/10 to 3/4 comparison."""
from fractions import Fraction as F
from random import Random
from subprocess import run
from tempfile import TemporaryDirectory
from pathlib import Path
import platform,os

HOOK=r"""
#undef main
int main(){
 I x,z,d,e;
 while(scanf("%lld%lld%lld%lld",&x,&z,&d,&e)==4){
   b={x,x};s={z,z};U={e,e};V={d,d};Box a;
   for(auto& v:a){I w;if(scanf("%lld",&w)!=1)return 2;v={w,w};}
   prep();
   R v{a[0].l/2,(a[0].h+1)/2};
   I m[5];
   for(int j=1;j<=4;j++){
     m[j]=dmax(v.l,a[j].h,s.h);
     v={kmin(v.l,a[j].l,s.h),kmax(v.h,a[j].h,s.l)};
   }
   I g=lower(a,U,v.h);
   printf("%lld %lld ",g,Gfloor);
   auto half=[&](int j)->R{return {a[j].l/2,(a[j].h+1)/2};};
   printf("%lld %lld %lld ",future<2>(a,half(1),1,0),future<3>(a,half(2),1,0),future<4>(a,half(3),1,0));
   printf("%lld %lld %lld %lld\n",fresh<2>(a,m[1]),fresh<3>(a,m[2]),fresh<4>(a,m[3]),after(m[4]));
 }
 return 0;
}
"""
S=1<<19

def compare(data,raw):
    b,s,d,e,f,*a=[F(v,S) for v in data]
    scale=s/(b*b)
    tail=[b*d,b*e,b*f]
    opening=[b*x for x in a]
    m,g,*rest=[F(int(v),S) for v in raw.split()]
    lenses=rest[:3]+[F(0)]
    bounds=rest[3:]
    one=F(1)
    voters=opening+[one]+tail

    def children(x,h):
        if abs(x)>=h:
            yield (1 if x>0 else -1),one,x
            return
        cut=-x/h
        for sign in (1,-1):
            prob=(1-sign*cut)/2+sign*scale*x*h*(1-cut*cut)/4
            out=((1-sign*cut)*x/2+sign*h*(1-cut*cut)/4)/prob
            yield sign,prob,out

    def score(word,x=F(0),yes=0,no=0,stop=False):
        if not word or (stop and max(yes,no)==5):
            return abs(x)
        return sum(p*score(word[1:],y,yes+(z==1),no+(z<0),stop)
                   for z,p,y in children(x,word[0]))

    highs=sorted(opening+tail[:2],reverse=True)
    early=score(highs[:4][::-1]+[one]+highs[4:6],stop=True)
    x=opening[0]/2
    branches=0
    for j in range(1,5):
        word=voters[j:]
        loss=score(word)-score(word,stop=True)
        if loss>lenses[j-1]:
            raise ArithmeticError('fresh regret')
        step=list(children(x,voters[j]))
        if len(step)>1:
            branches+=1
            if score(word[1:],step[-1][2])>bounds[j-1]:
                raise ArithmeticError('dissent upper bound')
        x=step[0][2]
    if g>early or m>early-x:
        raise ArithmeticError('opening lower bound')
    return branches

def tests():
    rng=Random(51054)
    data=[]
    for i in range(72):
        b=rng.randint(7*S//10+1,3*S//4)
        s=(0,b*b//S,rng.randint(1,b*b//S))[i%3]
        v=[rng.randint(1,S) for _ in range(8)]
        v[i%8]=S
        if i%5==1 and i%8!=1:
            v[0]=S if i%8==0 else 2*(v[0]//2 or 1)
            v[1]=v[0]//2
        if i%5==2:
            v=[S-(j%4) for j in range(8)]
        if i%5==3:
            v=[3,2,1,S,1,1,S-2,S-3]
        d,e,f=v[5],max(v[6:]),min(v[6:])
        data.append((b,s,d,e,f,*v[:5]))
    with TemporaryDirectory() as tmp:
        cc=Path(tmp)/'check.cpp'
        exe=Path(tmp)/'check'
        cc.write_text('#define main omitted_main\n#include "'+str(Path('last6.cpp').resolve())+'"\n'+HOOK)
        args=[os.environ.get('CXX','c++'),'-O3','-std=c++20','-ftrapv']
        if platform.system()=='Darwin':
            root=run(['xcrun','--show-sdk-path'],capture_output=True,text=True,check=True).stdout.strip()
            args+=['-isystem',root+'/usr/include/c++/v1']
        compiled=run(args+[str(cc),'-o',str(exe)],capture_output=True,text=True)
        if compiled.returncode:
            raise ValueError([s for s in compiled.stderr.splitlines() if 'error:' in s][:2])
        payload=''.join(' '.join(map(str,t[:4]+t[5:]))+'\n' for t in data)
        out=run([str(exe)],input=payload,capture_output=True,text=True,check=True).stdout.splitlines()
    if len(out)!=len(data):
        raise ValueError('row count')
    count=sum(compare(t,r) for t,r in zip(data,out))
    print('[PASS]',len(data),'early values,',4*len(data),'fresh losses,',count,'dissent continuations')

if __name__=='__main__':
    try:
        tests()
    except Exception as exc:
        print('[FAIL]',str(exc)[:200])
        raise SystemExit(1)
