"""Fixed-prefix final-three reduction. No interval traversals."""
import argparse
from collections import Counter,defaultdict
from fractions import Fraction as Q
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import sympy as sp

ROOT=Path(__file__).resolve().parents[2]
S=1<<24
TH=Q(5,4)
ZERO=Q(0)


def algebra():
    T,k,d,x,y,a,b,c,r,t,v,u,z=sp.symbols('T k d x y a b c r t v u z')
    n=0
    def eq(p,q):
        nonlocal n
        assert sp.cancel(p-q)==0
        n+=1
    def D(x,y):return 2+t*x*(y-x)
    def P(x,y):return (x+y)*D(x,y)/(4*y)
    def K(x,y):return (x+y)/D(x,y)
    eq((P(-k,b)-P(-k,a))/(b-a),k*(2-t*(k*k+a*b))/(4*a*b))
    eq((K(-k,b)-K(-k,a))/(b-a),2*(1-t*k*k)/(D(-k,b)*D(-k,a)))
    eq((K(k,b)-K(k,a))/(b-a),2*(1-t*k*k)/(D(k,b)*D(k,a)))
    eq(((b-k)**2/b-(a-k)**2/a)/(b-a),1-k*k/(a*b))
    eq(P(-v,1).diff(v),-(2+t*(1-3*v*v))/4)
    eq(P(-v,1)*K(-v,1),(1-v)**2/4)
    f=(1+v*v)/4+P(-v,1)*(a*z*(2-z)/4-z*K(-v,1)/2)
    eq(f.diff(v,2),sp.Rational(1,2)-z/4+3*t*v*a*z*(2-z)/8)
    eq(a*D(-v,b)-b+v-(2*a-b+v*(1-2*t*a*b)),t*a*v*(b-v))
    eq(P(-v,b)*(a-K(-v,b))**2/(4*a),(b-v)*(a*D(-v,b)-b+v)**2/(16*a*b*D(-v,b)))
    eq(((1-v)*(1+v-2*z)/4).diff(v),(z-v)/2)
    eq(((1-T*v*x)/(1+T*v*(x-v))).diff(v),
       -T*(2*x-2*v+T*x*v*v)/(1+T*v*(x-v))**2)
    eq((u/(sp.Rational(1,2)-(1-u)*x)).diff(u),
       (sp.Rational(1,2)-x)/(sp.Rational(1,2)-(1-u)*x)**2)
    eq((b-r)*D(-r,b)/(4*b)*K(-r,b),(b-r)**2/(4*b))
    def F(b):return (b*b-r*r)*(1-t*r*r)**2/(4*D(r,b)*D(-r,b))
    eq((F(b)-F(a))/(b-a),(a+b)*(1-t*r*r)**3/(D(r,a)*D(-r,a)*D(r,b)*D(-r,b)))
    eq((K(r,a)-r)/(a-r),(1-t*r*r)/D(r,a))
    eq(P(-r,1)*(b-K(-r,1))**2/(4*b),(1-r)*(b*D(-r,1)-1+r)**2/(16*b*D(-r,1)))
    # Trailer expansion. The positive-square argument is differenced before clipping.
    w=1-r
    h=r+w*u
    B=2+t*r*w*u
    J=(1-t*r*r)*u/B
    j=r+w*J
    E=2+t*j*w*(1-J)
    N=(1+t*r)**2*w
    L=2*(r**3*t*(t-2)+3*r+2)
    O=4*(1+r)*(1-t*r*r)
    eq(K(r,h),j)
    eq((P(r,h)*(1+j)**2-(1+r)**2)/4,w*w*u*(N*u*u+L*u-O)/(16*h*B))
    eq((r+w*v-K(j,1))/w,(1-J)*(1+t*j)/E-(1-v))
    eq(P(r,h)*P(j,1),(h+r)*B*(1+j)*E/(16*h))
    return n


def branches(p,q,z):
    # Joint likelihoods from the primitive signal integrals, actual abilities.
    cut=max(-1,min(1,(q-p)/((p+q)*z)))
    e=(1-cut)*Q(1,2)
    slope=z*(1-cut*cut)/4
    for s,A,B in [('+',p*(e+slope),q*(e-slope)),('-',p*(1-e-slope),q*(1-e+slope))]:
        if A+B:yield s,A,B


