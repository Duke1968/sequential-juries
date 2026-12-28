"""Independent q4suffix, t4leader and q4credit checks. Never run full sweeps here."""
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import product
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

ROOT = Path(__file__).resolve().parents[2]
SHA = "a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244"
S = 1 << 24
CREDITS = {
    Q(6, 5): ((4,85),(5,78),(6,73),(7,65),(8,55),(9,45),(10,34),(11,20),(16,0)),
    Q(5, 4): ((3,80),(6,61),(7,58),(8,55),(9,48),(10,38),(11,20),(16,0)),
}


def symcheck():
    a,b,r,t,h,u,v,z,x = sp.symbols('a b r t h u v z x')
    D = lambda y,d: 2+t*y*(d-y)
    K = lambda y,d: (d+y)/D(y,d)
    P = lambda y,d: (d+y)*D(y,d)/(4*d)
    def eq(f,g=0):
        assert sp.cancel(f-g)==0
    H = 1-t*r**2
    F = lambda d: (d**2-r**2)*H**2/(4*D(r,d)*D(-r,d))
    eq(P(r,a)+P(-r,a),1)
    eq(P(r,a)*K(r,a),(a+r)**2/(4*a))
    eq(sum(P(i*r,a)*K(i*r,a)**2 for i in [-1,1])-r**2,4*F(a))
    eq(F(b)-F(a),(b-a)*(a+b)*H**3/(D(r,a)*D(-r,a)*D(r,b)*D(-r,b)))
    eq(P(-r,b)-P(-r,a),(b-a)*r*(2-t*(r*r+a*b))/(4*a*b))
    for i in [-1,1]:
        eq(K(i*r,b)-K(i*r,a),2*(b-a)*H/(D(i*r,b)*D(i*r,a)))
    eq(K(r,a)-r,(a-r)*H/D(r,a))
    eq((1-K(r,a))/(1-a),1+(a-r)*(1+t*r*a)/D(r,a)/(1-a))
    eq(P(-r,1)*(b-K(-r,1))**2/(4*b),(1-r)*(b*D(-r,1)-1+r)**2/(16*b*D(-r,1)))
    eq(K(x,a)+K(-x,a),4*a*(1-t*x*x)/(4*(1-t*x*x)-t**2*x*x*(a*a-x*x)))
    eq(sp.diff(P(-r,a),r),(-2-t*a*a+3*t*r*r)/(4*a))
    eq(sp.diff((a-r)**2/(4*a),a),(1-r**2/a**2)/4)

    w=1-h
    n=(1+t*h)**2*w
    f=2*(h**3*t*(t-2)+3*h+2)
    g=4*(1+h)*(1-t*h*h)
    A,B,C=2*h,w*(2+t*h*h),t*h*w*w
    Y=lambda y: (h+w*y)*D(h,h+w*y)
    eq(Y(u),A+B*u+C*u*u)
    eq(((n*v*v+f*v-g)*Y(u)-(n*u*u+f*u-g)*Y(v)),
       (v-u)*(A*(n*(v+u)+f)+B*g+C*g*(v+u)+(B*n-C*f)*v*u))
    eq((B*n-C*f)/w**2,2-5*t*h*h+2*t*t*h*h+2*t*t*h**3+4*t*t*h**4-t**3*h**4)
    d=h+w*u
    j=K(h,d)
    eq(P(h,d)*(1+j)**2/4-(1+h)**2/4,w*w*u*(n*u*u+f*u-g)/(16*Y(u)))
    eq(h+w*z-K(j,1),w*((1-(1-t*h*h)*u/D(h,d))*(1+t*j)/D(j,1)-(1-z)))
    ratio=(1-t*x*u)/(1+t*x*(u-x))
    eq(D(-x,2*u-x)/D(x,2*u-x),ratio)
    eq(sp.diff(ratio,x)*(1+t*x*(u-x))**2,-t*(2*u-2*x+t*u*x*x))
    eq(P(-x,z)/P(x,z),K(-x,z)/K(x,z)*(D(-x,z)/D(x,z))**2)
    assert 5**2<4*2*7 and Q(120,239)<Q(126,250)


