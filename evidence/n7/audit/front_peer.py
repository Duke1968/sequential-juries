"""Raw component checks for both strongest-first six-list kernels, no subdivision."""
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
from itertools import product
from hashlib import file_digest
import json
import sys
import zipfile

sys.path.insert(0,str(Path(__file__).resolve().parent))
from zero_opener import ROOT,value,kernel,probe,encoded
S=1<<24


def algebra():
    from sympy import symbols,cancel
    x,y,r,t,h,v,u,z=symbols('x y r t h v u z')
    def eq(a,b):assert cancel(a-b)==0
    D=lambda v,h:2+t*v*(h-v)
    K=lambda v,h:(h+v)/D(v,h)
    P=lambda v,h:(h+v)*D(v,h)/(4*h)
    eq((Q(1,2)+x*x/8-x/2-1/(8*x))/(1-x),(3-x-1/x)/8)
    eq(P(-v,h)/K(-v,h),D(-v,h)**2/(4*h))
    eq((P(v,h)-P(u,h))/(v-u),(2+t*(h*h-u*u-u*v-v*v))/(4*h))
    for i in (1,-1):
        A,B=K(i*v,h),K(i*u,h)
        eq((A-B)/(v-u),i*(2-t*(A+B)*(h-i*(v+u)))/(D(i*v,h)+D(i*u,h)))
    # x,y now denote old,new prior divided by ability, T=t in unit coordinates.
    eq(2-x*(2+t*(1-x*x-x*y-y*y)),
       (1-t)*2*(1-x)+t*((1-x)**2*(2+x)+x*y*(x+y)))
    # Two favorable votes. d=x is stronger, c=y is weaker.
    def Q2(x,y):return P(r,x)*(y+K(r,x))**2/(4*y)
    L=(x*x+y*y)*(2-t*r*r)+2*x*y*(1-t*r*r)-(x+y)*r*(2-t*r*r-t*x*y)-2*r*r
    eq(Q2(x,y)-Q2(y,x),(x-y)*(1-t*r*r)**2*L/(16*x*y*D(r,x)*D(r,y)))
    eq(L,(x*(x-r)+y*(y-r))*(2-t*r*r)+2*(1-t*r*r)*(x*y-r*r)+t*r*(x*y*(x+y)-2*r**3))
    clipped=(z+r)**2/(4*z)-Q2(y,z)
    eq((4*z*clipped).diff(z),2*(1-P(r,y))*(z-K(-r,y)))
    return 9


def future(tail,t,u,agreement):
    """Likelihood integral with initial margin 2 or 0, subtracting incoming value."""
    def tree(i,k,m,g):
        if i==len(tail) or max(k,2+i-k)>=4:return abs(g)
        h=tail[i]
        cut=min(1,max(-1,-g/(m*h)))
        a=Q(1-cut,2)
        b=h*Q(1-cut*cut,4)
        w=m*a+t*g*b
        j=g*a+m*b
        L=tree(i+1,k+1,w,j) if w else 0
        H=tree(i+1,k,m-w,g-j) if w<m else 0
        return L+H
    return tree(0,2 if agreement else 1,Q(1),u)-u


def pair(x,y,t):
    # Normalize by conditioning on the positive first ballot.
    cut=-x/(2*y)
    a=(1-cut)/2
    b=y*(1-cut*cut)/4
    p=a+t*x*b/2
    g=a*x/2+b
    return p,g/p,(g-x/2)/(1-p) if p<1 else Q(0)


def truth(row):
    x,t,z,w,c,d=row
    tail=(z,w,c,d)
    q,V,f=pair(Q(1),x,t)
    p,U,b=pair(x,Q(1),t)
    A=future(tail,t,V,True)
    AA=future(tail,t,U,True)
    E=future(tail,t,f,False)
    EE=future(tail,t,b,False)
    unit=(3-x-1/x)/8
    agr=p*(AA-A)/(1-x)
    split=(1-q)*(EE-E)/(1-x)
    correction=(q-p)*(EE-A)/(1-x)
    extra=p*(future((z,w,d,c),t,U,True)-AA)+(1-p)*(future((z,w,d,c),t,b,False)-EE)
    score=lambda seq:2*value(seq,t,stop=True)
    old=(Q(1),x,*tail)
    rival=(x,Q(1),*tail)
    swap=(x,Q(1),z,w,d,c)
    initial=score(old)
    assert score(rival)-initial==(1-x)*(unit+agr+split+correction)
    assert score(swap)-score(rival)==extra
    return initial,unit,agr,split,correction,extra