def score(seq,p=Q(1,2),q=Q(1,2),yes=0,no=0):
    if not seq or max(yes,no)==4:return max(p,q)
    return sum(score(seq[1:],A,B,yes+(s=='+'),no+(s=='-')) for s,A,B in branches(p,q,seq[0]))


def prefixes(pre):
    rows={'':(Q(1,2),Q(1,2))}
    for h in pre:
        rows={path+s:(A,B) for path,(p,q) in rows.items()
              for s,A,B in branches(p,q,h) if path or s=='+'}
    return {k:x for k,x in rows.items() if k!='++++'}


def G(v,strong):
    j=sum(v>=Q(i,16) for i in (3,6,7,8,9,10,11))
    return ZERO if strong and j>=4 else (1-v)*[80,61,58,55,48,38,20,0][j]/1000


def loss(r,a,b,t):
    L=max(0,TH*(1-a)/(a-r)-1)
    out=ZERO
    for j in range(6):
        s=j*(1-a)/12
        price=min(1,L*max(0,2*a-b+s*max(0,1-2*t*a*b))**2/(16*a*(1-a)))
        y=max(price,min(1,s/b))
        out=max(out,(j+1)*(1-a)*(1-y)*(1+y-2*price)/48)
    return out


def cases():
    for M in [Q(13,20),Q(39,40)]:
        for x,y,z in [(8,4,11),(3,10,18),(7,11,3),(4,5,15),(5,9,19)]:
            pre=(M*x/20,M*y/20,M*z/20,M)
            nodes=prefixes(pre)
            for C in [Q(4,5),Q(19,20)]:
                c=C*M
                tied=nodes.get('++--')
                J=abs(tied[0]-tied[1])/sum(tied) if tied else ZERO
                for a in [M*Q(7,20),M/2,M*Q(11,20),M*Q(7,10),J,M*Q(89,100)]:
                    for b in (a+(c-a)/9,a+(c-a)*Q(8,15),a+(c-a)*Q(8,15)-M/10**5,Q(1,2),J):
                        if M/2<b<c and 0<a<b and len(set((*pre,a,b,c)))==7:
                            yield pre,nodes,a,b,c


