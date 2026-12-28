"""Local arithmetic and complete chart-accounting checks for the strongest-fourth opening."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import product, permutations
from pathlib import Path
import json
import re
import sys
import zipfile

ROOT=Path(__file__).resolve().parents[2]
SHA='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
JOBS=('seven_fourinc/run','seven_fourinc/run:96')
S=1<<24


def chart(k):
    return (7,3,1) if k==96 else (k//12,(k//3)%4,k%3)


def root(k):
    i,j,s=chart(k)
    cap=Q(1) if k==96 else Q(5,8) if i>=6 else Q(1,2)
    return ((Q(i,8),Q(1,2),Q(j,4),0,0,0,0),
            (Q(i+1,8),1,Q(j+1,4),cap,cap,cap,1))


def ranks():
    seen=Counter()
    for x,y,z,c,d,e in permutations(range(6)):
        if x<y:continue
        if d<e:seen['suffix']+=1;continue
        s=0 if d<c else (1 if e<c else 2)
        assert (e<d<c,e<c<d,c<e<d)[s]
        seen[s]+=1
    assert seen=={'suffix':180,0:60,1:60,2:60}
    assert len({chart(k) for k in range(96)})==96
    assert chart(96)==chart(94) and root(96)!=root(94)
    assert 24==sum(max(root(k)[1][a] for a in (0,2,3,4))<Q(8,13) for k in range(96))
    return dict(seen)


def symbolic():
    from sympy import cancel, diff, symbols
    h,v,T,r,B,b,j,Z=symbols('h v T r B b j Z')
    def eq(L,R):assert cancel(L-R)==0
    D=lambda v,h: 2+T*v*(h-v)
    K=lambda v,h: (h+v)/D(v,h)
    P=lambda v,h: (h+v)*D(v,h)/(4*h)
    H=lambda B,Z:B+(Z-B)*(1-T*B)**2/((2-T*B)**2-T*T*Z*B)
    eq(sum(P(i*v,h)*K(i*v,h)**2 for i in (-1,1)),H(v*v,h*h))
    eq(P(-v,h)/K(-v,h),D(-v,h)**2/(4*h))
    eq(H(B,Z)-Z/4,B*(3-T*(Z-B)*(4-T*(3*B+Z))/((2-T*B)**2-T*T*Z*B))/4)
    eq(diff(H(B,Z),B).subs(B,0),(3-T*Z)/4+T*T*Z*Z/16)
    a=Q(1,2)
    eq((P(a,r)-P(r/2,1))/(1-r),(1+1/r)*(8-T*(1+r*r))/32)
    eq((K(r/2,1)-K(a,r))/(1-r),2*(8-T*(2*r*r+r+2))/((8+T*r*(2-r))*(8+T*(2*r-1))))
    eq((K(-r/2,1)-K(-a,r))/(1-r),2*(24-T*(2*r*r+7*r+2))/((8-T*r*(2+r))*(8-T*(2*r+1))))
    m=1-(1-b)*(1+j)/(4-j*b)+j*(1-b)*(j-b)/(4-j*b)**2
    eq(m.subs({b:T*B,j:T*(Z-B)/(1-T*B)}),diff(H(B,Z),B))
    eq(diff(m,b)*(4-j*b)**3,2*(8+2*b*j*(1-j)+j*(2-j)**2))
    eq(diff(m,j)*(4-j*b)**3,-4*(1-b)*(2+b)*(2-j))
    # Independently clear and lower-bound the residual by its tensor Bernstein coefficients.
    u=r**2
    A=(8-T)**2-4*T*T*u
    C=(8-T*u)**2-4*T*T*u
    F=(H(u/4,1)-H(Q(1,4),u))/(1-r)
    f=(1+r)*(1-T*(1+(1-T)*u)/4)/16
    from math import comb
    from sympy import Poly
    X=symbols('X')
    residual=cancel(64*A*C*(F-f)/(T*T*(1+r)))
    poly=Poly(residual.subs(r,(1+X)/2),X,T)
    n,l=poly.degree_list()
    coeffs=[sum(w*Q(comb(i,m)*comb(k,p),comb(n,m)*comb(l,p))
            for (m,p),w in poly.terms() if m<=i and p<=k)
            for i in range(n+1) for k in range(l+1)]
    assert min(coeffs)>0
    return len(coeffs),str(min(coeffs))


_GROUPS=((232238,25,4,116118),(9148880,34,1131720,3442723),
         (29372800,34,9689480,4996923),(2740370,28,1360990,9198),
         (512192,23,254866,1236),(236376,23,117954,240),
         (3783907,31,1434634,456710),(2089034,30,822882,220419))
_EXTRA=(43617641,32,19204543,2604278)


def verify(job,lines):
    def require(ok):
        if not ok:raise ValueError('invalid opening-fourth receipt')
    require(job in JOBS)
    ext=job==JOBS[1]
    try:lines=list(lines)
    except TypeError as exc:raise ValueError('invalid receipt') from exc
    require(len(lines)==(3 if ext else 98) and all(type(s)==str for s in lines))
    require(lines[:2]==['[PASS] 330 rational secants and enclosures, 330 strict swaps, 315 fixed rivals',
        '[PASS] exact seven-informative obstruction to unrestricted first-pair reversal'])
    rows=[]
    for k,line in zip([96] if ext else range(96),lines[2:]):
        i,j,s=chart(k)
        m=re.fullmatch(rf'\[PASS\] {i}/{j}/{s} visits (\d+) depth (\d+) swaps (\d+) direct (\d+)',line)
        require(m)
        v,d,a,b=row=tuple(map(int,m.groups()))
        require(m.groups()==tuple(map(str,row)))
        if i<4 and j<2:require(row==(0,0,0,0))
        else:
            require(0<d<=65 and 0<v<=min(100000000,2**(d+1)-1) and 0<a+b<=(v+1)//2)
            require(v-a-b>=d)
        if k==94:require(row==(72199,20,36100,0))
        rows.append(row)
    def total(block):
        v,d,a,b=zip(*block)
        return sum(v),max(d),sum(a),sum(b)
    if ext:
        require(rows==[_EXTRA])
        return 1,rows[0][0],rows[0][1],0
    require(tuple(total(rows[i:i+12]) for i in range(0,96,12))==_GROUPS)
    require(total(rows)==(48115797,34,14812530,9243567))
    return 72,48115797,34,24


def sha(p):
    with p.open('rb') as f:return file_digest(f,'sha256').hexdigest()


def evidence(p):
    files=['seven_fourinc/'+s for s in ('README.md','direct.md','exchange.md','coverage.md','run.sh','check.py','verify.cpp')]
    files.extend(('five_last/witnesses.py','pair/rule.py','seven_first/high.cpp','seven_first/low.cpp','six_front/verify.cpp',
        'five_positions/fifth.cpp','seven_deep/verify.cpp','six_positions/bounds.cpp','early_two/verify.cpp'))
    archive=p/'initial/baseline.zip'
    assert sha(archive)==SHA
    with zipfile.ZipFile(archive) as z:
        for f in files:
            with z.open('n7/'+f) as h:
                assert file_digest(h,'sha256').hexdigest()==sha(ROOT/'n7'/f)
    output=[]
    for job,ext in zip(JOBS,('','96')):
        driver='n7/seven_fourinc/run.sh'
        folder=p/'full01'/('seven_fourinc--run'+('--96' if ext else ''))
        with (folder/'result.json').open() as f:rec=json.load(f)
        assert rec['command']==('sh '+driver+' '+ext).strip()
        assert rec['driver_sha256']==sha(ROOT/driver) and rec['source_sha256']==SHA
        assert rec['log_sha256']==sha(folder/'replay.log') and rec['exit_code']==0
        assert rec['result'] in {'EXECUTED','PANELS','PASS'}
        lines=[]
        with (folder/'replay.log').open() as f:
            for s in f:
                assert '[FAIL]' not in s
                if s.startswith('[PASS]'):lines.append(s.strip())
        assert lines==rec['evidence']
        output.append(verify(job,lines))
        wrong='[PASS] 7/3/1 visits 72199 depth 20 swaps 36100 direct 0' if ext else (
              '[PASS] 7/3/1 visits 43617641 depth 32 swaps 19204543 direct 2604278')
        for bad in (lines[1:],lines+lines[-1:], [wrong if l.startswith('[PASS] 7/3/1 ') else l for l in lines]):
            try:verify(job,bad)
            except ValueError:continue
            raise AssertionError('incomplete or conflated chart evidence')
    return len(files),output


def chart_cases():
    # A point with strict coordinates and the required sector in each nonempty root.
    for k in range(97):
        i,j,s=chart(k)
        if i<4 and j<2:continue
        lo,hi=root(k)
        x=(max(lo[0],Q(8,13) if j<2 else 0)+hi[0])/2
        z=(max(lo[2],Q(8,13) if i<4 else 0)+hi[2])/2
        a,b,c=Q(17,151),Q(31,151),Q(71,151)
        cs,ds,es=[(c,b,a),(b,c,a),(a,c,b)][s]
        if k==96:ds=Q(130,151)
        case=(x,Q(9,16),z,cs,ds,es,Q(4,9))
        assert all(l<v<h for l,v,h in zip(lo,case,hi))
        assert len(set((x,x*case[1],z,cs,ds,es)))==6
        assert max(x,z)>Q(8,13) and z>(x*case[1]-x/2)/(2-case[-1]*x*(x*case[1]+x/2)/2)
        assert es<ds and (s!=2 or 15*es<7*cs+8*ds)
        assert max(cs,ds)>Q(1,4)-3*x/16
        yield s,case


def seam_cases():
    tiny=Q(1,2**34)
    for t in (Q(0),Q(9,16),Q(1)):
        for r in (Q(1,2),Q(3,4),1-tiny,Q(1)):
            for x in (tiny,Q(1,128),Q(1,4),Q(1,2)):
                yield 2,(x,r,Q(8,13),Q(1,8),Q(1,2),Q(13,40),t)
            x=Q(7,8)
            for sign in (-1,1):
                v=sign*x/2
                z=(x*r+v)/(2+t*v*(x*r-v))
                if z>0:yield 0,(x,r,z,Q(5,8),Q(1,2),Q(1,5),t)
            yield 1,(x,r,Q(3,4),Q(5,8),Q(7,8)+tiny,Q(1,8),t)
            # Final copy seam after a dissent by the strongest.
            x=Q(3,4); z=Q(9,10)
            K=lambda v,h:(h+v)/(2+t*v*(h-v))
            v=K(K(x/2,x*r),z)
            c=K(-v,1)
            yield 1,(x,r,z,c,Q(5,8),c/2,t)
    # The exact reversal counterexample in the source, mapped to normalized units.
    yield 0,(Q(1,1000),Q(97,100),Q(4,5),Q(69909,100000),Q(1,10),Q(1,20),Q(1,100))


def pieces(x,y,z,c,d,e,t):
    """State integration conditional on first sign positive, separated by second sign."""
    def split(m,g,h):
        # g is normalized difference of the two state masses.
        cutoff=max(-1,min(1,-g/(m*h)))
        a=Q(1-cutoff,2)
        b=h*Q(1-cutoff**2,4)
        return m*a+t*g*b,g*a+m*b
    def terms(remaining,m,g,yes,no):
        if not m:return Q(0)
        if yes==4 or no==4 or not remaining:return abs(g)
        h,*rem=remaining
        M,G=split(m,g,h)
        return terms(rem,M,G,yes+1,no)+terms(rem,m-M,g-G,yes,no+1)
    m,g=split(Q(1),x/2,y)
    base=Q(0)
    extra=[]
    for p,h,l in [(m,g,2),(1-m,x/2-g,1)]:
        u=terms([z,1],p,h,l,2-l)
        base+=u
        extra.append(terms([z,1,c,d,e],p,h,l,2-l)-u)
    return (base,*extra)


def probes():
    if str(Path(__file__).resolve().parent) not in sys.path:
        sys.path.insert(0,str(Path(__file__).resolve().parent))
    from zero_opener import probe,kernel,encoded,value,J
    cases=[*chart_cases(),*seam_cases()]
    def approach(a):
        x,r,*rest=a
        return (x,r-Q(1,S) if r==1 else r,*rest)
    inp=[f'{s} 1 '+encoded(approach(a),a,S) for s,a in cases]
    inp.extend(f'{chart(k)[2]} 0 '+encoded(*root(k),S) for k in range(97))
    # Deliberately evaluate the singleton switching case separately.
    switch=(Q(7,8),Q(1),Q(7,32),Q(5,8),Q(1,2),Q(1,5),Q(0))
    inp.append('0 1 '+encoded(switch,switch,S))
    code=kernel('seven_fourinc/verify.cpp',118)
    # Log component bounds. Arithmetic stays in the compiled kernels.
    assert code.count('return G.l+A+E;')==1 and code.count('if(old>=newer)')==1
    code=code.replace('return G.l+A+E;','resultG=G.l;resultA=A;resultE=E;return G.l+A+E;')
    code=code.replace('if(old>=newer)','oldbound=old;newbound=newer;if(old>=newer)')
    code=code.replace('return newer-old>4*more;','morebound=more;return newer-old>4*more;')
    code='#include <iostream>\nlong long resultG,resultA,resultE,oldbound,newbound,morebound;\n'+code
    code+=r"""
