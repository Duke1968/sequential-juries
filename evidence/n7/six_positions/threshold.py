"""Threshold for B6=B5. Return q,u such that the cutoff is q+sqrt(u)."""
from fractions import Fraction as Q
from pathlib import Path
import sys

root=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(root/'n7/core'),str(root)]
from six_pool import REPRESENTATIVES

def cmp(a,b):
    """Exact comparison of two nonnegative square-root expressions."""
    x,u=a
    y,v=b
    if x>y: return -cmp(b,a)
    w=u-v-(y-x)**2
    if w<0: return -1
    z=w*w-4*v*(y-x)**2
    return (z>0)-(z<0)

def data(word,a):
    live={}
    def walk(i,j,p,q):
        if j==4 or i-j==4: return max(p,q)
        if i==5:
            r=abs(p-q)/(p+q)
            live[r]=live.get(r,0)+p+q
            return max(p,q)
        b=a[int(word[i])-2]
        z=max(Q(-1),min(Q(1),(q-p)/((p+q)*b)))
        t=(1-z)/2
        l=b*(1-z*z)/4
        plus=p*(t+l)
        minus=q*(t-l)
        return ((walk(i+1,j+1,plus,minus) if z<1 else 0)
              + (walk(i+1,j,p-plus,q-minus) if z>-1 else 0))
    score=walk(0,0,Q(1,2),Q(1,2))
    return score,live

def threshold(strong):
    """Input the five strongest, sorted increasingly. Clamp the cutoff to a3."""
    a=tuple(map(Q,strong))
    if len(a)!=5 or not 0<a[0]<a[1]<a[2]<a[3]<a[4]<1:
        raise ValueError("expected five strictly increasing abilities in (0,1)")
    rows=[data(o[:5],a) for o in REPRESENTATIVES]
    best=max(v for v,_ in rows)
    out=a[0],Q(0)
    for v,mass in rows:
        A=B=C=Q(0)
        knots=sorted(r for r in mass if r<a[0])
        for r,s in zip(knots,knots[1:]+[a[0]]):
            A+=mass[r]
            B+=mass[r]*r
            C+=mass[r]*r*r
            D=B+2*(best-v)
            if A*s*s-2*D*s+C<0: continue
            q=D/A
            cut=q,q*q-C/A
            if cmp(cut,out)<0: out=cut
            break
    return out

def check():
    if not __debug__:raise RuntimeError('enable assertions')
    from n7.single.rule import six_orders
    from n7.five_last.witnesses import likelihood
    from random import Random
    rng=Random(45612)
    for i in range(10):
        vals=(59,93,97,99,187) if not i else sorted(rng.sample(range(10,1999),5))
        a=tuple(Q(x,2000) for x in vals)
        z=threshold(a)
        best=max(likelihood(o[:5],(0,0)+a)[0] for o in REPRESENTATIVES)
        assert cmp(z,(a[0],0))<=0 and z[1]>=0
        l,h=Q(0),a[0]
        for _ in range(20):
            m=(l+h)/2
            if cmp(z,(m,0))<0:h=m
            else:l=m
        tests=[l,h,a[0]/2]
        if not i:
            tests+=[Q(45,2000),Q(50,2000)]
            assert tests[-2]<l<h<tests[-1]
            assert cmp(z,(Q(4584,200000),0))>0 and cmp(z,(Q(4585,200000),0))<0
        for x in tests:
            if x==0 or x==a[0]:continue
            W,score=six_orders((x,)+a,exhaustive=True)
            assert (score==best)==(cmp(z,(x,0))>=0)
            if not i and x==Q(50,2000):
                assert W==('245631',)
                assert likelihood('345621',(0,x)+a)[0]==best<score
    print('[PASS] exact sixth-voter cutoffs bracketed on ten profiles, including a change of optimal prefix')

if __name__=='__main__':check()
