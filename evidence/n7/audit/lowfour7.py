"""Exact checks for seven_lowfour and seven_midlows. No large traversals."""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import permutations, product
from math import floor, ceil
from pathlib import Path
from tempfile import TemporaryDirectory
from sympy import cancel, symbols, together

ROOT = Path(__file__).resolve().parents[2]
SHA = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
S = 1<<24
CUTS = ('seven_lowfour','seven_midlows')


def K(v,h,t):
    return (h+v)/(2+t*v*(h-v))


def zero(x):
    assert cancel(together(x))==0


def identities():
    X,t,z,h,v = symbols('X t z h v')
    def D(h): return (2-t*X)**2-t*t*h*h*X
    def M(h): return X+(h*h-X)*(1-t*X)**2/D(h)
    y = t*X
    L = 4*(1-y)**3/(D(1)*D(z))
    zero(M(1)-M(z)-(1-z*z)*L)
    zero((1+M(z))-(z+M(1)/z)-(1-z)*(1-M(1)/z-(1+z)*L))
    zero(D(h)-4*(1-y)*(1-y/4)-y*(1-t*h*h))
    zero((1-y/2)*(1-y/4)**2-(1-y)-y*y*(10-y)/32)
    zero((1-y/2)*(1-y/4)-(1-y)-y*(2+y)/8)
    zero(M(h).diff(X).subs(X,0)-(Q(3,4)-t*h*h/4+t*t*h**4/16))
    zero(4*(1-y)-D(h)-y*t*(h*h-X))
    k = K(v,h,t)
    den = (2+t*v*(h-v))**2
    zero(den*k.diff(v)-2-t*(2*h*v+v*v-h*h))
    zero(den*k.diff(h)-2*(1-t*v*v))
    zero(den*k.diff(t)+(v+h)*v*(h-v))
    assert K(Q(1,8),1,1)==Q(8,15)
    assert K(Q(8,15),Q(5,6),1)==Q(205,324)>Q(5,8)
    assert [1-Q(7,16)/z-(1+z)/4 for z in [Q(5,6),Q(1)]]==[Q(1,60),Q(1,16)]
    # Independent sign proof for the first-pair moment when the larger voter is first.
    r = symbols('r')
    # X is the squared input, t is measured in units of the larger voter.
    gain = M(1).subs(X,r*r/4)-M(r).subs(X,Q(1,4))
    A = (8-t)**2-4*t*t*r*r
    B = (8-t*r*r)**2-4*t*t*r*r
    u = r*r
    lower = (1+r)*(1-t*(1+(1-t)*u)/4)/16
    H = (4*u**4*t**3*(t-1)+u**3*t*(64-35*t*t-17*t**3)
         +u**2*(4*t**4-35*t**3+284*t*t-384*t-256)
         +u*(1792-384*t-4*t**3)+64*t-256)
    zero(64*A*B*(gain-(1-r)*lower)-t*t*(1-r*r)*H)
    assert min(-644*u*u+1404*u-256 for u in [Q(1,4),Q(1)])>0


def combinatorics():
    counts = [0,0,0]
    for x,z,w,c,d,e in permutations(range(6)):
        if d<e: continue
        H = max(w,c,d)
        J = max(e,min(w,max(c,d)),min(c,d))
        L = max(min(w,c,d),min(e,c),min(e,w))
        O = min(w,c,e)
        assert [H,J,L,O]==sorted([w,c,d,e],reverse=True)
        r,s = sorted([x,z])
        a,u,h = min(r,H),min(max(r,H),s),max(s,H)
        assert [a,u,h]==sorted([x,z,H])
        assert sorted([a,u,h,6,J,L,O])==list(range(7))
        if w<z:
            counts[0 if d<c else 1 if e<c else 2]+=1
    assert counts==[60]*3
    live = {}
    for signs in product([1,-1],repeat=6):
        votes,fav,m = [1],1,1
        for j in signs:
            n = len(votes)
            assert (n+abs(m)>=8)==(max(votes.count(1),votes.count(-1))>=4)
            if n+abs(m)>=8: break
            fav *= j
            votes.append(fav)
            m = 1+j*m
            assert m==fav*sum(votes)
            if n==2: live[tuple(signs[:2])] = m
        assert max(votes.count(1),votes.count(-1))==4
    assert live=={(1,1):3,(1,-1):-1,(-1,1):1,(-1,-1):1}


def likelihood(seq,p,n):
    """Expected maximum conditional state mass at decision or truncation."""
    def rec(i,a,u,w):
        if i==n or a==4 or i-a==4:
            return max(u,w)
        h = seq[i]*p
        v = (w-u)/((u+w)*h)
        if v>=1: return rec(i+1,a,u,w)
        if v<=-1: return rec(i+1,a+1,u,w)
        b = (1-v)/2
        d = h*(1-v*v)/4
        return rec(i+1,a+1,u*(b+d),w*(b-d))+rec(i+1,a,u*(1-b-d),w*(1-b+d))
    return (rec(0,0,Q(1,2),Q(1,2))-Q(1,2))/p


