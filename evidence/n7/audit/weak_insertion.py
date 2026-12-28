"""Supplementary weak-search audit, independent signal integrations and optional frozen replay."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import itertools
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import sympy as sp

ROOT=Path(__file__).resolve().parents[2]
SRC='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
HALF=Q(1,2)


def algebra():
    v,h,s,q,x,z,b=sp.symbols("v h s q x z b")
    K=lambda u,a:(a+u)/(2+u*(a-u))
    P=lambda u,a:(a+u)*(2+u*(a-u))/(4*a)
    def same(a,b):
        assert sp.cancel(a-b)==0
    same(sp.diff(K(v,h),v),(2-h*h+2*h*v+v*v)/(2+v*(h-v))**2)
    same(P(v,h)*(K(v,h)-v),(h*h-v*v)*(1-v*v)/(4*h))
    same(P(v,h)*K(v,h)+P(-v,h)*K(-v,h),(h*h+v*v)/(2*h))
    r=K(-q,z)
    D=2-q*(z+q)
    same(P(-q,z)*(b-r)**2/(4*b),b*b*D**2/(16*z)*(r/b)*(1-r/b)**2)
    same(sp.Rational(4,27)-x*(1-x)**2,(4-3*x)*(3*x-1)**2/27)
    lower=((3-s)/4)**2/16
    upper=(1+s/8)*(2-3*s/4)**2/144
    same((lower-upper)*18432,136-112*s+48*s*s-9*s**3)
    same(P(h/2,h),sp.Rational(3,4)*(1+h*h/8))
    # Moment derivative at zero, scaled by squared physical ability.
    J=v+(s-v)*(1-v)**2/((2-v)**2-s*v)
    same(sp.diff(J,v).subs(v,0),(3-s)/4+s*s/16)


def branch(A,B,h):
    """Positive/negative joint masses for the two states directly from the densities."""
    threshold=(B-A)/(h*(A+B))
    if abs(threshold)>=1:
        return [(A,B)]
    c=(1-threshold)/2
    t=h*(1-threshold**2)/4
    return [(A*(c+t),B*(c-t)),(A*(1-c-t),B*(1-c+t))]


def post(v,h,sign=1):
    A,B=branch((1+v)/2,(1-v)/2,h)[0 if sign==1 else 1]
    return abs(A-B)/(A+B)


def obs(seq,prior=Q(0)):
    states=[((1+prior)/2,(1-prior)/2)]
    bound=Q(2)
    for h in seq:
        distance=min(abs(abs(A-B)/(A+B)-h) for A,B in states)
        states=[pair for A,B in states for pair in branch(A,B,h)]
        minimum=min(abs(A-B)/(A+B) for A,B in states)
        bound=min(bound,distance,minimum)
    assert sum(A+B for A,B in states)==1
    return sum(abs(A-B) for A,B in states)/2,bound,minimum


def insertions():
    count=0
    for nums in itertools.combinations(range(1,12),3):
        x,y,z=[Q(n,12) for n in nums]
        t=post(post(x/2,y,-1),z,-1)
        for factor in (1,HALF,Q(3,4)):
            b=t*factor
            assert obs((b,x,y,z))[0]>obs((x,y,z,b))[0]
            count+=1
    assert count==495


def exact(profile,name):
    """Integrate the two conditional signal densities with prior state weights."""
    def evaluate(i,lead,u,v):
        if abs(lead)>7-i:
            return u if lead>0 else v
        h = profile[int(name[i])]
        z = (v-u)/(h*(u+v))
        if abs(z)>=1:
            return evaluate(i+1,lead+(1 if z<0 else -1),u,v)
        p = (1-z)/2
        b = h*(1-z*z)/4
        return (evaluate(i+1,lead+1,u*(p+b),v*(p-b))+
                evaluate(i+1,lead-1,u*(1-p-b),v*(1-p+b)))
    return evaluate(0,0,HALF,HALF)


def scan(profile,bits=157):
    """Integrate conditional on first A. Floor each decision mass at fixed precision.
    A and B denote state masses A*L/T, B*L/T, tally counts positive votes.
    """
    ab=[(x.numerator,x.denominator) for x in profile]
    scored={}
    def descend(word,left,live,total):
        n=len(word)+1
        for i in left:
            a,b=ab[i]
            nxt=[]
            score=total
            for A,B,L,T,k in live:
                c,d=a*(A+B),b*(A-B)
                if abs(d)>=c:
                    if d>0:
                        if k==3:
                            score+=(L*A<<bits)//T
                        else:
                            nxt.append((A,B,L,T,k+1))
                    elif n-k==4:
                        score+=(L*B<<bits)//T
                    else:
                        nxt.append((A,B,L,T,k))
                    continue
                # Integrate over the two sides of threshold -d/c.
                h=2*b*(A+B)
                den=2*h*c*T
                U,V=L*(c+d),L*(c-d)
                if k==3:
                    score+=(U*A*(h+c-d)<<bits)//den
                else:
                    nxt.append((A*(h+c-d),B*(h-c+d),U,den,k+1))
                if n-k==4:
                    score+=(V*B*(h+c+d)<<bits)//den
                else:
                    nxt.append((A*(h-c-d),B*(h+c+d),V,den,k))
            new=word+str(i)
            if n==7:
                assert not nxt
                scored[new]=score
            else:
                descend(new,left-{i},nxt,score)
    for i,(a,b) in enumerate(ab):
        descend(str(i),set(range(7))-{i},[(2*b+a,2*b-a,1,4*b,1)],0)
    assert len(scored)==5040
    floor=max(scored.values())
    # At most 35 decision histories conditional on first vote.
    exacts={o:exact(profile,o) for o,f in scored.items() if f+35>floor}
    for o,v in exacts.items():
        assert scored[o]<=v*(1<<bits)<scored[o]+35
    peak=max(exacts.values())
    return tuple(sorted(o for o in exacts if exacts[o]==peak)),peak

def examples(solve,walk):
    samples=[
        ('3564',(72,75,76,100),1232,(7351,4916642,22507190)),
        ('4563',(82,86,94,104),1267,(59111,2996677,31114727)),
        ('3456',(6,7,8,10),11,None),('3465',(22,23,24,25),85,None),
        ('3564',(104,105,106,118),1237,None),('4563',(1076,1077,1088,1367),4222,None)]
    cases=[]
    for name,num,den,bounds in samples:
        top=tuple(Q(i,den) for i in num)
        if bounds:
            cases.append((name,top,10**10,bounds))
        cases.append((name,top,10**12,None))
    for name,num,den in [('4563',(106,118,125),2629),('3564',(59,64,81),2871)]:
        x,y,z=(Q(i,den) for i in num)
        b=post(post(x/2,y),z)
        cases.append((name,tuple(sorted((x,y,z,b))),10**12,'threshold'))
    for name,top,den,mode in cases:
        profile=tuple(Q(i,den) for i in (1,2,3))+top
        e=profile[2]
        eta=sum(profile[:3])/4
        L=(1-profile[6]**2)**-2
        vals={}
        for o in itertools.permutations('3456'):
            seq=tuple(profile[int(i)] for i in o)
            val,margin,m=obs(seq)
            assert walk(seq)==(val,margin)
            vals[''.join(o)]=val
        val=vals.pop(name)
        gap=val-max(vals.values())
        assert gap>eta
        seq=tuple(profile[int(i)] for i in name)
        x,y,z,b=seq
        assert x<y<z
        q=post(x/2,y)
        t=post(post(x/2,y,-1),z,-1)
        U=post(q,z)
        _,slack,m=obs(seq)
        assert b>t and m>e
        if b>U:
            assert eta<max(b-U-e,0)**2/(32*b)
        else:
            assert eta<max(z-q-e,0)**2/(32*z)
            assert 2*L**4*e<min(obs(seq[:3])[1],b-t)
        orders,score=scan(profile)
        assert (orders,score)==solve(profile)
        if mode=='threshold':
            assert b==U and slack==0
            assert orders==('2'+name+'10',)
        elif mode is not None:
            assert b<U and slack>2*L**4*e
            assert all(d*den>n for d,n in zip((gap,max(0,z-q-e)**2/(32*z),slack/L**4),mode))
            assert orders==('2'+name+'01','2'+name+'10')
            assert score==HALF+obs(seq,e/2)[0]
    for bad in (profile[1:],(Q(0),)+profile[1:],(profile[1],)+profile[1:],profile[:-1]+(Q(1),)):
        try:
            solve(bad)
        except ValueError:
            continue
        raise AssertionError('selector domain')
    assert solve(tuple(Q(i,8) for i in range(1,8))) is None
    return len(cases)


def verify(root):
    sys.path.insert(0,str(root/'n7/weak_search'))
    sys.dont_write_bytecode=True
    import small_rule,verify,exact
    for module,rel in ((small_rule,'weak_search/small_rule.py'),(verify,'weak_search/verify.py'),
                       (exact,'core/exact.py')):
        assert Path(module.__file__).resolve()==(root/'n7'/rel).resolve()
    return examples(small_rule.solve,verify.walk)


def replay(baseline):
    with TemporaryDirectory(prefix='n7-insertion-') as tmp:
        tmp=Path(tmp)
        files=['n7/core/exact.py']+['n7/weak_search/'+p for p in (
            'run.sh','verify.py','small_rule.py','insertion.md','boundary.md')]
        assert sha256(baseline.read_bytes()).hexdigest()==SRC
        with ZipFile(baseline) as z:
            for name in files:
                assert z.namelist().count(name)==1
                data=z.read(name)
                assert sha256(data).digest()==sha256((ROOT/name).read_bytes()).digest()
                (tmp/name).parent.mkdir(parents=True,exist_ok=True)
                (tmp/name).write_bytes(data)
        env=dict(PATH=os.environ['PATH'],PYTHON=sys.executable,PYTHONDONTWRITEBYTECODE='1',
                 PYTHONNOUSERSITE='1')
        p=subprocess.run(['sh','n7/weak_search/run.sh'],cwd=tmp,env=env,stdout=subprocess.PIPE,
                         stderr=subprocess.STDOUT,check=False)
        assert p.returncode==0 and b'[FAIL]' not in p.stdout
        rows=p.stdout.decode().splitlines()
        required=['495 exact four-observation insertions','3564 all 5,040 orders',
                  '4563 all 5,040 orders',"threshold equality 4563 global optimum ('2456310',)",
                  "threshold equality 3564 global optimum ('2356410',)",'8 full small-tail scans']
        assert len(rows)==len(required)
        for line,prefix in zip(rows,required):
            assert line.startswith('[PASS] '+prefix)
        return verify(tmp),sha256(p.stdout).hexdigest()


def main():
    if not __debug__:
        raise RuntimeError('enable assertions')
    parser=argparse.ArgumentParser()
    parser.add_argument('--baseline',type=Path)
    args=parser.parse_args()
    algebra()
    insertions()
    if args.baseline:
        n,digest=replay(args.baseline)
        print('[PASS] frozen weak_search/run, stdout SHA256',digest)
    else:
        n=verify(ROOT)
    print(f'[PASS] weak insertion and boundary, 8 identities, 495 insertions, {n} independent 5,040-order scans')


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        import traceback
        loc=traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL] weak insertion',type(exc).__name__,loc.name,loc.lineno,str(exc)[:110])
        raise SystemExit(1)
