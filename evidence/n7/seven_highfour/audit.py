"""Compile and check raw interval secants for both residual second-position sectors.

Run python3 -B n7/seven_highfour/audit.py with a C++17 compiler.
The diagnostic samples are independent of the full proof traversals.
"""
from fractions import Fraction as Q
import os
from random import Random
from pathlib import Path
from shlex import split
from shutil import which
from subprocess import run
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parents[2]
S=2**24

def block(folder,start,stop):
    lines=[]
    active=start is None
    with (ROOT/'n7'/folder/'verify.cpp').open() as source:
        for line in source:
            if not active and line.lstrip().startswith(start):
                active=True
            if active:
                if line.lstrip().startswith(stop) and lines:
                    return ''.join(lines)
                lines.append(line)
    raise RuntimeError(f'unrecognized source boundaries in {folder}')

def compile_probe(exe):
    # Replace only the positivity test with its integer lower endpoint. The arithmetic
    # and the tightening steps come from the original verifier sources.
    src=block('seven_adjacent',None,'#ifndef ADJACENT_CHECKS')
    for old,new in [('bool better(Cube b)','I audit(Cube b)'),
                    ('return total>0;','return total;')]:
        if src.count(old)!=1:
            raise RuntimeError('unrecognized exchange method')
        src=src.replace(old,new)
    src+=block('seven_middlez','bool prepare(','int cut(')
    high=block('seven_highfour','if(reduce2(b,tail))','if(++visits')
    if high.count('return;')!=2:
        raise RuntimeError('unrecognized high-fourth filter')
    src+='bool emptyHigh(Cube& b,int tail){\n'+high.replace('return;','return true;')
    src+='return false;\n}\n#include "n7/seven_highfour/audit.cpp"\n'
    cmd=split(os.environ.get('CXX','c++'))
    if which('xcrun'):
        sdk=run(['xcrun','--show-sdk-path'],capture_output=True,text=True,check=True)
        cmd+=['-isystem',sdk.stdout.strip()+'/usr/include/c++/v1']
    cmd+=['-std=c++17','-O2','-fsanitize=undefined','-fno-sanitize-recover=undefined',
          '-I.','-I','n7/seven_adjacent','-x','c++','-','-o',str(exe)]
    cc=run(cmd,cwd=ROOT,input=src,text=True,capture_output=True)
    if cc.returncode:
        for line in cc.stderr.splitlines():
            if 'error:' in line: print(line)
        raise RuntimeError('instrumented verifier did not compile')

def steps(v,h,t):
    if v>=h:
        yield 1,v,1
        return
    for i in (1,-1):
        a=(h+i*v)/(2*h)
        r=(h*h-v*v)/(4*h)
        p=a+i*t*v*r
        assert p>0
        yield p,(i*v*a+r)/p,i
def mean(order,t):
    s=[(Q(1),order[0]/2,1)]
    for k,h in enumerate(order[1:],1):
        nxt=[]
        for p,v,m in s:
            if abs(m)+k>=8:
                nxt.append((p,v,m))
                continue
            for q,u,i in steps(v,h,t):
                nxt.append((p*q,u,1+i*m))
        s=nxt
    return sum(p*v for p,v,m in s)
def sample():
    g=Random(715)
    for high in range(2):
        for i in range(580):
            x=Q(g.randint(300,1200),1200)
            if i%7==0:x=Q(5,6)
            if i%11==0:x=Q(1,4)
            t=g.choice([Q(0),Q(1),Q(1,2**29),Q(g.randrange(1000),1000)])
            U=next(steps(x/2,Q(1),t))[1]
            if high:
                z=Q(g.randrange(1000,1200),1200)
                if i%3==0:z=1-Q(1,2**34)
                w=Q(g.randint(750,1200),1200)
                if i%5==0:w=Q(5,8)
                if i%5==1:w=max(Q(5,8),next(steps(U,z,t))[1])
                if i%5==2:w=max(Q(5,8),next(steps(next(steps(x/2,z,t))[1],Q(1),t))[1])
                if x>=Q(5,6) and w>=Q(5,6):w=Q(5,6)-Q(1,2**32)
            else:
                z=Q(5,6) if i%2==0 else U+Q(1,16)+Q(1,2**29)
                w=Q(5,6)+Q(1,2**32) if i%4==0 else Q(g.randint(1001,1200),1200)
                if x>=Q(5,6):w=max(w,Q(7,8)+Q(1,2**32))
            v,u,h=sorted(Q(n,1200) for n in g.sample(range(1201),3))
            q=i%3
            c,d,e=[(h,u,v),(u,h,v),(v,h,(7*v+8*h)/15-Q(1,2**38))][q]
            if i%6==0:c=d=e=Q(0)
            yield high,q,(x,z,w,c,d,e,t)
def main():
    rows=list(sample())
    raw=[]
    for i,(a,q,b) in enumerate(rows):
        radius=(0,17,2**15,2**19)[i%4]
        raw.append(' '.join(map(str,[a,q,radius]+[int(v*S) for v in b])))
    with TemporaryDirectory() as tmp:
        probe=Path(tmp)/'audit'
        compile_probe(probe)
        proc=run([probe],input='\n'.join(raw)+'\n',text=True,capture_output=True)
    if proc.returncode:
        raise RuntimeError(f'instrumented filter or arithmetic failure, exit {proc.returncode}')
    out=proc.stdout.splitlines()
    assert len(out)==len(rows)
    swaps=direct=0
    for i,((side,s,b),r) in enumerate(zip(rows,out)):
        v,ok,*a=map(int,r.split())
        assert len(a)==14 and all(a[2*j]<=S*u<=a[2*j+1] for j,u in enumerate(b)),('containment',i,b)
        x,z,w,c,d,e,t=b
        base=[x,Q(1),z,w,c,d,e]
        val=mean(base,t)
        swap=mean([x,z,Q(1),w,c,d,e],t)
        assert swap-val>=Q(v,S)*(1-z),('raw secant',i,b)
        swaps+=v>0
        if ok:
            ranks=sorted(base)
            assert any(mean([ranks[int(i)] for i in word],t)>val for word in ['3456','345621','346521','245631']),('rank prefix',i,b)
            direct+=1
    print('[PASS]',len(rows),'box containments and raw secant lower endpoints,',swaps,'strict exchanges,',direct,'direct wins')
if __name__=='__main__':
    if not __debug__:raise SystemExit('[FAIL] enable Python assertions')
    try:
        main()
    except (AssertionError,RuntimeError,OSError,ValueError) as exc:
        raise SystemExit(f'[FAIL] {exc}') from None