def obstruction():
    row=tuple(Q(i,100) for i in (98,1,10,28,30,96))
    old,unit,A,E,L,extra=truth(row)
    D=unit+A+E+L
    assert -Q(88,1000)<D<-Q(87,1000) and Q(37,1000)<D+unit<Q(38,1000)
    assert extra+(1-row[0])*D>Q(52,1000)
    return 3


def rows():
    tiny=Q(1,2**34)
    for x,t in product([Q(1,2),Q(1,2)+tiny,Q(3,4),Q(9,10),1-tiny],[Q(0),Q(1,4),Q(1)]):
        q,V,f=pair(Q(1),x,t)
        p,U,b=pair(x,Q(1),t)
        z=Q(31,32)
        k=lambda v,h:(h+v)/(2+t*v*(h-v))
        j,l=k(-V,z),k(-U,z)
        assert j>l
        w=(j+l)/2
        a,c=Q(3,10),Q(23,25)
        for h,g,u,v in [
            (tiny,tiny,c,a), (max(tiny,f),b,a,c), ((f+b)/2,b,c,a),
            (b,V,a,c),(V,U,c,a),((V+U)/2,V,a,c),(U,V,c,a),
            (z,j,a,c),(z,l,c,a),(z,w,c,a),
            (z,Q(29,32),(k(-l,Q(29,32))+k(-j,Q(29,32)))/2,c),
            (z,w,Q(1,8),tiny)]:
            yield x,t,h,g,u,v
    yield (Q(4,5),Q(1),Q(3,5),Q(7,10),Q(2,5),Q(3,10))
    for p in (Q(8,9),Q(9,10)):
        yield (p,Q(1,2),Q(1,4),Q(1,10),Q(3,25),Q(21,100))
    yield (1-tiny,Q(1),1-2*tiny,1-3*tiny,1-5*tiny,1-4*tiny)
    yield tuple(Q(i,100) for i in (98,1,10,28,30,96))


def binary():
    # Instrument snapshots in a compiled duplicate of the first test. Keep the
    # actual ascending and descending decisions and the direct kernel unchanged.
    src=kernel('six_front/verify.cpp',89)
    yes=src[src.index(' bool yes(Box b)'):src.rindex('};')]
    capture=yes.replace('bool yes','void capture').replace('return D.l>0;',r"""
    for(R q:{unit,A.d,E.d,L*(E.b-A.a),D})std::cout<<" "<<q.l<<" "<<q.h;
""")
    asc=kernel('six_front/ascending.cpp',49)
    asc=asc.replace('#include "n7/six_front/verify.cpp"',src)
    # Capture the fallback separately, including cases where it would not be called.
    common=asc[asc.index(' bool either(Box b)'):asc.rindex('};')]
    both=common.replace('bool either','void report').replace('if(D.l>0)return true;','')
    both=both.replace('return (D*Dlt).l+g>0;','std::cout<<" "<<g<<" "<<(D*Dlt).l+g;')
    return '#include <iostream>\n'+asc+r"""
#include "n7/six_front/direct.hpp"
struct Probe:Ascending {
"""+capture+both+r"""
};
int main(){
    Box b;
    while(std::cin>>b[0].l>>b[0].h){
        for(int i=1;i<6;i++)std::cin>>b[i].l>>b[i].h;
        Box m=b;
        bool cut=reduced(m);
        std::cout<<cut<<" "<<direct(b)<<" "<<Eval{}.yes(b);
        Probe{}.capture(b);
        if(b[4].l<=b[5].h){
            std::cout<<" "<<Ascending{}.either(b);
            Probe{}.report(b);
        }
        std::cout<<"\n";
    }
}
"""