def next_votes(p,q,d):
    """Joint likelihoods under both states, integrated directly over the private signal."""
    v=(p-q)/(p+q)
    if abs(v)>=d:
        yield '+' if v>0 else '-',p,q
        return
    for e in (1,-1):
        mass=(1+e*v/d)/2
        shift=e*(d*d-v*v)/(4*d)
        yield '+' if e==1 else '-',p*(mass+shift),q*(mass-shift)


def history(pre):
    table={'':(Q(1,2),Q(1,2))}
    for d in pre:
        table={s+i:(p1,q1) for s,(p,q) in table.items()
               for i,p1,q1 in next_votes(p,q,d) if s or i=='+'}
    return table


def finish(p,q,i,j,seq):
    if i==4 or j==4:
        return p if i==4 else q
    return sum(finish(P,R,i+(vote=='+'),j+(vote=='-'),seq[1:])
               for vote,P,R in next_votes(p,q,seq[0]))


def credit(x,theta):
    return (1-x)*next(Q(n,1000) for k,n in CREDITS[theta] if 16*x<k)


def profiles():
    yield tuple(Q(x,100) for x in (15,20,60,80,37,39,53))
    for M in [Q(1,7),Q(4,5),Q(199,200)]:
        for X,Y,Z in [(15,20,60),(20,10,65),(20,15,40),(40,48,84),
                      (40,21,72),(30,20,55),(84,91,79),(9,81,45)]:
            x,y,z=(M*Q(u,100) for u in (X,Y,Z))
            def bias(t): return abs((t[0]-t[1])/sum(t))
            three=history((x,y))
            for b3 in [z,M*Q(8,13),*(bias(t) for t in three.values())]:
                ties=history((x,y,b3,M))
                a0=M*Q(46,100)
                base=(a0,M/2,M*Q(76,100))
                triples=[base,(a0,M/2,M*Q(8,13)),(M/8,M/4,M*Q(2,5))]
                if '++--' in ties:
                    triples.append((a0,M/2,bias(ties['++--'])))
                for s in ('+++-','+--+','++-+'):
                    if s not in ties: continue
                    v=bias(ties[s])
                    if v<M/2:
                        triples.append((v,M/2,M*Q(76,100)))
                        if s=='+--+':
                            triples.append(((v+M/2)/2,M/2,M*Q(76,100)))
                for a,b,c in triples:
                    row=x,y,b3,M,a,b,c
                    if len(set(row))==7 and 0<a<b<c<M and 0<b3<M:
                        yield row

