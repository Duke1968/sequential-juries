"""Exact stopped insertions on the positive-slope region, including b < d."""
from slope import K,derivative,Random,Q,rho,joint,sys,value

def trial(row,i):
    x,y,z,b,c,d,a=row
    h=row[i]
    if not (h<a<min(z,b,d/2) and d<c and d<=2*b and b<2*c):return
    if i==1 and y<=x/2:return
    if i==0 and y<a:return
    logSlope=derivative(b,c,d)
    if logSlope<=0:return
    R=K(b/2,c)
    p=(c+b/2)*(2+b*(c-b/2)/2)/(4*c)
    L0=p*(d-R)**2/(8*d)
    Z=16*c*L0*logSlope
    if b<d*7/8 and (Z>b/3 or Z>d-R):return
    assert Z<=b/3 and Z<=d-R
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
    return i,b<c,z<Z,canonical,b<d

def run():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(8804)
    results=[]
    for j in range(3000):
        x,h,a,z,b,d,c=rng.sample(range(1,1000),7)
        d,c,b=sorted(rng.sample(range(720,1000),3))
        if j%2:b,c=c,b
        if j%4==0:b,d,c=d,c,b
        x,h,a,z=rng.sample(range(1,80 if j%3==0 else 550),4)
        h,a,z=sorted([h,a,z])
        if j%5==0:x=rng.randrange(551,719)
        for i in (0,1):
            row=[x,z,b,c,d,a]
            row.insert(i,h)
            r=trial(tuple(Q(v,1000) for v in row),i)
            if r:results.append(r)
    stats=[sum(v) for v in zip(*results)]
    assert len(stats)==5 and all(stats)
    print('[PASS]',len(results)-stats[0],'first and',stats[0],'second positive-slope comparisons,',
          stats[1],'b < c,',stats[2],'small-z branches,',stats[3],'canonical,',stats[4],'b < d')
if __name__=='__main__':
    try:run()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