int main(){
    using namespace increasing;
    int s,p;
    while(std::cin>>s>>p){
        Cube b;
        for(auto&v:b)std::cin>>v.l>>v.h;
        bool keep=trim(b,s);
        std::cout<<keep;
        if(!p||!keep){std::cout<<"\n";continue;}
        for(auto v:b)std::cout<<" "<<v.l<<" "<<v.h;
        resultG=resultA=resultE=0;oldbound=newbound=morebound=-1;
        bool swaps=b[0].l>=S/128;
        if(swaps)Swap{}.diff(b);
        std::cout<<" "<<swaps<<" "<<resultG<<" "<<resultA<<" "<<resultE;
        bool win=beat(b);
        b[1]=b[1]*b[0];
        bounds::B f;
        for(int j=0;j<7;++j)f[j]=bounds::R(4*b[j].l,4*b[j].h);
        auto [x,y,z,c,d,e,t]=f;
        bounds::R seq[]={y,z,1,c,d,e};
        I u[]={y.h,z.h,bounds::S,c.h,d.h,e.h};
        I full=bounds::up(x.h,4)+bounds::future(x.h/2,t.l,u,6);
        I stop=bounds::loss(bounds::half(x),1,0,seq,t);
        auto r=bounds::sorted7(f);
        bounds::A a={r[3],r[4],r[5],1,r[2],r[1]};
        std::cout<<" "<<win<<" "<<full<<" "<<stop
          <<" "<<bounds::lower(a,t,4)<<" "<<bounds::lower(a,t)
          <<" "<<bounds::lower({r[3],r[4],1,r[5],r[2],r[1]},t)
          <<" "<<bounds::lower({r[2],r[4],r[5],1,r[3],r[1]},t)
          <<" "<<oldbound<<" "<<newbound<<" "<<morebound<<"\n";
    }
}
"""
    output=probe(inp,code)
    singleton=output.pop()
    for k,(keep,) in enumerate(output[len(cases):]):
        i,j,s=chart(k)
        assert bool(keep)==(i>=4 or j>=2)
    stats=Counter()
    for (s,case),line in zip(cases,output):
        assert line[0]==1,case
        for v,l,h in zip(case,line[1:15:2],line[2:15:2]):assert l<=v*S<=h
        active,G,A,E,win,full,loss,*extra=line[15:]
        oldbound,newbound,more=extra[4:]
        x,r,z,c,d,e,t=case
        y=x*r
        old=(x,y,z,1,c,d,e)
        reordered=(y,x,z,1,c,d,e)
        ranks=sorted(old)
        lo=pieces(*old[:3],c,d,e,t)
        hi=pieces(*reordered[:3],c,d,e,t)
        oldscore=sum(lo)/2
        newscore=sum(hi)/2
        scale=4*S
        assert scale*oldscore<=full-loss
        if active and r<1:
            for upper,a,b in zip((G,A,E),lo,hi):assert upper*(1-r)<=S*(b-a)
            stats['weighted']+=1
        elif active:
            yr=J(y,-x)
            f=value((yr,x,z,1,c,d,e),t,stop=True)
            g=value((x,yr,z,1,c,d,e),t,stop=True)
            assert G+A+E<=2*S*(f.d-g.d),tuple(map(float,(x,r,z,c,d,e,t,Q(G,S),Q(A+E,S),2*(f.d-g.d))))
            if case==switch:
                # The closed singleton uses the right supporting slope. It does
                # not represent the inward derivative when the old split clips.
                assert sum(singleton[16:19])>2*S*(f.d-g.d)
                stats['switch']+=1
            stats['diagonal']+=1
        words=('3456','345621','346521','245631')
        rivals=[value(tuple(ranks[int(i)] for i in w),t,stop=True) for w in words]
        for v,g in zip(rivals,extra[:4]):assert g<=v*scale
        if win:
            assert max(rivals)>oldscore
            stats['direct']+=1
        if oldbound>=0:
            assert scale*(2*lo[0]-1-z*z/4)<=oldbound
            assert scale*(4*rivals[0]-1-z*z/4)>=newbound
            stats['cancel']+=1
        if more>=0:
            assert scale*(lo[1]+lo[2])<=2*more
            stats['chord']+=1
        stats['total']+=1
    assert value(tuple(ranks[i] for i in (3,4,5,6,2,1,0)),t,stop=True)>oldscore>newscore
    assert stats['switch']==1
    assert learns(old,t)==learns(reordered,t)==set(range(7))
    assert min(stats[k] for k in ('weighted','diagonal','direct','cancel','chord'))>0
    return dict(stats)


def learns(row,t):
    """Mark ballots with both outcomes of positive mass on a live history."""
    learned=set()
    stack=[(0,0,Q(1),Q(0))]
    while stack:
        i,k,m,g=stack.pop()
        if i==len(row) or max(k,i-k)==4:continue
        h=row[i]
        if abs(g)<m*h:learned.add(i)
        cut=max(-1,min(1,-g/(m*h)))
        a,b=Q(1-cut,2),h*Q(1-cut**2,4)
        n,d=m*a+t*g*b,g*a+m*b
        if n:stack.append((i+1,k+1,n,d))
        if m>n:stack.append((i+1,k,m-n,g-d))
    return learned


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required for local diagnostics')
    for check in (ranks,symbolic,probes):
        print('[PASS]',check.__name__,check())
    if len(sys.argv)>1:print('[PASS] evidence',evidence(Path(sys.argv[1])))