def exact():
    keys=['total','r=a','J=c','k=a','y=x/2','z=split','z=agree','no-r','no-R','joint','paired-active','paired-copy']
    counts=dict.fromkeys(keys,0)
    probes=[]
    for x,y,z,M,a,b,c in dict.fromkeys(profiles()):
        counts['total']+=1
        counts['y=x/2']+=int(y==x/2)
        before=history((x,y))
        for s,k in [('++','z=agree'),('+-','z=split')]:
            if s in before:
                p,q=before[s]
                counts[k]+=int(z==abs((p-q)/(p+q)))
        states=history((x,y,z,M))
        datum={}
        margins=[0,0]
        informative=False
        for s,(p,q) in states.items():
            i=s.count('+')
            if i==4: continue
            val=[finish(p,q,i,4-i,suf)/(p+q) for suf in ((a,c,b),(b,c,a),(c,b,a))]
            A,B,E=val
            mass=2*(p+q)
            bias=abs((p-q)/(p+q))
            informative |= bias<a
            U=(B-A)/(b-a)
            W=(E-A)/(c-a)
            datum[s]=(bias,mass,U,W)
            margins[0]+=mass*U
            margins[1]+=mass*W
            if i!=2 or bias>=a: assert W>=0
            if i!=2 and s!='+++-': assert U>=0
            if i==2 and bias<a: assert U>0
            if 15*b>=7*a+8*c: assert W>=0 and (bias>=a or W>0)
        assert max(margins)>0 if informative else margins[1]>=0
        h,ph,Uh,Wh=datum['+++-']
        J,pj,Uj,Wj=datum.get('++--',(None,0,0,0))
        r,pr,Ur,Wr=datum.get('+--+',(None,0,0,0))
        R,pt,Ut,Wt=datum.get('+-+-',(None,0,0,0))
        k,pk,Uk,Wk=datum.get('++-+',(None,0,0,0))
        assert bool(pk)==bool(pj)
        assert ph>=pr>=pt>=0
        assert pr or not pt
        assert not pr or h<=r
        assert not pt or r<=R
        assert not pj or J>=M/2>=b
        assert not pj or J<c or Uj==Wj==0
        counts['no-r']+=int(not pr)
        counts['no-R']+=int(bool(pr and not pt))
        counts['r=a']+=int(r==a)
        counts['k=a']+=int(k==a)
        counts['J=c']+=int(J==c)
        assert h/c>=1/(16*(1-Q(105,128)*c*c))
        if pr: assert r/c>=1/(8*(1-Q(21,32)*c*c))
        if not pr or r>=a:
            assert not informative or margins[1]>0
            continue
        if 15*b>=7*a+8*c: continue
        for theta in CREDITS:
            weight=lambda l: max(0,theta*(c-a)/(a-l)-1)
            w=weight(r)
            G=lambda l: credit(l/c,theta)
            assert Uh+weight(h)*Wh>G(h)
            assert Ur+w*Wr>-G(r)/2
            if pt and R<a: assert Ut+w*Wt>-G(R)/2
            assert ph*(Uh+w*Wh)+pr*(Ur+w*Wr)+pt*(Ut+w*Wt)>0
            if not pj or J>=c:
                assert margins[0]+w*margins[1]>0
            elif theta==Q(5,4):
                counts['joint']+=1
                assert ph*(Uh+weight(h)*Wh-G(h))+pj*min(0,Uj+weight(h)*Wj)>0
                assert margins[0]+w*margins[1]>0
                probes.append(((h/c,(a-h)/(c-h),(b-h)/(c-h),c*c),
                               (Uh+weight(h)*Wh-G(h))/(1-h/c)))
            elif max(x,y)<=M/2<z and max(z,c)>=M*Q(8,13):
                counts['paired-active' if k<a else 'paired-copy']+=1
                assert pk*(Uk+w*Wk)+pj*(Uj+w*Wj)>=0
                assert margins[0]+w*margins[1]>0
            if counts['total']==1 and theta==Q(6,5):
                assert pj and b<J<c and r<a
                assert Uj<-Q(7,1000) and Wj>0 and Uj+w*Wj<-Q(4,1000)
                assert pk*(Uk+w*Wk)+pj*(Uj+w*Wj)>0
    assert all(counts.values()),counts
    return counts,probes


def compile_probe(probes):
    src='''#include <iostream>
#define main joint_sweep
#include "n7/q4credit/joint.cpp"
#undef main
int main(){
    R a,b,c,d;
    while(std::cin>>a.l>>a.h>>b.l>>b.h>>c.l>>c.h>>d.l>>d.h){
        std::cout<<margin(a,b,c,d).l<<"\\n";
    }
    return 0;
}'''
    with TemporaryDirectory() as d:
        cc=[os.environ.get('CXX','c++'),'-std=c++17','-ftrapv','-O1','-I.']
        if shutil.which('xcrun'):
            sdk=subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
            cc+=['-isystem',sdk+'/usr/include/c++/v1']
        binary=Path(d)/'probe'
        subprocess.run(cc+['-x','c++','-','-o',str(binary)],input=src,
                       text=True,cwd=ROOT,capture_output=True,check=True)
        lines=[' '.join(f'{x*S//1} {-(-x*S//1)}' for x in xs) for xs,_ in probes]
        vals=subprocess.check_output([str(binary)],input='\n'.join(lines)+'\n',text=True).splitlines()
        assert len(vals)==len(probes)
        for num,(_,bound) in zip(vals,probes):
            assert 0<Q(int(num),S)<=bound


