"""Uniform coefficient bounds for the 2-2 cost and its partial derivatives."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'descending'))
from coefficients import P,Q,terms,fractions,Poly,QQ,h,j,t
R=Q('.09')
def bound(p):
    lo=hi=Q(0)
    for m,a in terms(p):
        if sum(m)==0:
            lo+=a
            hi+=a
        else:
            v=a*R**sum(m)
            lo+=min(v,0)
            hi+=max(v,0)
    return lo,hi
def absbound(p):
    lo,hi=bound(p)
    return max(-lo,hi)
def series(p,q,n):
    """Total-degree n polynomial and simultaneous bounds for error and gradient."""
    lower=bound(q)[0]
    assert lower>0
    c,out=q.coeff_monomial(1),P(0)
    for i in range(n+1):
        z=Poly.from_dict({m:a/c for m,a in p.terms() if sum(m)==i},h,j,t,domain=QQ)
        p-=z*q
        out+=z
    assert all(sum(m)>n for m,a in terms(p))
    v=absbound(p)/lower
    v1=[(absbound(p.diff(x))+v*absbound(q.diff(x)))/lower for x in (h,j,t)]
    return out,[v]+v1
def raw(data,weights):
    """Keep every cancellation through degree four before bounding."""
    combined=sum((v*w for (v,err),w in zip(data,weights)),P(0))
    errors=[sum(e[i]*abs(w) for (_,e),w in zip(data,weights)) for i in range(4)]
    result=[]
    for p,e in zip([combined]+[combined.diff(x) for x in (h,j,t)],errors):
        lo,hi=bound(p)
        result.append((lo-e,hi+e))
    return result
def check():
    if not __debug__: raise RuntimeError('enable assertions')
    data=[series(p,q,4) for p,q in fractions()]

    def test(weights,*bounds):
        for (lo,hi),(a,b) in zip(raw(data,weights),bounds):
            assert isinstance(lo,Q) and isinstance(hi,Q)
            assert Q(a)<lo<=hi<Q(b)
    test([0,1,0,0,0,0,0],('.606','.829'))
    test([1,Q(1,8),0,0,0,0,0],('-.046','.001'))
    test([0,1,0,0,1,0,0],('.429','.538'),('-.015','.120'),('.217','.310'),('-.792','-.584'))
    test([0,0,0,1,0,0,1],('-.082','-.020'),('.308','.407'),('-.176','-.128'),('.031','.076'))
    test([1]+[Q(1,4),Q(-1,2),Q(1,4)]*2,('.035','.058'),('.023','.051'),('.042','.068'),('-.122','-.079'))
    print('[PASS] sharp suffix, seven differences, two scalar and twelve first-order bounds')

if __name__=='__main__':
    try: check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
