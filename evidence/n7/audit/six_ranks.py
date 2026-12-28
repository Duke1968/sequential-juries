"""Independent derivations, rank partition, copying slots and optional receipt."""
import argparse
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path
import json
import re
import sys
import sympy as S

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'n7/core'))
from copy_slots import expand, informative, placements


def algebra():
    b,c,h,s,z,v,u,t,r,w=S.symbols('b c h s z v u t r w')
    D=lambda x,y:2+x*(y-x)
    p=lambda x,y:(y+x)*D(x,y)/(4*y)
    K=lambda x,y:(y+x)/D(x,y)
    n=0
    def eq(f,g):
        nonlocal n
        assert S.cancel(f-g)==0
        n+=1
    eq(p(v,h)*(K(v,h)-v),(h*h-v*v)*(1-v*v)/(4*h))
    eq(p(-v,h)*(K(-v,h)+v),(h*h-v*v)*(1-v*v)/(4*h))
    inc=(h*h-r*r)*(1-r*r)**2/((2-r*r)**2-r*r*h*h)
    eq((K(r,h)-r)*(K(-r,h)+r),inc)
    eq((c+r)**2-p(r,h)*(c+K(r,h))**2,p(-r,h)*(c-K(-r,h))**2-inc)
    eq(p(-r,h)/inc,1/((K(r,h)+K(-r,h))*(K(-r,h)+r)))
    eq(((b*D(-u,t)+t-u)/(t+u)).diff(t),2*(u-b)/(t+u)**2)
    d=D(s,b)
    phi=p(s,b)*(c-K(s,b))**2/(4*c)
    eq((phi/(b+s)).diff(s),(c*d-b-s)*((b-2*s)*(c*d+b+s)-2*d)/(16*b*c*d*d))
    eq(4*t*p(-u,t)/(t*t-u*u),(b*D(-u,t)+t-u)/(t+u)/(b+K(-u,t)))
    # Unanimous multiplication and the two opening tangents in sixstrong/trio.
    eq(p(v,b)*K(v,b)/v,(b+v)**2/(4*b*v))
    for i in (1,-1):
        q=p(i*v,b)
        eq(q-v*q.diff(v),(b+i*v**3)/(2*b))
        H=q*K(i*v,b)
        eq(H-v*H.diff(v),(b*b-v*v)/(4*b))
    eq(p(v,b)*K(v,b).diff(v),K(v,b)*(2-b*b+2*b*v+v*v)/(4*b))
    # Normalization of the tied-ballot criterion in units of d.
    J=lambda x:(x*x-r*r)*(1-t*r*r)**2/((2-t*r*r)**2-t*t*r*r*x*x)
    eq(s/(1-s)*((1-r)**2+J(s)-(s-r)**2/s-J(1)/s),
       s-r*r-(J(1)-s*J(s))/(1-s))
    eq((3-r*r)*(1-t*r*r)**2-(1-r*r)*(2-t*r*r)**2,
       3*r*r-1-2*t*r*r*(1+r*r)+2*t*t*r**4)
    F=J(s)*s/(s-w)**2
    eq(F.diff(s)/F,2*t*t*r*r*s/((2-t*r*r)**2-t*t*r*r*s*s)
       +1/s+2*(r*r-s*w)/((s*s-r*r)*(s-w)))
    return n


def rank_partition():
    projected=Counter()
    counts=Counter()
    for p in permutations(range(7)):
        a=p[6]
        if not 0<a<min(p[3:6]):continue
        q=tuple(i-int(i>a) for i in p[:6])
        projected[q]+=1
        counts[a]+=1
        assert q[3:6]==tuple(i-1 for i in p[3:6])
        assert q.index(5)==p.index(6) and q.index(4)==p.index(5)
    assert counts=={1:360,2:144,3:36}
    words={p for p in permutations(range(6)) if p.index(0)<3}
    assert set(projected)==words
    left={p for p in words if p[5]>min(p[3],p[4])}
    assert len(left)==240 and sum(projected[p] for p in left)==360
    # Extract only the two initializer lists from the actual C++ driver.
    with (ROOT/'n7/six_all/verify.cpp').open() as src:
        rows=[line for no,line in enumerate(src,1) if no in (68,107,108)]
    def parse(s):return [tuple(map(int,q.split(','))) for q in re.findall(r'\{([0-5](?:,[0-5]){5})\}',s)]
    pool=parse(rows[0])
    slow=parse(''.join(rows[1:]))
    assert len(slow)==len(set(slow))==5 and set(slow)<=left
    assert len(left-set(slow))==235
    assert {''.join(map(str,p)) for p in pool}=={'234510','134520','124530','235410','245310','345210'}
    return sum(p.index(5) in (2,3) for p in left)


def likelihood(seq,Y=Q(1,2),N=Q(1,2),yes=0,no=0):
    """Independent branch masses under the two states, exact terminal score."""
    seen=set()
    eq_count=0
    def walk(k,A,B,i,j):
        nonlocal eq_count
        if k==len(seq) or max(i,j)>=4:return max(A,B)
        h=seq[k]
        v=(A-B)/(A+B)
        if abs(v)==h:eq_count+=1
        if abs(v)>=h:return walk(k+1,A,B,i+(v>0),j+(v<0))
        seen.add(k)
        cut=-v/h
        base=(1-cut)/2
        tilt=h*(1-cut*cut)/4
        a=A*(base+tilt)
        b=B*(base-tilt)
        return walk(k+1,a,b,i+1,j)+walk(k+1,A-a,B-b,i,j+1)
    return walk(0,Y,N,yes,no),seen,eq_count


