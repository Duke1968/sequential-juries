"""Independent rank, symbolic, exact example and interval-driver checks for 60 to 44."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import permutations,product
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
JOBS=('r4third','r4first','r4middle','fortyfour')


def algebra():
    x,y,z,c,d,v,w,t,j,g,h,b,m,r=sp.symbols('x y z c d v w t j g h b m r')
    def eq(f,a):
        assert sp.cancel(f-a)==0
    D=lambda x,h:2+t*x*(h-x)
    K=lambda x,h:(h+x)/D(x,h)
    P=lambda x,h:(h+x)*D(x,h)/(4*h)
    M=lambda a,b:a+(b*b-a)*(1-t*a)**2/(4*(1-t*a)-t*t*a*(b*b-a))
    S=lambda v,w,d:(2-t*(d*d-d*(v+w)-v*w))/(D(v,d)*D(w,d))
    eq((K(x,h)-K(y,h))/(x-y),S(x,y,h))
    eq(sp.diff(K(x,h),x),sp.Rational(1,2)+(t*(3*x*x-h*h)-t*t*x*x*(h-x)**2/2)/D(x,h)**2)
    eq(sp.diff(M(x,h),x).subs(x,0),(12-4*t*h*h+t*t*h**4)/16)
    eq((M(x,c)-M(x,y))/(c-y),
       4*(1-t*x)**3*(c+y)/((4*(1-t*x)-t*t*x*(c*c-x))*(4*(1-t*x)-t*t*x*(y*y-x))))
    k=K(-x,1)
    E=c*D(-x,1)-1+x
    kp=sp.diff(k,x)
    ep=sp.diff(E,x)
    eq(sp.diff(k*E**2/(4*c),x,2),
       k*(ep+E*kp/k)**2/(2*c)+(kp+t*k*k)*E**2/(2*c*k*D(-x,1))-t*k*E)
    eq(sp.diff(P(v,h)*K(v,h),v,2),1/(2*h))
    eq((1-z)**2-x*(1-w)**2,(1-x)*(1-z*w)+(x*w-z)*(2-z-w))
    eq((1-v/2)*(4-v)**2-16*(1-v),v*v*(5-v/2))
    eq((c-v)**2/c-(d-w)**2/d,(c-d)*((c-v)/c+(d-w)/d-(c-v)*(d-w)/(c*d))
       +(w-v)*((c-v)/c+(d-w)/d))
    for i in [-1,1]:
        U=z+(1-x)*g
        R=(K(i*z,1)-K(i*U,x))/(1-x)
        eq(R,2*(1-t*U**2)/(D(i*U,1)*D(i*U,x))-i*g*S(i*z,i*U,1))
        eq(R,(2*(1-i*g)+t*(i*g*(x-z*U)-(z+g)*(z+U)))/(D(i*z,1)*D(i*U,x)))
        eq((P(i*z,1)-P(i*U,x))/(1-x),
           i*(t*(U/x)*(1+x+g*(z+U))-(U/x+g)*(2+t*(1-z*z)))/4)
        rate=(w-v)/(d-z)
        a,b=K(i*v,d),K(i*w,z)
        mean=(a+b)/2
        eq((b-a)/(d-z),(i*t*mean*(v+w)/2-1+i*rate*(1-t*mean*((z+d)/2-i*(v+w))))
           /((D(i*v,d)+D(i*w,z))/2))
        eq((P(i*w,z)-P(i*v,d))/(d-z),
           i*(v*(2-t*(v*v+z*d))/(z*d)+rate*(2+t*(z*z-v*v-v*w-w*w))/z)/4)
        eq((P(i*j*y,c)-P(i*j*y,y))/(c-y),-i*j*(2-t*((j*y)**2+y*c))/(4*c))
        A=(K(i*v,z)+K(i*w,1))/2
        E=i*(v+w)/2
        dp=(w-v)/(1-z)
        eq((K(i*w,1)-K(i*v,z))/(1-z),
           (1-A*t*E+i*(1-A*t*((z+1)/2-2*E))*dp)/((D(i*v,z)+D(i*w,1))/2))
        eq((P(i*w,1)-P(i*v,z))/(1-z),
           i*((t*(z+1)/2+(2-t*(v*v+v*w+w*w))*(z+1)/(2*z))*dp
              +t*(v+w)/2-(v*(2-t*v*v)+w*(2-t*w*w))/(2*z))/4)
        # Conditional descending pair.
        eq(sp.diff(P(i*v,h),h),-i*v*(2-t*(v*v+h*h))/(4*h*h))
        eq(P(i*v,h)*sp.diff(K(i*v,h),h),(1+i*v/h)*(1-t*v*v)/(2*D(i*v,h)))
        eq(P(i*v,h)*(c-K(i*v,h))**2/c,
           c*(h+i*v)*D(i*v,h)/(4*h)-(h+i*v)**2/(2*h)+(h+i*v)**3/(4*h*c*D(i*v,h)))
    assert Q(3,16)*(Q(16,13)+Q(16,29))>Q(1,4)
    assert Q(3,2)/(2+Q(1,16))**2>Q(2,3)/4
    assert (1+Q(11,24))/2<Q(13,16)

def partition():
    sets=[set() for _ in range(3)]
    for p in permutations('0123456'):
        i,j,z,q,*rem=p
        A,B,C=sorted(rem)
        suffix=tuple(rem)
        prefix=''.join(p[:4])
        case=0 if i<'4' and prefix[1:] in ('465','564') else (
            1 if i<'4' and prefix[1:]=='456' else (
            2 if max(i,j)<'4' and z+q in ('46','56') else -1))
        if case<0 or suffix not in ((C,B,A),(B,C,A)): continue
        if case==2 and z=='4' and rem[0]!=C: continue
        order=''.join(p)
        sets[0].add(order)
        if case==1 and i<'2': sets[1].add(order)
        elif case==2 and z=='5' and rem[0]==B: sets[2].add(order)
    assert list(map(len,sets))==[60,4,12]
    left=sets[0]-sets[1]-sets[2]
    assert len(left)==44
    assert Counter(p[1:4] if p[1]>='4' else p[2:4] for p in left)=={
        '465':8,'564':8,'456':4,'56':12,'46':12}
    orig={'2356410','2456310','3456210','3465210','3564210','4563210'}
    assert orig-left=={'4563210'}
    assert {p for p in left if p[1:4]=='456'}=={'2456130','2456310','3456120','3456210'}
    return len(left)


def score(seq,v=Q(0),margin=0,active=None):
    """Direct posterior likelihoods. With a nonzero initial bias start after two ballots."""
    offset=7-len(seq) if v else 0
    def go(p,q,i,j):
        if i==4:return p
        if j==4:return q
        n=i+j-offset
        if n==len(seq):return max(p,q)
        d=seq[n]
        u=(p-q)/(p+q)
        if abs(u)>=d:return go(p,q,i+(u>0),j+(u<0))
        if active is not None:active.add(n)
        c=(1+u/d)/2
        g=(d*d-u*u)/(4*d)
        a=p*(c+g)
        b=q*(c-g)
        return go(a,b,i+1,j)+go(p-a,q-b,i,j+1)
    return go((1+v)/2,(1-v)/2,(offset+margin)//2,(offset-margin)//2)


def scan(row,D,top,check6):
    """All 7! scores at 224 fractional bits, with a proved absolute-error guard."""
    S=1<<224
    L=1+(4*D+min(row)-1)//min(row)
    error=128*sum(L**n for n in range(7))
    assert error*10**30<S
    def run(p,q,i,j):
        if i==4:return p,p
        if j==4:return q,q
        n=i+j
        if n==7 or p+q==0:return max(p,q),max(p,q)
        h=perm[n]
        u=D*(p-q)
        v=h*(p+q)
        if abs(u)>=v:
            a,b=run(p,q,i+(u>0),j+(u<0))
        else:
            mid=2*D*v*(v+u)
            w=h*(v*v-u*u)
            den=4*D*v*v
            x=p*(mid+w)//den
            y=q*(mid-w)//den
            f,g=run(x,y,i+1,j)
            m,k=run(p-x,q-y,i,j+1)
            a,b=f+m,g+k
        return a,max(p,q) if n==6 else b
    rival=best6=0
    for idx in permutations(range(7)):
        perm=tuple(row[i] for i in idx)
        a,b=run(S//2,S//2,0,0)
        if idx==tuple(map(int,top)):win=a
        else:rival=max(a,rival)
        best6=max(best6,b)
    assert win>rival+2*error
    if check6:assert win>best6+2*error
    exact=score(tuple(Q(row[int(i)],D) for i in top))
    assert abs(win-exact*S)<=error


def examples():
    scan((5,6,9,10,15,18,20),50,'2456310',False)
    cases=[
        ((290,291,400,402,626,627,1000),100000,'2456130',['3456120'],Q(26,10**9),'2456310'),
        ((3190,3192,3984,3990,6154,6155,10000),1000000,'2456130',['3456120'],Q(5,10**10),'2456310'),
        ((2667,2735,2798,2801,7244,7247,10000),23000,'2456130',['2456310','3456210'],Q(18,10**7),'3456120'),
        ((140,150,370,380,742,980,1000),10000,'2465310',['3465120','3465210'],Q(1,10**6),'2456310'),
        ((331,1050,1954,1955,9695,9743,10000),100000,'2465130',['3465120'],Q(19,10**10),'3465210'),
        ((11,18,19,20,85,99,100),1000,'2564310',['2546310'],Q(27,10**6),'3456210')]
    for n,(row,D,old,lost,gap,top) in enumerate(cases):
        val=lambda word:tuple(Q(row[int(i)],D) for i in word)
        assert 2*row[3]<=row[-1]<2*row[4]
        flags=set()
        best=score(val(old),active=flags)
        assert len(flags)==7 and score(val(top))>best
        assert all(score(val(o))+gap<best for o in lost)
        K=lambda a,b:(a+b)/(2+a*(b-a))
        if n<3:
            x,y,H,M,b,c,a=val(old)
            assert 13*H>8*M and b>K(-K(K(-x/2,y),H),M)
            if n==1:assert 5*b==4*c
            scan(row,D,top,True)
        else:
            x,y,M,w=val(old)[:4]
            assert 3*y>2*M and 16*w>13*M
            assert 24*K(x/2,y)>11*M or 3*K(-x/2,y)>M
    return len(cases)+1

def first_tests():
    hits=Counter()
    for M,y,c in product((Q(1,17),Q(3,4),Q(999,1000)),(Q(11,20),Q(9,10)),
                         (Q(1,16),Q(3,32),Q(3,8),HALF)):
        H=(1+y)/2
        K=lambda v,d:(d+v)/(2+M*M*v*(d-v))
        for x in (c/10,c/8,c/3):
            r=K(-K(K(-x/2,y),H),1)
            for b in dict.fromkeys((r,c/2,69*c/100,7*c/8)):
                if not x<b<c:continue
                a=(x+b)/2
                value=lambda order:score(tuple(M*s for s in order))
                old=value((x,y,H,1,c,b,a))
                assert value((b,y,H,1,c,x,a))>old
                hits['descending']+=1
                alt=value((x,y,H,1,b,c,a))
                if b<=r:
                    assert old>=alt
                    hits['b=r']+=int(b==r)
                if b>r and 100*b<=69*c and 8*x>=c:
                    assert old>alt
                    hits['sort']+=1
                if b>r and (100*b>=69*c or 8*x<=c):
                    assert value((c,y,H,1,b,x,a))>alt
                    hits['exchange']+=1
    assert all(hits[k] for k in ('descending','b=r','sort','exchange'))
    return dict(hits)


def probe(lines,flags,src=None):
    with TemporaryDirectory() as d:
        exe=Path(d)/'probe'
        cc=[os.environ.get('CXX','c++'),'-std=c++17','-I.','-O1','-ftrapv']
        if shutil.which('xcrun'):
            sdk=subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
            cc+=['-isystem',sdk+'/usr/include/c++/v1']
        cc+=['-o',str(exe),*flags]
        subprocess.run(cc,cwd=ROOT,input=src,text=True,capture_output=True,check=True)
        ans=subprocess.check_output([str(exe)],input='\n'.join(lines)+'\n',text=True).splitlines()
    assert len(lines)==len(ans)
    return [tuple(map(int,line.split())) for line in ans]


def third_tests():
    lines=[]
    samples=[]
    for w,y,m in product((5001,7500,8125),(5300,7199,9800),(87,8800,9999)):
        if 3*max(w,y)<=20000:continue
        x,a,b,c=4100,1032,2524,3702
        order=x,y,w,a,c,b
        lines.append(' '.join(map(str,(*order,m*m))))
        samples.append((tuple(Q(u,10000) for u in order),Q(m,10000)))
    for ((x,y,w,a,c,b),M),row in zip(samples,probe(lines,['n7/r4third/probe.cpp'])):
        def val(*order):
            return score(tuple(M*d for d in order))
        v=val(x,y,1,w)
        old=val(x,y,1,w,c,b,a)
        other=val(x,y,1,w,b,c,a)
        new=(x,min(y,w),max(y,w),1)
        u=val(*new)
        fresh=val(*new,c,b,a)
        G,A,B,L=(M*q/(1<<26) for q in row)
        assert G<=u-v and A>=old-v and B>=other-v and L<=fresh-u
        assert fresh>max(old,other)

    cpp=r'''
#define N7_TWOHIGH_PROBE
#include "n7/seven_twohigh/verify.cpp"
#include <iostream>
int main(){
    int m;
    while(std::cin>>m){
        Box b;
        for(auto &v:b)std::cin>>v.l>>v.h;
        std::cout<<Exchange{}.check4(b,m)<<"\n";
    }
}'''
    boxes=[]
    lines=[]
    S=1<<24
    for M,w,v,flip in product((Q(1,20),Q(99,100)),(Q(13,16),Q(999,1000)),
                                (Q(1,4),Q(5,16),Q(1,3),Q(7,16),Q(11,24)),(False,True)):
        m=2 if v>Q(1,3) else 0
        a,b,c=Q(1,12),Q(1,3),HALF
        tail=(b,c,a) if flip else (c,b,a)
        lines.append(str(m)+' '+' '.join(f'{u*S//1} {-(-u*S//1)}' for u in (v,w,M*M,*tail)))
        boxes.append((M,w,v,m,tail))
    for box,(lower,) in zip(boxes,probe(lines,['-x','c++','-'],cpp)):
        M,w,v,m,tail=box
        old=score(tuple(u*M for u in (1,w,*tail)),v*M,m)
        new=score(tuple(u*M for u in (w,1,*tail)),v*M,m)
        assert new>old and 2*(new-old)>=M*(1-w)*lower/S
    return len(samples),len(boxes)


def middle_tests():
    S=1<<26
    lines=[]
    boxes=[]
    for M,y,j,c in product((Q(1,19),Q(99,100)),(Q(1,16),Q(1,8),Q(1,4),Q(3,8),HALF),
                            (Q(1,4),HALF,Q(1)),(Q(500001,10**6),Q(4,5))):
        x=2*j*y
        if x>HALF:continue
        H=(1+c)/2
        K=lambda v,d:(d+v)/(2+M*M*v*(d-v))
        r=K(-K(K(-x/2,y),H),1)
        for b in (r,(r+HALF)/2):
            a=Q(9,10)*b
            vals=(j,y,H,b,c,a,M*M)
            lines.append('2 '+' '.join(str(u*S//1) for u in vals))
            boxes.append((vals,M,r))
    cnt=Counter()
    ans=probe(lines,['-DR4MIDDLE_SAMPLE','n7/r4middle/verify.cpp'])
    for (vals,M,r),(lower,*edges) in zip(boxes,ans):
        assert all(l<=S*u<=h for u,l,h in zip(vals,edges[::2],edges[1::2]))
        j,y,H,b,c,a,_=vals
        x=2*j*y
        old=score(tuple(u*M for u in (x,y,H,1,b,c,a)))
        new=score(tuple(u*M for u in (x,c,H,1,b,y,a)))
        assert new>old and 4*(new-old)>=M*(c-y)*lower/S
        cnt['j=1']+=int(j==1)
        cnt['a>y']+=int(a>y)
        cnt['b=r']+=int(b==r)
        if b==r:
            sorted_end=score(tuple(u*M for u in (x,y,H,1,c,b,a)))
            assert sorted_end>=old
    return len(boxes),dict(cnt)

def sha(path):
    with path.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def source(path):
    paths=['core/'+s+'.py' for s in ('exact','select_order','six_pool','copy_slots')]
    paths+=['pair/rule.py','five_last/witnesses.py','seven_first/high.cpp','seven_first/low.cpp',
            'five_positions/fifth.cpp','six_positions/bounds.cpp','six_front/verify.cpp',
            'early_two/verify.cpp','seven_deep/verify.cpp','seven_twohigh/verify.cpp',
            'q4thirddirect/verify.cpp','first_d_below/verify.cpp','low_b_below/tied.cpp',
            'first_b_close/bca.cpp','q4zd/verify.cpp','six_zd/verify.cpp']
    paths+=['sorted_three/'+s+'.md' for s in ('README','slopes','pair','triple')]
    for name,extras in [
            ('r4third','check.py check_exchange.py obstructions.py verify.cpp exchange.cpp probe.cpp run.sh'),
            ('r4first','check.py descending.md descending.cpp distance.cpp other.md other.cpp sorting.md sorting.cpp run.sh'),
            ('r4middle','check.py verify.cpp exchange.md run.sh'),
            ('fortyfour','rivals.md rivals.py')]:
        paths.extend(f'{name}/{s}' for s in ['README.md',*extras.split()])
    archive=path/'initial'/'baseline.zip'
    assert sha(archive)==SHA
    with zipfile.ZipFile(archive) as z:
        for f in paths:
            with z.open('n7/'+f) as h:
                assert sha(ROOT/'n7'/f)==file_digest(h,'sha256').hexdigest(),f
    return len(paths)


def replay(path,name):
    assert name in JOBS
    py=name=='fortyfour'
    folder=path/('pyextra01' if py else 'full01')/(name+('--rivals' if py else '--run'))
    driver='n7/'+name+('/rivals.py' if py else '/run.sh')
    with (folder/'result.json').open() as f:
        r=json.load(f)
    assert r['exit_code']==0 and r['source_sha256']==SHA
    assert r['driver_sha256']==sha(ROOT/driver) and r['log_sha256']==sha(folder/'replay.log')
    assert r['command'].endswith(' -B '+driver) if py else r['command']=='sh '+driver
    assert r['result'] in {'PASS','EXECUTED','PANELS'}
    with (folder/'replay.log').open() as f:
        lines=[]
        for line in f:
            assert '[FAIL]' not in line
            if line.startswith('[PASS]'):lines.append(line.strip()[7:])
    assert ['[PASS] '+s for s in lines]==r['evidence']
    if py:
        assert lines==[f'2456130 comparison {j+1} unique winner {p} B7>B6'
                       for j,p in enumerate(['2456310','2456310','3456120'])]
        return 3,0
    def read(regex,rows):
        out={}
        for line in rows:
            match=re.fullmatch(regex,line)
            assert match and int(match[1]) not in out
            out[int(match[1])]=tuple(map(int,match.groups()[1:]))
        return out
    if name=='r4third':
        # 150 profiles, with both (c,b,a) and (b,c,a) tested on each.
        assert lines[:2]==['three strict, fully informative exchange obstructions',
                           f'exact extension comparisons {150*2}']
        a=read(r'exchange extension (\d+) visits (\d+) depth (\d+)',lines[2:5])
        assert a=={0:(3515659,30),1:(1987939,30),2:(4563556,31)}
        assert lines[5]=='score and bound checks 488, including 112 with x>c'
        b=read(r'low successor (\d+) visits (\d+) leaves (\d+) depth (\d+)',lines[6:])
        assert b=={0:(71487467,35743734,48),1:(34108463,17054232,35)}
        return 5,sum(a[k][0] for k in a)+sum(b[k][0] for k in b)
    if name=='r4middle':
        assert re.fullmatch(r'\d+ exact secants including [1-9]\d* with a>y, [1-9]\d* with x>y and [1-9]\d* with x=2y, [1-9]\d* sorting checks at the tie threshold',lines[0])
        a=read(r'panel (\d+) visits (\d+) accepted (\d+) depth (\d+)',lines[1:])
        assert set(a)==set(range(32))
        n,s,d=zip(*a.values())
        assert (sum(n),sum(s),max(d))==(4835925,2417635,28)
        return 32,sum(n)
    assert lines[:5]==[
        'unique 2456310, descending exchanges 1934 strict sorts 260 copy thresholds 214 other exchanges 412',
        'curvature visits 2409 leaves 1205 depth 22',
        'descending visits 13702361 leaves 6851187 depth 36',
        'distance visits91892 leaves45385 depth66',
        'sorting visits 41512 leaves 20778 depth 11 cells 8309807']
    a=read(r'other slab (\d+) visits (\d+) leaves (\d+) depth (\d+)',lines[5:])
    assert set(a)==set(range(4,16))
    n,s,d=zip(*(a[k] for k in range(4,12)))
    assert (sum(n),sum(s),max(d))==(65050406,32504535,38)
    assert [a[k] for k in range(12,16)]==[
        (21507047,10752859,33),(29745101,14871790,34),(28951618,14474912,35),(23079274,11538658,35)]
    return 16,2409+13702361+91892+41512+sum(item[0] for item in a.values())


if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    stage='inputs'
    try:
        for fn in (partition,algebra,examples,first_tests,third_tests,middle_tests):
            stage=fn.__name__
            print('[PASS]',stage,fn() or 'identities',flush=True)
        if len(sys.argv)>1:
            stage='archive'
            path=Path(sys.argv[1])
            print('[PASS] source digests',source(path))
            for stage in sys.argv[2:] or JOBS:
                print('[PASS]',stage,'markers, visits',*replay(path,stage))
    except Exception as e:
        import traceback
        print('[FAIL]',stage,type(e).__name__,'line',traceback.extract_tb(e.__traceback__)[-1].lineno)
        sys.exit(1)
