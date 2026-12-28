"""Exact stopped insertions beyond d = K(b/2,c)."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sixstrong'))
from trio import K,theta,advance,root,rho,joint
from random import Random
from fractions import Fraction as Q

def derivative(b,c,d):
    w=b/2
    if w>=c:return 0
    r=K(w,c)
    if r>=d:return 0
    D=2+w*(c-w)
    l=(2+c*c-3*w*w)/((c+w)*D)
    kv=(2-c*c+2*c*w+w*w)/(D*D)
    return (2+b*b)/(2*b)+(2-b*b)*(l-2*kv/(d-r))/4

def value(order):
    states=root(order[0].as_integer_ratio())
    total=order[0]/4
    active=1
    final=Q()
    for j,t in enumerate(order[1:],2):
        states,g=advance(states,t.as_integer_ratio(),j)
        if j==7:final=g
        else:
            total+=g
            active+=g>0
    return total,active==6 and not final

def test(row,i):
    x,y,z,b,c,d,a=row
    h=row[i]
    if not (h<a<min(b,c,d/2,z) and d<c and b<2*c and d>K(b/2,c)):return
    if i==1 and y<=x/2:return
    if i==0 and y<a:return
    if derivative(b,c,d)>0:return
    u=x/2 if i else 0
    lam=a*(h*h-u*u)/(h*(a*a-u*u))
    omit=row[:i]+row[i+1:-1]
    swap=row[:i]+(a,)+row[i+1:-1]
    prev,canonical=value(row)
    delete,_=value(omit)
    future,_=value(swap)
    assert (1-lam)*delete+lam*future>prev,(row,i)
    if canonical:
        A=sorted(row)
        codes=[''.join(str(A.index(v)) for v in o) for o in (row,omit+(a,h),swap+(h,))]
        vals=[rho(A,o) for o in codes]
        assert vals==[joint(A,o) for o in codes]
        assert max(vals[1:])>vals[0]
    return i,b<c,b<c/2,canonical

def run():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(8803)
    tests=[]
    for _ in range(13000):
        x,h,a,z,b,d,c=[Q(v,240) for v in rng.sample(range(1,240),7)]
        h,a,z,b,d,c=sorted([h,a,z,b,d,c])
        for B,C,D in [(b,c,d),(c,d,b),(d,c,b)]:
            for i in (0,1):
                row=[x,z,B,C,D,a]
                row.insert(i,h)
                r=test(tuple(row),i)
                if r:tests.append(r)
    stats=[sum(v) for v in zip(*tests)]
    assert len(stats)==4 and all(stats)
    print('[PASS]',len(tests)-stats[0],'first and',stats[0],'second insertions with d > K(b/2,c),',
          stats[1],'b < c,',stats[2],'b < c/2,',stats[3],'canonical')
if __name__=='__main__':
    try:run()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
