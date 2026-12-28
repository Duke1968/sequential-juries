"""Independent checks for q2last, q2low and q2weak. No interval sweep."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import file_digest
from itertools import permutations,product
from math import comb,prod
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

ROOT=Path(__file__).resolve().parents[2]
SHA='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
HALF=Q(1,2)
NAMES=('q2last','q2low','q2weak')


def ranks():
    weak_last=set()
    weak_fifth=set()
    for O in permutations(range(7)):
        x,y,m,w,c,d,e=O
        if m!=6 or x>1 or min(y,w)<2 or d<e:continue
        assert d>=2 and (c<2)!=(e<2)
        if e<2:
            weak_last.add(O)
        else:
            weak_fifth.add(O)
    assert len(weak_last)==48 and len(weak_fifth)==24
    assert sum(O[4]>O[5] for O in weak_last)==24
    assert sum(O[0]>O[-1] for O in weak_last)==24
    assert sum(O[0]>O[4] for O in weak_fifth)==12
    for m,i,j in product((0,2),(-1,1),(-1,1)):
        g=1+j*(1+i*m)
        assert g in (4,2,0,-2)
        live=[k for k in (-1,1) if abs(1+k*g)<=1]
        if g==4: assert not live
        elif g==0: assert sorted(live)==[-1,1]
        else: assert live==[-g//2]
    return len(weak_last),len(weak_fifth)


def identities():
    t,h,X,w,v,u,r,c,d,e=sp.symbols('t h X w v u r c d e')
    V=t*X
    k=lambda a:t*(a*a-X)/(1-V)
    D=lambda a:4-k(a)*V
    A=(h*h-X)*(1-V)/D(h)
    L=4*(1-V)/(D(1)*D(w))
    def eq(a,b):assert sp.cancel(a-b)==0
    eq(sp.diff(A,t),-2*(h*h-X)*X*(2-k(h))/D(h)**2)
    eq(sp.diff(A,h),8*h*(1-V)/D(h)**2)
    eq(sp.diff(A,X),(1-V)*(k(h)*(k(h)-V)/D(h)**2-(1+k(h))/D(h)))
    eq(A.subs(h,1)-A.subs(h,w),(1-w*w)*L)
    eq(sp.diff(L,t)/L,X/(1-V)*(-1+(2-V)*sum(k(a)/D(a) for a in (1,w))))
    eq(-sp.diff(L,X)/t,4/(D(1)*D(w))*(1-sum((k(a)-V)/D(a) for a in (1,w))))
    eq(sp.diff((r-V)/(4-r*V),r,2),2*V*(4-V*V)/(4-r*V)**3)
    assert 1+Q(13,16)**2>=4*Q(5,8)**2 and Q(9,16)>HALF

    B=lambda a,h:2+t*a*(h-a)
    K=lambda a,h:(h+a)/B(a,h)
    P=lambda a,h:(h+a)*B(a,h)/(4*h)
    eq(sp.diff(P(v,h),v),(2+t*(h*h-3*v*v))/(4*h))
    eq(sp.diff(P(v,h),h),v*(t*(v*v+h*h)-2)/(4*h*h))
    eq(sp.diff(P(v,h),t),v*(h*h-v*v)/(4*h))
    for i in (1,-1):
        g=K(i*v,h)
        eq(sp.diff(g,v)*B(i*v,h),i*(1-t*g*(h-2*i*v)))
        eq(sp.diff(g,h)*B(i*v,h),1-t*g*i*v)
        eq(sp.diff(g,t)*B(i*v,h),-g*i*v*(h-i*v))
        first,last=K(i*u,w),K(i*v,1)
        avg=(first+last)/2
        md=i*(u+v)/2
        du=(v-u)/(1-w)
        eq((last-first)/(1-w),
           (1-avg*t*md+i*(1-avg*t*((1+w)/2-2*md))*du)/((B(i*u,w)+B(i*v,1))/2))
        eq((P(i*v,1)-P(i*u,w))/(1-w),
           i*((t+(2-t*(u*u+u*v+v*v))/w)*(w+1)*du/2+t*(u+v)/2
              -(u*(2-t*u*u)+v*(2-t*v*v))/(2*w))/4)
        eq((K(i*u,h)-K(i*v,h))/(u-v),
           i*(1-t*(K(i*u,h)+K(i*v,h))/2*(h-i*(u+v)))/((B(i*u,h)+B(i*v,h))/2))
        # Last two votes, measured in the original scale.
        a=d+i*v
        f=B(i*v,d)
        eq(P(i*v,d)*(e-K(i*v,d))**2/e,e*a*f/(4*d)-a*a/(2*d)+a**3/(4*d*e*f))
        eq(sp.diff(a*f,v,2),-6*i*t*v)
        eq(2*P(i*v,d)*sp.diff(K(i*v,d),v),
           i*(1+i*v/d)*(1-t*K(i*v,d)*(d-2*i*v))/2)


def tensor(domain=((0,25,64),(169,256,256),(0,1,1))):
    """Clear the variance formula first. Convert power coefficients to Bernstein by affine shifts."""
    _,a,w,t=ring('a w t',ZZ)
    def branch(h,k,v):
        den=2+t*v*(h-v)
        X=(h+v)**2
        U=den**2-t*X
        T=k*k*den**2-X
        B=4*den**2*U-t*t*X*T
        A=(X*B+T*U**2).exquo(den**2)
        return (h+v)*den*A,B
    def pair(h,k):
        A,B=branch(h,k,a)
        C,D=branch(h,k,-a)
        return A*D+B*C,4*h*B*D
    n,m=pair(w,1)
    x,y=pair(1,w)
    F=4-t*(2-t+(10-4*t)*a*a)
    cleared=(64*(n*y-x*m)-(1-w*w)*F*m*y).exquo((1-w*w)*w)
    assert all(i%2==j%2==0 for i,j,k in cleared)
    power={(i//2,j//2,k):int(c) for (i,j,k),c in cleared.items()}
    degrees=tuple(max(p[i] for p in power) for i in range(3))
    for ax,(lo,hi,d) in enumerate(domain):
        n=degrees[ax]
        # Multiply by binom(n,j) d^n, a positive factor for each index.
        W={(k,j):d**(n-k)*sum(comb(k,q)*(hi-lo)**q*lo**(k-q)*comb(n-q,j-q)
                               for q in range(min(k,j)+1))
           for k,j in product(range(n+1),repeat=2)}
        nxt=Counter()
        for p,c in power.items():
            for j in range(n+1):
                nxt[p[:ax]+(j,)+p[ax+1:]]+=c*W[p[ax],j]
        power=nxt
    size=prod(d+1 for d in degrees)
    assert len(power)==size and min(power.values())>=0 and sum(c>0 for c in power.values())==2250
    assert degrees==(17,6,18)
    assert all((n==0)==(k==0 or (j==6 and k==1)) for (i,j,k),n in power.items())
    return degrees,2250,size-2250




@lru_cache(maxsize=None)
def score(seq,M,v=Q(0),lead=None):
    """State likelihoods under the two states, score measured by (rho-1/2)/M."""
    initial=2 if lead is not None else 0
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
        cc+=['n7/'+src,'-o',str(exe)]
        subprocess.run(cc,cwd=ROOT,capture_output=True,check=True)
        ans=subprocess.check_output([str(exe)],input='\n'.join(lines)+'\n',text=True).splitlines()
    assert len(lines)==len(ans)
    return [tuple(map(int,line.split())) for line in ans]


def encoded(vals,other):
    S=1<<26
    return ' '.join(f'{min(a,b)*S//1} {-(-max(a,b)*S//1)}' for a,b in zip(vals,other))


def direct():
    S=1<<26
    hits=Counter()
    for fifth in (True,False):
        samples=[]
        lines=[]
        for M,x,y,j in product((Q(1,11),Q(97,100)),(Q(1,10),HALF),(Q(3,5),Q(9,10)),range(2)):
            K=lambda v,d:(v+d)/(2+M*M*v*(d-v))
            u=K(K(x/2,y),1)
            for w in (u-Q(1,10**8),u,u+Q(1,10**8),Q(13,16),Q(7,8)):
                if not fifth and w>Q(13,16):continue
                if fifth:
                    c,d,e=(Q(9,20) if j else Q(1,6)),Q(19,20),Q(11,20)
                    mode=0
                    assert 15*e<=7*c+8*d
                else:
                    c,d,e=Q(19,20),Q(13,20),Q(2,5)
                    if j:c,d=d,c
                    mode=j
                vals=x,y,w,c,d,e,M*M
                lines.append(f'{mode} '+encoded(vals,vals))
                samples.append((vals,M))
                hits['w=u']+=int(w==u)
        rows=probe(lines,'q2last/probe_lo.cpp' if fifth else 'q2low/probe.cpp')
        for ((x,y,w,c,d,e,t),M),row in zip(samples,rows):
            s,h=sorted((w,y))
            A=x,y,1,w,c,d,e
            if fifth:
                B=x,s,h,1,d,e,c
                F=d,s,h,1,e,max(c,x),min(c,x)
                P=x,y,1,w,d,e,c
            else:
                D,C=max(c,d),min(c,d)
                B=x,s,h,1,D,C,e
                F=D,s,h,1,C,x,e
            A4,B4,F4=(score(order[:4],M) for order in (A,B,F))
            X,Y,Z=(score(order,M) for order in (A,B,F))
            base,old,boost,fine,prom,*extra,val=(Q(k,S) for k in row[:-1])
            assert base<=B4-A4 and boost<=F4-B4 and old>=X-A4 and val>=X
            assert fine<=Y-B4 and prom<=Z-F4
            if fifth:assert extra[0]<=score(P,M)-A4
            if row[-1]:
                hits['direct-win']+=1
                if max(Y,Z,score(P,M) if fifth else Y)<=X:
                    asc=sorted(A)
                    assert any(score(tuple(asc[int(i)] for i in word),M)>X
                               for word in ('3456','345621','245631','235641','346521'))
        hits['fifth' if fifth else 'last']=len(samples)
    return dict(hits)


def high():
    S=1<<26
    def coords(a):return (*a[:-1],a[-1]**2)
    def orders(a):
        i,j,k,l=sorted((1,2,4,5),key=lambda x:(a[x],x))
        u,b=(0,3) if a[0]>a[3] and a[0]>=Q(1,32) else (3,0)
        s,h=sorted((1,2),key=lambda x:a[x])
        return [(j,k,l,i,u,b),(i,k,l,j,u,b),(i,j,l,k,u,b),(4,s,h,5,u,b),
                (0,s,h,4,5,3),(0,s,h,3,4,5)]
    def value(a,role):
        u=tuple(a[k] for k in role)
        return 4*score((*u[:3],1,*u[3:]),a[6])-1
    def orig(a):
        x,y,w,c,d,e,M=a
        return 4*score((x,y,1,w,c,d,e),M)-1
    lines=[]
    tests=[]
    for base in ((42,73,88,38,94,58,80),(2,99,91,31,83,53,13)):
        a=tuple(Q(n,100) for n in base)
        assert 15*a[5]<7*a[3]+8*a[4]
        for k in range(7):
            other=list(a)
            other[k]+=Q(1,10**6)
            b=tuple(other)
            roles=orders(a)
            # Add an unsorted placement making vote three copy on agreement.
            for role in roles+[(1,2,5,4,3,0)]:
                lines.append(str(k)+' '+encoded(coords(a),coords(b))+' '+' '.join(map(str,role)))
                tests.append((k,a,b,role))
    for (k,a,b,role),row in zip(tests,probe(lines,'q2last/probe_hi.cpp')):
        vals=[Q(n,S) for n in row[:-1]]
        for u,f in enumerate([orig,lambda x:value(x,role)]):
            A,B=f(a),f(b)
            l,h=vals[2*u:2*u+2]
            dl,dh=vals[4+2*u:6+2*u]
            assert l<=A<=h and l<=B<=h
            assert dl<=(B-A)/(coords(b)[k]-coords(a)[k])<=dh
        for point in (a,b):
            swap=value(point,(0,1,2,3,4,5))
            incumbent=orig(point)
            assert vals[8]<=(swap-incumbent)/(1-point[2])<=vals[9]
            if row[-1]:
                assert swap>incumbent or max(value(point,r) for r in orders(point))>incumbent
    return len(tests)


def conditional():
    lines=[]
    targets=[]
    S=1<<24
    hits=Counter()
    for M,w,m in product((Q(1,11),Q(97,100)),(Q(13,16),Q(9,10),1-Q(1,10**10)),(0,2)):
        K=lambda v,d:(v+d)/(2+M*M*v*(d-v))
        for a in ((Q(1,4),K(Q(1,4),1)) if m else (Q(1,7),HALF)):
            r=K(K(-a,1),w)
            s=K(K(-K(a,1),w),Q(19,20))
            for c,d in ((Q(13,20),Q(19,20)),(Q(19,20),Q(13,20)),(r,Q(99,100)),(Q(19,20),s)):
                if min(c,d)<=HALF:continue
                for e in (Q(1,10**5),HALF):
                    old=score((1,w,c,d,e),M,a,m)
                    new=score((w,1,c,d,e),M,a,m)
                    assert new>old
                    targets.append(4*(new-old)/(1-w))
                    lines.append(' '.join(map(str,[m,*(u*S//1 for u in (a,w,c,d,M*M))])))
                    hits['lead'+str(m)]+=1
                    hits['fifth threshold']+=int(c==r)
                    hits['sixth threshold']+=int(d==s)
    rows=probe(lines,'q2weak/probe.cpp')
    for (q,),cap in zip(rows,targets):assert Q(q,S)<=cap
    return dict(hits)


def digest(p):
    with p.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def source(path):
    files=['five_last/witnesses.py','pair/rule.py','q4thirddirect/verify.cpp','seven_deep/verify.cpp',
           'six_positions/bounds.cpp','early_two/verify.cpp','v3third/acb.cpp','u7xy/verify.cpp',
           'u3weak/verify.cpp','t4zc/verify.cpp','t4zc/bonus.hpp','third_high5/high.cpp',
           'seven_twohigh/verify.cpp','seven_first/high.cpp','seven_first/low.cpp','six_front/verify.cpp',
           'six_front/direct.hpp','five_positions/fifth.cpp','six_midcopy/pair.py','q2weak/pair.py']
    for name in NAMES:
        suffixes=['README.md','check.py','run.sh']
        suffixes+=['probe_lo.cpp','probe_hi.cpp','low.cpp','high.cpp'] if name=='q2last' else ['probe.cpp','verify.cpp']
        files.extend(f'{name}/{s}' for s in suffixes)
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
    if name=='q2last':
        assert lines[:2]==[f'[PASS] q2last band {i} likelihood boxes 126' for i in range(2)]
        for line in lines[2:]:
            m=re.fullmatch(r'\[PASS\] q2last (\d+) visits (\d+) depth (\d+)',line)
            assert int(m[1]) not in out
            out[int(m[1])]=tuple(map(int,m.groups()[1:]))
        assert out=={8:(305242,31),9:(121534,28),10:(96808,24),11:(185509,24),
                     12:(609417,28),13:(2673651,33),14:(137913,25),15:(396259,34)}
    elif name=='q2low':
        assert re.fullmatch(r'\[PASS\] 240 likelihood boxes, 1440 component checks, [1-9]\d* strict boxes',lines[0])
        for line in lines[1:]:
            m=re.fullmatch(r'\[PASS\] q2low (\d+) (\d+) visits (\d+) depth (\d+)',line)
            key=int(m[1]),int(m[2])
            assert key not in out
            out[key]=tuple(map(int,m.groups()[2:]))
        assert out.keys()==set(product(range(8,13),range(2)))
        assert sum(n for n,d in out.values())==27212852 and max(d for n,d in out.values())==37
    elif name=='q2weak':
        assert lines[:3]==['[PASS] ordered pair from a biased prior, 2250 positive coefficients',
                           '[PASS] extended q2 pair region, 2250 positive coefficients',
                           '[PASS] q2 upper, 480 conditional secants, 130 copying thresholds, 264 increasing pairs']
        for line in lines[3:]:
            m=re.fullmatch(r'\[PASS\] weak opener lead(\d+) visits(\d+) leaves(\d+) depth(\d+)',line)
            assert int(m[1]) not in out
            out[int(m[1])]=tuple(map(int,m.groups()[1:]))
        assert out=={0:(1679663,839832,28),2:(7943199,3971600,34)}
        assert all(v==2*l-1 for v,l,h in out.values())
    return len(out),sum(r[0] for r in out.values()),max(r[-1] for r in out.values())


if __name__=='__main__':
    stage='rank and algebra'
    try:
        if not __debug__:raise RuntimeError
        identities()
        print('[PASS]',stage,ranks(),flush=True)
        for box in (((0,25,64),(169,256,256),(0,1,1)),((0,1,4),(1,4,4),(0,1,1))):
            stage='pair '+str(box)
            print('[PASS]',stage,tensor(box),flush=True)
        if len(sys.argv)>1:
            path=Path(sys.argv[1])
            stage='baseline files'
            print('[PASS]',stage,source(path),flush=True)
            for name in sys.argv[2:] or NAMES:
                stage='replay '+name
                print('[PASS]',stage,replay(path,name),flush=True)
        for func in (direct,high,conditional):
            stage=func.__name__
            print('[PASS]',stage,func(),flush=True)
    except Exception as e:
        import traceback
        print('[FAIL]',stage,type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