def probes():
    seq=list(rows())
    cases=[]
    for i,row in enumerate(seq):
        left=[];right=[]
        eps=Q((i*3)%11,S)
        for k,a in enumerate(row):
            left.append(max(Q(1,2) if k==0 else Q(0),a-eps))
            right.append(min(Q(1),a+eps/2))
        cases.append(encoded(left,right,S))
    cnt=Counter()
    for row,result in zip(seq,probe(cases,binary())):
        cut,direct,yes=result[:3]
        lo,hi=result[3:13:2],result[4:13:2]
        x,t,z,w,c,d=row
        old,unit,a,e,r,g=truth(row)
        B=unit+a+e+r
        assert lo[0]<=S*unit
        for h,u,v in zip((a,e,r),lo[1:4],hi[1:4]):assert u<=h*S<=v
        assert lo[4]<=B*S and yes==(lo[4]>0)
        if x==Q(1,2):assert e==0
        if c<d:
            decision,inc,full=result[13:]
            assert inc<=S*g and full<=S*((1-x)*B+g)
            assert decision==(yes or full>0)
            cnt['ascending']+=1
            cnt['fallback']+=bool(not yes and decision)
        if cut:
            a,b=sorted([x,z,w,c,d])[-2:]
            assert b<=Q(8,9) or a<=Q(2,7)
            cnt['cut']+=1
        if direct:
            order=sorted([1,x,z,w,c,d])
            alt=lambda word:2*value(tuple(order[int(j)-1] for j in word),t,stop=True)
            assert max(map(alt,['3456','345621','346521','245631','235641']))>old
            cnt['direct']+=1
        cnt['rows']+=1
    assert lo[4]<=0 and lo[4]+lo[0]>0 and B<0<B+unit
    assert not yes and decision and full>0
    assert cnt['direct'] and cnt['fallback'] and cnt['cut']
    return dict(cnt)


def scales():
    # Max depth 41. In order to launch a bisect with width <2048 ticks
    # at least four of x,t,z,w,{c,d} have had to shrink from >=S weighted ticks.
    assert S//2**11>3*2047
    assert 4*12>41
    assert S*((3*S*S+4095)//4096)<2**63
    assert 2*(7*(72+216)+8*432)+4<11000
    assert 11000*S*S<2**63
    return 1024


def digest(p):
    with p.open('rb') as f:return file_digest(f,'sha256').hexdigest()


def frozen(path,replay=False):
    z=path/'initial/baseline.zip'
    expected='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
    assert digest(z)==expected
    with zipfile.ZipFile(z) as archive:
        for f in ('six_front/README.md','six_front/verify.cpp','six_front/ascending.cpp',
                  'six_front/run.sh','six_front/direct.hpp','five_positions/fifth.cpp',
                  'six_positions/bounds.cpp','early_two/verify.cpp'):
            with archive.open('n7/'+f) as h:
                assert digest(ROOT/'n7'/f)==file_digest(h,'sha256').hexdigest()
    if not replay:return 8
    p=path/'full01/six_front--run'
    with (p/'result.json').open() as f:rec=json.load(f)
    assert rec['command']=='sh n7/six_front/run.sh'
    assert rec['driver_sha256']==digest(ROOT/'n7/six_front/run.sh')
    assert rec['source_sha256']==expected and rec['log_sha256']==digest(p/'replay.log')
    assert rec['result'] in ('EXECUTED','PASS','PANELS') and rec['exit_code']==0
    with (p/'replay.log').open() as f:
        lines=[]
        for line in f:
            assert '[FAIL]' not in line
            if line.startswith('[PASS]'):lines.append(line.strip())
    assert rec['evidence']==lines==['[PASS] first-six 133738077 nodes, depth 39',
      '[PASS] first-six ascending 81597177 nodes, depth 41']
    return 8,133738077+81597177


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    if len(sys.argv)>1:print('[PASS] sources',frozen(Path(sys.argv[1]),'--replay' in sys.argv[2:]))
    for fn in (algebra,obstruction,scales,probes):print('[PASS]',fn.__name__,fn())
