"""Adversarial review of six_wtail direct and copy comparisons."""
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

SRC = Path(__file__).resolve().parents[1]/'six_wtail'
S = 1<<26
q = Q(1,2)
zero,one = Q(0),Q(1)


def check(test,label):
    if not test:
        raise ValueError(label)


@lru_cache(None)
def likelihood(seq,M):
    # Joint law at all positive-mass histories. No use of C++ P, K, g, sorting,
    # truncation or child orientation. Keep stopped and free histories together.
    paths = [(q,q,0,False)]
    stopped = []
    cuts = set()
    for i,h in enumerate(seq):
        H = M*h
        out = []
        for a,b,k,paid in paths:
            diff = b-a
            gap = (a+b)*H
            if gap==abs(diff) and H and not paid:
                cuts.add(i+1)
            if abs(diff)>=gap:
                pos = neg = Q(int(a>=b))
            else:
                r = diff/gap
                pos = (1-r)/2+H*(1-r*r)/4
                neg = (1-r)/2-H*(1-r*r)/4
            for A,B,v in ((a*pos,b*neg,k+1),(a*(1-pos),b*(1-neg),k)):
                if A+B==0:
                    continue
                stop = paid
                if not paid and max(v,i+1-v)==4:
                    stop = True
                    check((A>=B)==(v==4),'deciding sign')
                    stopped.append(max(A,B))
                out.append((A,B,v,stop))
        paths = out
    check(sum(a+b for a,b,k,s in paths)==1,'mass')
    live = sum(max(a,b) for a,b,k,s in paths if not s)
    value = (sum(stopped,live)-q)/M
    free = (sum(max(a,b) for a,b,k,s in paths)-q)/M
    check(free>=value,'quota')
    return value,free,cuts


def k(v,h,t):
    return (h+v)/(2+t*v*(h-v))


def cases():
    # Type 0: w<=c. Type 1: c<=w<=d. Type 2: w removed by copying.
    eps = Q(1,3*S)
    for M,x,y in product((Q(1,3),Q(7,8)),(Q(3,8),Q(1,2)),(Q(2,3),Q(7,8))):
        t = M*M
        U,f = k(x/2,y,t),k(-x/2,y,t)
        high,s = k(U,one,t),k(-U,one,t)
        ell = k(f,one,t)
        for w in (q,Q(5,8),Q(13,16),Q(7,8),ell-eps,ell,ell+eps,high):
            c = (w+1)/2
            b = k(-s,w,t)
            yield (0,x,y,w,c,k(-b,c,t),M)
            yield (1,x,y,w,b,c,M)
        for c in (s,(s+high)/2,high):
            for d in ((x if c>x else c)*Q(7,8),k(-s,c,t)):
                if 0<d<=min(x,c) and d>=k(-s,c,t):
                    yield (2,x,y,s,c,d,M)
    # Endpoint mixtures spanning zero and one on the grid.
    for M in (eps,1-eps):
        yield (0,eps,1-eps,Q(13,16),1-2*eps,3*eps,M)
        yield (1,1-2*eps,1-eps,1-3*eps,Q(7,8),1-eps/2,M)
        yield (0,1-5*eps,1-2*eps,Q(7,8),1-eps,1-3*eps,M)


HARNESS = r"""
void bounds(A a,R t){
    I high[5],low[5];
    for(int i=0;i<5;i++){high[i]=a[i+1].h;low[i]=a[i+1].l;}
    I up0=up(a[0].h,4)+future(a[0].h/2,t.l,high,5);
    I lo0=a[0].l/4+missing(up(a[0].l,2),t.h,low,5);
    I lo=correction(half(a[0]),1,0,&a[1],t,false);
    I hi=correction(half(a[0]),1,0,&a[1],t,true);
    printf("%lld %lld %lld %lld %lld %lld ",lo0,up0,lo,hi,lower(a,t,4),lower(a,t));
}
int main(){
    int mode;
    while(scanf("%d",&mode)==1){
        A in;
        for(auto& a:in)check(scanf("%lld%lld",&a.l,&a.h)==2);
        auto [x,y,w,c,d,t]=in;
        if(mode==3){
            printf("%lld\n",lower({x,y,w,1,c,d},t,5));
            continue;
        }
        if(mode<2){
            tail=mode;
            A b{x,y,w,tail?d:c,tail?c:d,t};
            check(red(b));
            A old{x,y,1,w,c,d};
            A f=old;
            for(int i=0;i<6;i++)for(int j=i+1;j<6;j++){
                if(f[i].l>f[j].l)std::swap(f[i].l,f[j].l);
                if(f[i].h>f[j].h)std::swap(f[i].h,f[j].h);
            }
            bounds(old,t);
            bounds({f[2],f[3],f[4],1,f[1],f[0]},t);
            printf("%d\n",int(compare(b)));
        }else{
            CopyBox b{x,y,c,d,t};
            check(red(b));
            bounds({x,y,1,c,d,0},t);
            printf("%lld %lld %lld %lld %d %d\n",I0(x,y,t,c),plusd(c,x,y,t,d),
                   I0(x,y,t,d),plusd(d,x,y,t,c),int(bonus(x,y,c,d,t)),int(compare(b)));
        }
    }
}
"""