def mixtures():
    def value(seq,v,y,n):return likelihood(seq,(1+v)/2,(1-v)/2,y,n)[0]
    tests=0
    # Conditional tests bound the old order through six, without a seventh gain.
    for h,a,b,c in [(Q(1,8),Q(1,4),Q(3,8),Q(7,8)),(Q(1,5),Q(1,3),Q(5,6),Q(1,2))]:
        for u in (Q(0),h/2,7*h/8):
            L=a*(h*h-u*u)/(h*(a*a-u*u))
            for v in [-u,h/2,h,a,b,c]:
                if abs(v)<u:continue
                new=L*value([a,b,c,h],v,2,1)+(1-L)*value([b,c,a,h],v,2,1)
                old=value([h,b,c],v,2,1)
                assert new>=old and (new>old or abs(v)>=h)
                tests+=1
    for x,y,z,H in [([10,4,1,8],2,5,13),([7,1,8,2],4,5,12)]:
        a,b,c=[Q(i,14) for i in (y,z,H)]
        pre=[Q(i,14) for i in x]
        old,seen,_=likelihood(pre+[a,c,b])
        assert 4 in seen and 6 not in seen
        first=likelihood(pre+[c,b,a])[0]
        second=likelihood(pre+[b,c,a])[0]
        assert first>old>second if y==2 else second>old>first
    return tests


def slots():
    tested=equal=0
    for k in (4,5,6,7):
        for shift in (-1,0,1):
            vals=tuple(Q(i,200) for i in ([2,5,40+shift][k-4:]+[80+9*j for j in range(k)]))
            digits='0123456'
            p=digits[-k:]
            score,active,_=likelihood([vals[int(i)] for i in p])
            assert len(active)==k
            direct=set()
            for chosen in combinations(range(1,7),k-1):
                target={0,*chosen}
                for cp in permutations(digits[:-k]):
                    P=iter(p)
                    A=iter(cp)
                    word=''.join(next(P) if i in target else next(A) for i in range(7))
                    actual,seen,eq=likelihood([vals[int(i)] for i in word])
                    assert informative(vals,word)==''.join(word[i] for i in sorted(seen))
                    if actual==score and seen==target:direct.add(word)
                    tested+=1
                    equal+=eq
            expanded=list(expand(vals,p))
            assert set(expanded)==direct and len(expanded)==len(direct)
            count=sum(prod(sum(x<=r for x in vals[:7-k])-i for i,r in enumerate(sorted(lim)))
                      for _,lim in placements(vals,p))
            assert count==len(direct)
    assert equal
    return tested,equal


def receipt(root):
    folder=root/'six_all--run'
    rec=json.loads((folder/'result.json').read_text())
    assert rec['exit_code']==0 and rec['result'] in {'PASS','PANELS','EXECUTED'}
    assert rec['source_sha256']=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
    assert rec['command']=='sh n7/six_all/run.sh'
    assert rec['driver_sha256']==sha256((ROOT/'n7/six_all/run.sh').read_bytes()).hexdigest()
    log=(folder/'replay.log').read_bytes()
    assert rec['log_sha256']==sha256(log).hexdigest() and b'[FAIL]' not in log
    lines=[s.strip() for s in log.decode().splitlines() if s.startswith('[PASS]')]
    assert lines==rec['evidence']
    check_rank_lines(lines)

def check_rank_lines(lines):
    assert len(lines)==7
    assert lines[6]==('[PASS] 30 full rank and truncation scans, 96 global maximizers, '
                      '11 interleavings with an interior copier, all four lengths')
    for i,s in enumerate(lines[:6]):
        j,n,v,a,b,d=map(int,re.findall(r'\d+',s))
        assert j==i and n==(235 if i==0 else 1) and v==2*a-1
        assert v==[3291915,4890827,67065749,9195713,17067637,2376863][j]
        assert d==[42,35,42,42,42,42][j] and v<=b<=2*n*v


if __name__=='__main__':
    if not __debug__:raise SystemExit('[FAIL] assertions disabled')
    parser=argparse.ArgumentParser()
    parser.add_argument('--replay',type=Path)
    arg=parser.parse_args()
    try:
        n=algebra()
        m=rank_partition()
        a=mixtures()
        count,eq=slots()
        if arg.replay:receipt(arg.replay)
        print(f'[PASS] {n} identities, 5040 to 540 to 360 words, 240 retained projections, {m} position-filtered, '
              f'{a} mixtures, {count} interleavings, {eq} copying equalities'
              +(', six traversal records' if arg.replay else ''))
    except Exception as exc:
        import traceback
        print('[FAIL]',type(exc).__name__,[p.lineno for p in traceback.extract_tb(exc.__traceback__)][-2:])
        raise SystemExit(1)