def source(path):
    archive=path/'initial'/'baseline.zip'
    deps=['suffix_ordered/verify.cpp','first_d_below/verify.cpp','five_last/witnesses.py','pair/rule.py']
    for folder,files in [
        ('q4suffix','README.md bounds.md copy.md run.sh obstruction.py check.py verify.cpp'),
        ('q4credit','README.md joint.md joint.sh joint_check.py joint.cpp tie.sh tie.cpp'),
        ('t4leader','README.md verify.cpp run.sh')]:
        deps.extend(folder+'/'+s for s in files.split())
    with archive.open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()==SHA
    with zipfile.ZipFile(archive) as f:
        for name in deps:
            with f.open('n7/'+name) as a,(ROOT/'n7'/name).open('rb') as b:
                from repair_joint import matches
                assert matches('n7/'+name,file_digest(a,'sha256').hexdigest(),
                               file_digest(b,'sha256').hexdigest()),name
    return len(deps)

JOBS={'q4suffix/run': {'trailer':(970725,481652,39),'tie':(38776990,19387482,29)},
      'q4credit/tie': {'trailer':(271599,133662,24),'tie':(153548650,76771308,32)},
      't4leader/run': {'copy':(681,341,17),'active':(2713,1357,14)},
      'q4credit/joint': {str(i):None for i in range(14)},
      'q4suffix/obstruction': {}}


def digest(name):
    with name.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def replay(path,name):
    python=name=='q4suffix/obstruction'
    driver='n7/'+name+('.py' if python else '.sh')
    folder=path/('pyextra01' if python else 'full01')/name.replace('/','--')
    with (folder/'result.json').open() as f:
        record=json.load(f)
    assert record['exit_code']==0 and record['source_sha256']==SHA
    assert record['driver_sha256']==digest(ROOT/driver)
    assert record['log_sha256']==digest(folder/'replay.log')
    assert record['result'] in {'EXECUTED','PANELS','PASS'}
    if python:
        assert record['command'].endswith(' -B '+driver)
    else:
        assert record['command']=='sh '+driver
    expected=JOBS[name]
    table={}
    diagnostic=[]
    labels={'q4suffix/run':'q4suffix','q4credit/tie':'q4suffix',
            't4leader/run':'leader','q4credit/joint':'joint'}
    with (folder/'replay.log').open() as f:
        lines=[]
        for line in f:
            assert '[FAIL]' not in line
            if not line.startswith('[PASS]'): continue
            lines.append(line.strip())
            if ' visits ' not in line:
                diagnostic.append(line.strip())
                continue
            m=re.fullmatch(r'\[PASS\] (\w+) (\w+) visits (\d+) leaves (\d+) depth (\d+)',line.strip())
            assert m and m[1]==labels[name] and m[2] not in table
            table[m[2]]=tuple(map(int,m.groups()[2:]))
    assert lines==record['evidence']
    assert table.keys()==expected.keys()
    if name=='q4credit/joint':
        assert len(diagnostic)==1
        assert re.fullmatch(r'\[PASS\] 180 exact path tests, [1-9]\d* negative J terms, [1-9]\d* high-prefix extensions',diagnostic[0])
        x,y,z=zip(*table.values())
        assert (sum(x),sum(y),max(z))==(22969144,11299382,41)
    else:
        assert table==expected
        if name=='q4suffix/run':
            assert diagnostic==['[PASS] q4suffix 2128 exact profiles, 1177 informative, 322 copying thresholds']
        elif python:
            assert diagnostic==['[PASS] opening-agreement tie has U < -7/1000 and S < -4/1000']
        else:
            assert not diagnostic
    return len(table),sum(x[0] for x in table.values()),sum(x[1] for x in table.values())


if __name__=='__main__':
    if not __debug__: raise RuntimeError('assertions required')
    stage='symbolic'
    try:
        symcheck()
        print('[PASS] symbolic identities')
        stage='conditional likelihood'
        counts,inputs=exact()
        print('[PASS] exact profiles',counts)
        stage='joint margin'
        compile_probe(inputs)
        print('[PASS] joint margin probes',len(inputs))
        if len(sys.argv)>=2:
            path=Path(sys.argv[1])
            stage='archive'
            print('[PASS] archive sources',source(path))
            for stage in (sys.argv[2:] or list(JOBS)):
                print('[PASS]',stage,'panels, visits, leaves',*replay(path,stage))
    except Exception as e:
        import traceback
        print('[FAIL]',stage,type(e).__name__,'line',traceback.extract_tb(e.__traceback__)[-1].lineno)
        sys.exit(1)