def probe(rows):
    parts = [subprocess.check_output(['sed','-n',span,file],text=True,cwd=SRC)
             for file,span in [('copy.cpp','1,72p'),('direct.cpp','4,32p')]]
    data = []
    for mode,x,y,w,c,d,M in rows:
        fields = [str(mode)]
        for v in (x,y,w,c,d,M*M):
            radius = S//64 if mode==64 else 0
            fields.extend((str(max(0,v*S//1-radius)),str(min(S,-((-v*S)//1)+radius))))
        data.append(' '.join(fields))
    with TemporaryDirectory() as tmp:
        exe = str(Path(tmp)/'check')
        cmd = [os.environ.get('CXX','c++'),'-std=c++17','-O2','-I.','-ftrapv']
        if shutil.which('xcrun'):
            sdk = subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
            cmd += ['-isystem',sdk+'/usr/include/c++/v1']
        proc = subprocess.run(cmd+['-x','c++','-','-o',exe],cwd=SRC,text=True,capture_output=True,
                              input='\n'.join(parts+[HARNESS]))
        if proc.returncode:
            for line in proc.stderr.splitlines():
                if 'error:' in line:
                    print(line)
            raise RuntimeError('compiler')
        proc = subprocess.run([exe],text=True,capture_output=True,input='\n'.join(data)+'\n')
        check(proc.returncode==0,'arithmetic guard')
    output = proc.stdout.splitlines()
    check(len(output)==len(rows),'omitted case')
    return [tuple(map(int,line.split())) for line in output]


def bounds(seq,M,vals):
    low,high,loss0,loss1,cut,bottom = vals
    stopped,full,edges = likelihood(seq,M)
    check(low<=full*S<=high,'unstopped')
    check(loss0<=(full-stopped)*S<=loss1,'truncation loss')
    check(bottom<=stopped*S<=high-loss0,'corrected score')
    check(cut<=likelihood(seq[:4],M)[0]*S<=stopped*S,'four-vote lower')
    return stopped


def verify():
    rows = list(cases())
    rows += [(64,*p[1:]) for p in rows if p[0]==2]
    copy = direct = hits = bonus = fallback = unresolved = 0
    cuts = set()
    # Negative control. The k=5 shortcut is intentionally unstopped.
    neg = tuple(Q(i,1000) for i in (997,998,999,1000,996,1))
    outrows = probe(rows+[(3,*neg[:3],*neg[4:],q)])
    (raw,) = outrows.pop()
    exact = likelihood(neg,q)[0]
    check(raw==27741272 and Q(raw,S)-exact>Q(131,100000),'k=5 precondition')
    for (mode,x,y,w,c,d,M),out in zip(rows,outrows):
        seq = (x,y,one,w,c,d)
        incumbent,_,edges = likelihood(seq,M)
        cuts.update(edges)
        if mode<2:
            direct += 1
            check(len(out)==13,'direct result')
            old = bounds(seq,M,out[:6])
            a,b,f,g,h = sorted((x,y,w,c,d))
            rival = bounds((f,g,h,one,b,a),M,out[6:12])
            check(not out[-1] or rival>old,'direct comparison')
        else:
            copy += 1
            check(4 in edges,'copy equality')
            check(len(out)==12,'copy result')
            old = bounds((x,y,one,c,d,zero),M,out[:6])
            check(old>=incumbent,'deferral')
            base = likelihood((x,y,one),M)[0]
            rivals = []
            for (h,e),i in zip(((c,d),(d,c)),(6,8)):
                front = tuple(sorted((x,y,h)))+(one,)
                early = likelihood(front,M)[0]
                total = likelihood(front+(e,),M)[0]
                check(out[i]<=(early-base)*S,'three-vote insertion')
                check(out[i+1]<=(total-early)*S,'single live remaining gain')
                rivals.append(total)
            bonus += out[-2]
            fallback += out[-1] and not out[-2]
            unresolved += not out[-1]
            check(not out[-2] or max(rivals)>old,'bonus comparison')
            f,g,h = sorted((x,y,c))
            for r in ((d,f,h,one,g),(d,g,h,one,f)):
                rivals.append(likelihood(r,M)[0])
            check(not out[-1] or max(rivals)>old,'copy comparison')
        hits += out[-1]
    check((fallback,unresolved)==(3,5),'copy fallback and subdivision')
    check({4,5,6}<=cuts,'threshold exercise')
    print('[PASS]',direct,'direct,',copy,'deleted boxes,',bonus,'insertion,',hits,
          'strict acceptances and exact copying boundaries 4, 5, 6')


if __name__=='__main__':
    verify()