def cases():
    for p in [Q(1,99),Q(2,3),Q(999,1000)]:
        t = p*p
        for x,z in [(Q('.31'),Q('.91')),(Q('.94'),Q('.85'))]:
            U = K(x/2,1,t)
            cut = K(-U,z,t)
            interior = Q(1,4) if cut<Q(1,4) else (cut+Q(1,2))/2
            for w in [cut,interior,Q(1,2),Q(5,8)]:
                for s,(c,d,e) in enumerate([(Q('.97'),Q('.72'),Q('.23')),
                                            (Q('.47'),Q('.76'),Q('.19')),
                                            (Q('.27'),Q('.78'),Q('.39'))]):
                    old = [x,Q(1),z,w,c,d,e]
                    assert len(set(old))==7 and z>U+Q(1,16)
                    assert w>=cut and w<K(U,z,t)
                    H,J,L,O = sorted([w,c,d,e],reverse=True)
                    new = sorted([x,z,H])+[Q(1),J,L,O]
                    a,b = likelihood(old,p,3), likelihood(new,p,4)
                    G = likelihood(old,p,7)-a
                    R = likelihood(new,p,7)-b
                    assert b>a and min(G,R)>=0
                    args = [s]
                    for num in [x,z,w,c,d,e,t]:
                        args.extend((floor(S*num),ceil(S*num)))
                    yield ' '.join(map(str,args)),(b-a,G,R)


def component_probe():
    # Compile the common preprocessor probe only. Never call the traversal entry point.
    records = list(cases())
    assert len(records)==72
    with TemporaryDirectory() as d:
        binary = Path(d)/'small'
        cc = [os.environ.get('CXX','c++'),'-std=c++17','-O1','-ftrapv','-DLOWFOUR_CHECK']
        if shutil.which('xcrun'):
            sdk = subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
            cc.extend(['-isystem',sdk+'/usr/include/c++/v1'])
        subprocess.run(cc+['n7/seven_midlows/verify.cpp','-o',str(binary)],cwd=ROOT,check=True)
        rows = subprocess.check_output([str(binary)],input='\n'.join(a for a,b in records)+'\n',text=True)
    assert len(rows.splitlines())==len(records)
    for row,(_,values) in zip(rows.splitlines(),records):
        assert row!='skip'
        base,old,cap,extra = (Q(int(i),4*S) for i in row.split())
        assert base<=values[0] and old>=values[1] and cap>=values[1] and extra<=values[2]


def baseline(path):
    names = {CUTS[0]:['insertion.md'],CUTS[1]:['counts.tsv','audit.py','audit.md','joint_check.py']}
    deps = ['seven_adjacent/verify.cpp','seven_moment/moment.hpp','seven_first/high.cpp',
            'seven_first/low.cpp','six_front/verify.cpp','five_positions/fifth.cpp',
            'seven_deep/verify.cpp','six_positions/bounds.cpp','early_two/verify.cpp',
            'core/exact.py']
    for name,extra in names.items():
        deps.extend(name+'/'+s for s in ['verify.cpp','README.md','coverage.md','run.sh','check.py']+extra)
    archive = path/'initial'/'baseline.zip'
    with archive.open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()==SHA
    with zipfile.ZipFile(archive) as z:
        for file in deps:
            with z.open('n7/'+file) as s,(ROOT/'n7'/file).open('rb') as f:
                assert file_digest(s,'sha256').digest()==file_digest(f,'sha256').digest(),file
        kernels = []
        for name in CUTS:
            with z.open('n7/'+name+'/verify.cpp') as f:
                import hashlib
                data = hashlib.sha256()
                for line in f:
                    if line.startswith(b'I calls='): break
                    data.update(line)
                kernels.append(data.digest())
        assert kernels[0]==kernels[1]
    assert len(deps)==25


def panels(path):
    low = {
        (0,0):(150905946,69630279,47), (1,0):(9552225,4664987,36), (2,0):(4136141,2024297,36),
        (0,1):(310743153,144589629,49),(1,1):(73459595,35762360,45),(2,1):(23927398,11714861,42)}
    with (ROOT/'n7/seven_midlows/counts.tsv').open() as src:
        rev = [tuple(map(int,record)) for record in list(csv.reader(src,delimiter='\t'))[1:]]
    mid = {row[:2]:row[2:] for row in rev}
    assert set(mid)==set(product(range(3),range(4,16))) and len(rev)==36
    for name,expect in zip(CUTS,[low,mid]):
        folder = path/'full01'/(name+'--run')
        with (folder/'result.json').open() as f:
            result = json.load(f)
        assert result['exit_code']==0 and result['source_sha256']==SHA
        assert result['result'] in {'EXECUTED','PANELS','PASS'}
        assert result['command']==f'sh n7/{name}/run.sh'
        actual = {}
        with (folder/'replay.log').open() as f:
            for line in f:
                assert '[FAIL]' not in line
                if ' visits ' not in line: continue
                m = re.match(r'^\[PASS\] (\d+)[, ](\d+) visits (\d+) (direct|insertion) (\d+) depth (\d+) cpu ',line)
                assert m and m[4]==('direct' if name==CUTS[0] else 'insertion')
                key = int(m[1]),int(m[2])
                assert key not in actual
                actual[key] = int(m[3]),int(m[5]),int(m[6])
        assert actual==expect
        v,i,d = zip(*actual.values())
        print('[PASS]',name,len(actual),'charts',sum(v),'visits',sum(i),'insertion leaves',max(d),'max depth')


if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    try:
        for f in [identities,combinatorics,component_probe]:
            f()
            print('[PASS]',f.__name__,flush=True)
        if len(sys.argv)==2:
            baseline(Path(sys.argv[1]))
            print('[PASS] 25 source digests and shared kernel')
            panels(Path(sys.argv[1]))
    except Exception as exc:
        import traceback
        where = traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL]',type(exc).__name__,where.lineno,str(exc)[:90])
        sys.exit(1)
