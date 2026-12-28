"""Independent exact tests of the fourth-rank mixture."""
from fractions import Fraction as Q
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import advance,root,rho,joint

def gains(state,tail):
    states=[state]
    steps=[]
    for i,x in enumerate(tail,4):
        states,g=advance(states,x.as_integer_ratio(),i)
        steps.append(g)
    return steps

def check(row):
    x,y,z,h,a,b,c=row
    states=root(x.as_integer_ratio())
    for i,t in enumerate((y,z),2):
        states,_=advance(states,t.as_integer_ratio(),i)
    if all(abs(n)>=h*d for n,d,*_ in states):return None
    u=max([0]+[Q(n if count==1 else -n,d) for n,d,m,l,count in states if count in (1,2)])
    assert 0<=u<h
    lam=a*(h*h-u*u)/(h*(a*a-u*u))
    tails=[(h,b,c,a),(a,b,c,h),(b,c,a,h)]
    positive=0
    hits=False
    old=Q(0)
    new=Q(0)
    for state in states:
        n,d,m,l,count=state
        assert abs(n)>=u*d
        vals=[gains(state,tail) for tail in tails]
        hits|=bool(vals[0][3])
        old+=sum(vals[0][:3])
        v=lam*sum(vals[1][:3])+(1-lam)*sum(vals[2])
        new+=v
        assert v>=sum(vals[0][:3]),(row,'mixture')
        if abs(n)<h*d:
            assert v>sum(vals[0][:3]),(row,'strict')
            positive+=1
    assert positive and new>old
    if not hits:
        a0=sorted(row)
        codes=[''.join(str(a0.index(t)) for t in (x,y,z)+tail) for tail in tails]
        vals=[rho(a0,o) for o in codes]
        assert max(vals[1:])>vals[0]
        if u:
            assert vals==[joint(a0,o) for o in codes]
    return bool(u),not hits

def third_cases():
    from itertools import permutations
    def K(v,t):
        return v if v>=t else (t+v)/(2+v*(t-v))
    rng=Random(7011)
    tests=copying=informative=0
    for _ in range(3500):
        x,y,h,a,b,c,d=[Q(t,160) for t in rng.sample(range(1,160),7)]
        h,a,b,c,d=sorted([h,a,b,c,d])
        if y<=x/2 or K(x/2,y)<a or K(-x/2,y)>=h:continue
        for B,C,D in permutations([b,c,d]):
            m=K(B/2,C)
            A=sorted([x,y,h,a,b,c,d])
            if D>max(2*a,m):continue
            states=root(x.as_integer_ratio())
            states,_=advance(states,y.as_integer_ratio(),2)
            for i,t in enumerate((h,B,C,D,a),3):
                states,g=advance(states,t.as_integer_ratio(),i)
                if i==6:active=bool(g)
            if g:continue
            assert D<=m and (D>2*a or D<max(B,C)/2)
            old,new=[''.join(str(A.index(t)) for t in tail)
                     for tail in [(x,y,h,B,C,D,a),(x,y,a,B,C,D,h)]]
            assert rho(A,old)<rho(A,new)
            if active:assert joint(A,old)<joint(A,new)
            tests+=1
            copying+=D<=2*a
            informative+=active
    assert tests and copying and informative
    return tests,copying,informative

def trio():
    def K(v,t):
        return v if v>=t else (t+v)/(2+v*(t-v))
    rng=Random(17011)
    tests=direct=small=0
    for _ in range(40000):
        x,y,z,a,b,c,d=[Q(t,200) for t in rng.sample(range(1,200),7)]
        a,b,c,d=sorted([a,b,c,d])
        c,d=d,c
        h=min(x,y,z)
        if h>=a or d>c/2:continue
        U=K(K(x/2,y),z)
        s=0 if U>=b else K(-U,b)
        key=s<c and d<=K(-s,c)
        if not key and d>2*a:continue
        states=root(x.as_integer_ratio())
        for i,t in enumerate((y,z,b,c,d,a),2):
            states,g=advance(states,t.as_integer_ratio(),i)
            if (i<=6 and not g) or (i==7 and g):break
        else:
            assert key
            A=sorted([x,y,z,a,b,c,d])
            w=[x,y,z,b,c,d,a]
            codes=[]
            for t in [w,[i for i in w if i!=h]+[h],[a if i==h else i for i in w[:-1]]+[h]]:
                codes.append(''.join(str(A.index(i)) for i in t))
            old,delete,swap=[rho(A,o) for o in codes]
            assert old<max(delete,swap)
            tests+=1
            direct+=(U>=b)
            small+=(d<=2*a)
    assert tests and direct and small
    return tests,direct,small

def run():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(317)
    results=[]
    for _ in range(600):
        row=[Q(v,80) for v in rng.sample(range(1,80),7)]
        row[3:]=sorted(row[3:])
        for reverse in (False,True):
            if reverse:row[-2:]=row[-2:][::-1]
            r=check(row)
            if r is not None:results.append(r)
    m=sum(i for i,j in results)
    active=sum(j for i,j in results)
    assert active and m and any(i and j for i,j in results)
    print('[PASS]',len(results),'exact conditional fourth-voter mixtures,',m,'adverse histories,',active,'copying final voters')
    n,t,i=third_cases()
    print('[PASS]',n,'exact third-position swaps,',t,'with d <= 2a,',i,'informative sixth voters')
    n,t,i=trio()
    print('[PASS]',n,'exact initial-triple exclusions,',t,'with U >= b,',i,'with d <= 2a')
if __name__=='__main__':
    try:run()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