def exact():
    probes=defaultdict(list)
    totals=Counter()
    for pre,nodes,a0,b0,c in cases():
        M=pre[-1]
        strong=2*a0>M
        t=c*c
        a,b=a0/c,b0/c
        def bias(key):
            p,q=nodes[key]
            return abs(p-q)/((p+q)*c)
        def mass(key):return sum(nodes.get(key,(0,0)))
        def lam(v):return max(0,TH*(1-a)/(a-v)-1)
        def diff(key,L):return U[key]+L*W[key]
        H,R0,R1,J,L='+++-','+--+','+-+-','++--','++-+'
        h=bias(H)
        assert mass(H)>=mass(R0)>=mass(R1)
        assert h>=Q(1,16)/(1-Q(105,128)*t)
        A,B,E=(a0,c,b0),(b0,c,a0),(c,b0,a0)
        U,W={},{}
        for key,(p,q) in nodes.items():
            def V(seq):return score(seq,p,q,key.count('+'),key.count('-'))/(p+q)
            U[key]=(V(B)-V(A))/(b0-a0)
            W[key]=(V(E)-V(A))/(c-a0)
        totals['profiles']+=1
        if 15*(b-a)>=8*(1-a):
            assert sum(mass(key)*U[key] for key in nodes)>0
            totals['spacing']+=1
            continue
        if not strong and (R0 not in nodes or bias(R0)>=a):
            assert all(w>=0 for w in W.values())
            totals['copy_all']+=1
            continue
        anchor=bias(R0) if R0 in nodes else h
        assert h<=anchor<a
        assert diff(H,lam(h))>G(h,strong)
        args=(h,(a-h)/(1-h),(b-h)/(1-h),t)
        gap=(diff(H,lam(h))-G(h,strong))/(1-h)
        probes['strong_suffix/trailer' if strong else 'eight7middle/joint'].append((args,gap))
        if not strong and 2*b0>=1:probes['middle_trailer'].append((args,None))
        for key in (R0,R1,J):
            if key not in nodes:continue
            l=bias(key)
            assert anchor<=l and l>=Q(1,8)/(1-Q(21,32)*t)
            if l<a:
                assert U[key]>0
                budget=G(l,strong)
                price=budget/2 if strong else max(budget/2,loss(l,a,b,t))
                assert diff(key,lam(l))+budget>price
                vals=(l,(a-l)/(1-l),(b-a)/(1-a),t)
                if strong:probes['strong_suffix/tie'].append((vals,W[key]))
                elif b0>=Q(1,2):probes['eight7middle/split'].append((vals,loss(l,a,b,t)))
            else:
                assert W[key]>=0
                if key==R1:assert diff(key,lam(anchor))>=-loss(anchor,a,b,t)
        if J in nodes and a<=bias(J)<1:
            if strong:
                j=bias(J)
                q=(1-j)*(2-t*j*(1+j))/4
                assert U[J]>=-q/4 and mass(L)*U[L]>mass(J)*q/4
                p,n=prefixes(pre[:3])['++-']
                probes['strong_suffix/leader'].append(((abs(p-n)/((p+n)*M),M*M,c/M,a0/M,b0/M),None))
                if j==a:totals['j=a']+=1
            else:
                assert mass(H)*(diff(H,lam(h))-G(h,False))+mass(J)*min(0,diff(J,lam(h)))>0
                totals[['j<b','j=b','j>b'][(bias(J)>=b)+(bias(J)>b)]]+=1
        assert sum(mass(key)*diff(key,lam(anchor)) for key in nodes)>0
        totals['strong' if strong else 'middle']+=1
    assert all(totals[k]>0 for k in ['strong','middle','spacing','j=a','j<b','j=b','j>b'])
    # Two reversals of the order of the rival values and a separate opener failure.
    for row,den,i in [((20,343,76,1000,498,502,559),10000,0),((39,25,65,100,35,51,77),101,1)]:
        x,y,z,M,a,b,c=(Q(k,den) for k in row)
        vals=[score((x,y,z,M,*seq)) for seq in [(a,c,b),(b,c,a),(c,b,a)]]
        assert vals[1+i]>vals[0]>vals[2-i]
    ab=[Q(k,10000) for k in (10,19,6500,6600,9700,9920,9990)]
    def rank(word):return score(tuple(ab[int(j)] for j in word))
    assert rank('1046352')-rank('0146352')>Q(19,10000)
    assert rank('3456210')-rank('1046352')>Q(279,10000)
    return totals,probes


