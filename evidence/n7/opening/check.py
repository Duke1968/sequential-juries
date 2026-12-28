"""Finite diagnostics independent of the opening proofs. Run python3 n7/opening/check.py."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import rho, joint

def score(b):
    a=sorted(b)
    order=''.join(str(a.index(x)) for x in b)
    v=rho(a,order)
    assert v==joint(a,order)
    return v

def branches(h,u):
    if abs(u)>=h:
        yield Q(1),u
    else:
        for d in (1,-1):
            den=2+d*u*(h-d*u)
            yield (h+d*u)*den/(4*h), (d*h+u)/den

def bayes(v,u=Q(0)):
    if not v:return abs(u)/2
    return sum(m*bayes(v[1:],r) for m,r in branches(v[0],u))

def classify(v):
    """Normal form by deferring deterministic votes."""
    remaining=list(v)
    states=[(Q(0),0)]
    prefix=[]
    for i in range(7):
        u=min((abs(x) for x,tally in states),default=Q(1))
        h=next((b for b in remaining if b>u),None)
        if h is None:break
        j=remaining.index(h)
        remaining=remaining[j+1:]+remaining[:j]
        prefix.append(h)
        nextstates=[]
        for x,y in states:
            for p,b in branches(h,x):
                k=y+(b>0)
                if max(k,i+1-k)<4:nextstates.append((b,k))
        states=nextstates
    return prefix+sorted(remaining,reverse=True),len(prefix)

def main():
    for v,k in [((19,1,18,2,13,12,11),461),((24,14,78,97,38,96,88),867)]:
        a=[Q(z,100) for z in v]
        z=score(a)-score(a[1::-1]+a[2:])
        assert k<z*10**6<k+1
    print('[PASS] Two exact first-pair counterexamples, each via two independent oracles')
    a=[Q(x,100) for x in [89,91,9,52,28,34,77]]
    for i in (4,5,6):
        assert score(a)>score(a[:2]+a[3:i]+[a[2]]+a[i:])
    assert score(a)<score(a[:2]+a[3:]+[a[2]])
    print("[PASS] Exact premature reinsertion counterexample and valid tail deferral")
    gen=Random(79197)
    for _ in range(140):
        a=[Q(x,100) for x in gen.sample(range(1,100),7)]
        b,k=classify(a)
        assert score(b)>=score(a)
        if k<4:
            assert score([b[k]]+b[:k]+b[k+1:])>score(b)
        if k<7 and b[k]>b[k-1]:
            assert score(b[:k-1]+[b[k],b[k-1]]+b[k+1:])>score(b)
        if k==5 and b[5]>b[3]:
            assert score(b[:3]+[b[5],b[4],b[3],b[6]])>score(b)
        v=a[:4]
        v[:2]=sorted(v[:2])
        assert bayes(v)>bayes(v[1::-1]+v[2:])
        assert bayes(a[1:4])<bayes(a[:4])
    for i,j,z,w in permutations((1,2,3,4,5,6),4):
        if i>=j:continue
        a,b,c,d=[Q(x,7) for x in (i,j,z,w)]
        assert bayes([a,b,c,d])>bayes([b,a,c,d])
    print('[PASS] 140 exact prefix comparisons, 320 four-vote swaps and 140 prepending tests')
if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc))
        raise SystemExit(1)
