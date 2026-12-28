"""ACB pointwise admission checks. No trim, splitting or replay of the driver."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import file_digest
from pathlib import Path
from itertools import product
import zipfile
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from zero_opener import value,probe,kernel,ROOT
S=1<<26


def source(work):
    path=work/'initial/baseline.zip'
    with path.open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
    files=('v3third/acb','u7xy/verify','u3weak/verify','t4zc/verify','seven_deep/verify',
           'six_positions/bounds','early_two/verify')
    with zipfile.ZipFile(path) as arch:
        for f in files:
            item='n7/'+f+'.cpp'
            with arch.open(item) as a,(ROOT/item).open('rb') as b:
                assert file_digest(a,'sha256').digest()==file_digest(b,'sha256').digest()
    return len(files)


def algebra():
    from sympy import symbols,cancel
    u,c,t,a,l=symbols('u c t a l')
    for i in (1,-1):
        D=2+i*t*u*(c-i*u)
        p=(c+i*u)*D/(4*c)
        z=(c+i*u)/D
        assert cancel(p.diff(u)-i*(2+t*(c*c-3*u*u))/(4*c))==0
        assert cancel(p.diff(c)+i*u*(2-t*(c*c+u*u))/(4*c*c))==0
        assert cancel(2*p*z.diff(c)-(c+i*u)*(1-t*u*u)/(c*D))==0
        assert cancel(z.diff(u)-i*(1-t*z*(c-2*i*u))/D)==0
    gain=2*l*((a-l)**2/a+Q(35,32)*l*(a-l)/a)
    assert cancel(Q(35,16)*l*(a-l)-gain-Q(3,16)*l*(a-l)**2/a)==0
    assert cancel(Q(35,64)*a*a-Q(35,16)*l*(a-l)-Q(35,64)*(a-2*l)**2)==0
    y=u/c
    assert cancel(Q(35,16)-2*(1-y)-Q(9,64)*(1+y)**2-(3+110*y-9*y*y)/64)==0
    return 11


def prefix(x,y,w,t):
    k=lambda v,h: (h+v)/(2+t*v*(h-v))
    v,m=k(x/2,y),k(-x/2,y)
    u,s,d,z=k(v,Q(1)),k(m,Q(1)),k(-m,Q(1)),k(-v,Q(1))
    R,J=k(-d,w),k(z,w)
    r=k(-s,w) if w>s else None
    return u,s,r,R,J


def panels():
    # Full ratio crossing, both fourth-copy seams, informative tie and mass arms.
    for x,y,t in product((Q(17,32),Q(23,32)),(Q(25,32),Q(31,32)),(Q(0),Q(1,2),Q(1))):
        u,s,*_=prefix(x,y,Q(3,4),t)
        for w in (s,u,(s+u)/2,Q(35,64),Q(27,32),Q(63,64)):
            if w in (x,y):continue
            u,s,r,R,J=prefix(x,y,w,t)
            low=R if r is None else r
            # Use both informative ties or one active, one inert.
            for c in ((J+low)/2,(low+R)/2):
                c=min(Q(1,2),c)
                if c<=low:continue
                a=(low+c)/2
                b=(a+c)/2
                yield (x,y,w,a,c,b,t)
    # At or near both omission cutoffs. Force some genuine fourth dissents below a.
    for x,y,t in product((Q(9,16),Q(11,16)),(Q(7,8),),(Q(0),Q(1,4),Q(3,4))):
        _,s,*_=prefix(x,y,Q(3,4),t)
        for ai,ci,bi in ((2,24,10),(4,42,12),(4,28,16),(10,23,16),(12,32,22),(8,63,24),(32,79,55),(35,90,60)):
            a,c,b=(Q(i,1024) for i in (ai,ci,bi))
            w=s+a/2
            assert x!=w!=y and prefix(x,y,w,t)[2]<a
            yield (x,y,w,a,c,b,t)


def bounds(row,case):
    # Offset the grid center asymmetrically, including odd grid widths.
    box=[]
    for j,v in enumerate(row):
        l=v*S//1
        h=-(-v*S//1)
        lower=max(0,l-((37*j+case)%16))
        upper=min(S,h+((7*j+5*case)%23))
        if j in (3,4,5):upper=min(S//2,upper)
        if v in (Q(1,32),Q(1,64)):lower,upper=l,h
        box.extend((lower,upper))
    return box


def driver():
    code=kernel('v3third/acb.cpp',143)
    audit=code[code.index('bool test(B b){'):]
    audit=audit.replace('bool test(B b)','void margins(B b)')
    audit=audit.replace('if(masses(b)){++dom;return true;}','')
    audit=audit.replace('if(b[3].l<S/64&&!omit){dim=3;return false;}',
          'if(b[3].l<S/64&&!omit){std::cout<<" skip";return;}')
    audit=audit.replace('if(s<=0)continue;','')
    audit=audit.replace('if(s>0){if(omit)++project;return true;}','std::cout<<" "<<s;')
    audit=audit.replace('return false;','return;')
    return '#include <iostream>\n'+code+'\n'+audit+r"""
}
int main(){
  using namespace lab;
  while(std::cin>>lab::mode){
    B b;for(auto&v:b)std::cin>>v.l>>v.h;
    bool mass=masses(b),won=test(b);
    std::cout<<mass<<" "<<won;
    margins(b);
    std::cout<<"\n";
  }
}
"""


def crosscheck():
    rows=list(panels())
    cases=[]
    tags=Counter()
    for idx,row in enumerate(rows):
        x,y,w,a,c,b,t=row
        assert Q(1,2)<x<y<1 and Q(1,2)<w<1 and max(y,w)>Q(2,3)
        assert 0<a<b<c<=Q(1,2) and 15*b<7*a+8*c
        mode=sorted((x,y,w)).index(w)
        box=bounds(row,idx)
        cases.append(' '.join(map(str,[mode,*box])))
    for i,(row,answer) in enumerate(zip(rows,probe(cases,driver()))):
        mass,won,*fees=answer
        assert len(fees)==3
        x,y,w,a,c,b,t=row
        low,mid,high=sorted((x,y,w))
        u,s,r,R,J=prefix(x,y,w,t)
        assert (r if r is not None else R)<a
        def score(r):return 4*value(r,t,stop=True)-1
        old=score((x,y,1,w,a,c,b))
        F=score((low,mid,high,1,c,b,a))-old
        G=score((c,mid,high,1,low,b,a))-old
        H=score((c,low,high,1,mid,b,a))-old
        assert all(d*S>=fee for d,fee in zip((F,G,H),fees))
        assert won==(mass or max(fees)>0)
        if mass:
            assert max(score((x,y,1,w,b,c,a)),score((x,y,1,w,c,b,a)))>old
            tags['weighted' if u<w else 'Rhigh' if R>=c else 'Rlow']+=1
        if w==s or w==u:tags['equality']+=1
        box=bounds(row,i)
        if box[7]<=S//32:
            mask=2*(box[8]<S//32)+(box[10]<S//64)
            tags['projection'+str(mask)]+=1
            # Score a fifth copy as an actual inserted vote, preserving the quota.
            fixed=score((x,y,1,w,0,c,b))
            assert old-fixed<=Q(35,64)*a*a
        tags['rows']+=1
        tags['direct']+=not mass and bool(won)
    for tag in ('projection0','projection1','projection2','projection3','Rhigh','Rlow','weighted','equality','direct'):
        assert tags[tag],tag
    return dict(tags)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Unoptimized assertions required')
    if len(sys.argv)>1:print('[PASS] archive',source(Path(sys.argv[1])))
    for fn in (algebra,crosscheck):print('[PASS]',fn.__name__,fn())