def cpp(probes):
    accepted=0
    measured=0
    call={
        'strong_suffix/leader':'Cell p={r,u,v,t,g}; std::printf("%d",check_case(p));',
        'strong_suffix/trailer':'auto f=margin(r,u,v,t); std::printf("%lld",f.l);',
        'eight7middle/joint':'auto f=margin(r,u,v,t); std::printf("%lld",f.l);',
        'middle_trailer':'std::printf("%d",trailer({r,u,v,t}));',
        'eight7middle/split': '''R a=1-(1-r)*(1-u),b=1-(1-a)*(1-v),w=plus(th*(1-u)-u);
                               std::printf("%d %lld",tie({r,u,v,t}),cost(u,w,a,b,t).h);''',
        'strong_suffix/tie': '''R a=1-(1-r)*(1-u),b=1-(1-a)*(1-v);
                               std::printf("%d",tie({r,u,v,t}));
                               if(a.l>=S/2 && u.h<S){
                                  R F=tied_score(r,u,a,b,v,t,true,true);
                                  std::printf(" %lld %lld",F.l,F.h);}'''
    }
    flags=['-std=c++17','-O1','-ftrapv','-Wno-return-type']
    if sys.platform=='darwin':
        sdk=subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
        flags+=['-isystem',sdk+'/usr/include/c++/v1']
    with TemporaryDirectory() as folder:
        for name,action in call.items():
            src='eight7middle/split' if name=='middle_trailer' else name
            wrapper=('#define main audit_hidden_main\n#include "n7/'+src+'.cpp"\n#undef main\n'
                     'int main(){R r,u,v,t,g;while(std::scanf("%lld%lld%lld%lld%lld%lld%lld%lld%lld%lld",'
                     '&r.l,&r.h,&u.l,&u.h,&v.l,&v.h,&t.l,&t.h,&g.l,&g.h)==10){'+action+' std::puts("");}}\n')
            exe=Path(folder)/'probe'
            job=subprocess.run([os.environ.get('CXX','c++'),*flags,'-x','c++','-','-o',str(exe)],
                               input=wrapper,text=True,capture_output=True,cwd=ROOT)
            if job.returncode:
                print(*[l for l in job.stderr.splitlines() if 'error:' in l][:4],sep='\n')
                raise ValueError(name)
            data=probes[name]
            assert data
            stdin=''
            for args,_ in data:
                xs=(*args,ZERO) if len(args)==4 else args
                stdin+=' '.join(str(i) for x in xs for i in ((S*x)//1,-((-S*x)//1)))+'\n'
            result=subprocess.run([str(exe)],input=stdin,text=True,capture_output=True)
            assert result.returncode==0 and '[FAIL]' not in result.stdout
            lines=result.stdout.splitlines()
            assert len(lines)==len(data)
            n=0
            for row,(_,value) in zip(lines,data):
                a,*rest=map(int,row.split())
                if name.endswith(('joint','/trailer')):
                    assert Q(a,S)<=value
                    measured+=1
                else:
                    n+=a
                    if name.endswith('/split'):assert value<=Q(rest[0],S)
                    if name.endswith('/tie') and rest:assert Q(rest[0],S)<=value<=Q(rest[1],S)
            if not name.endswith(('joint','/trailer')):assert n>0
            accepted+=n
    return measured,accepted


def receipt(root,name):
    folder=root/(name+'--run')
    rec=json.loads((folder/'result.json').read_text())
    assert rec['exit_code']==0 and rec['result'] in ('PASS','PANELS','EXECUTED')
    assert rec['source_sha256']=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
    path='n7/'+name+'/run.sh'
    assert rec['command']=='sh '+path
    assert rec['driver_sha256']==sha256((ROOT/path).read_bytes()).hexdigest()
    log=(folder/'replay.log').read_bytes()
    assert rec['log_sha256']==sha256(log).hexdigest() and b'[FAIL]' not in log
    lines=[s.strip() for s in log.decode().splitlines() if s.startswith('[PASS]')]
    assert lines==rec['evidence']
    return [tuple(map(int,re.findall(r'\d+',r))) for r in lines[1:]]


def replay(root):
    assert receipt(root,'strong_suffix')==[(19331,9666,23),(345932,172031,21),(35827664,17913486,30)]
    m=receipt(root,'eight7middle')
    assert len(m)==17 and m[:2]==[(604722,295070,29),(17986391,8991647,29)]
    slabs=m[2:-1]
    assert [i for i,*_ in slabs]==list(range(14))
    assert all(v>=a>0 and 0<d<61 for i,v,a,d in slabs)
    assert (sum(z[1] for z in slabs),sum(z[2] for z in slabs),max(z[3] for z in slabs))==m[-1]==(119321758,58189025,48)


if __name__=='__main__':
    if not __debug__:raise SystemExit('[FAIL] assertions disabled')
    ap=argparse.ArgumentParser()
    ap.add_argument('--replay',type=Path)
    ap.add_argument('--source',action='store_true')
    arg=ap.parse_args()
    try:
        n=algebra()
        count,probes=exact()
        if arg.replay:replay(arg.replay)
        summary=f'[PASS] {n} identities, {count["profiles"]} profiles, {count["j=a"]} J=a and {count["j=b"]} J=b'
        if arg.source:
            measured,accepted=cpp(probes)
            summary+=f', {measured} trailer bounds, {accepted} point-box acceptances'
        if arg.replay:summary+=', 19 traversal records'
        print(summary)
    except Exception as exc:
        import traceback
        print('[FAIL]',type(exc).__name__,[f.lineno for f in traceback.extract_tb(exc.__traceback__)][-2:])
        raise SystemExit(1)
