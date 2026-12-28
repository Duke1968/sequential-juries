"""Exact fixed-order comparisons for the three opening positions."""
from fractions import Fraction as Q
from random import Random
from check import K,theta,joint,rho,advance,root

def a_slope(v,b,c,d):
    def support(q,t):
        D=2+q*(t-q)
        p=(t+q)*D/(4*t)
        dp=(2+t*t-3*q*q)/(4*t)
        dk=(2-t*t+2*t*q+q*q)/(D*D)
        return p,dp,K(q,t),dk
    if v>=b:return Q(1,2)
    p,dp,s,ds=support(-v,b)
    if s>=c:B,Bp=s,1
    else:
        r,dr,w,dw=support(s,c)
        g=max(0,d-w)**2/(4*d)
        gp=-max(0,d-w)/(2*d)
        B=r*(w+g)
        Bp=dr*(w+g)+r*dw*(1+gp)
    return Q(1,2)-dp*B-p*ds*Bp

def trial(row,i):
    x,y,z,b,c,d,a=row
    h=row[i]
    if not (h<a<min(b,c,d) and d<c):return
    if b<2*c and d>K(b/2,c):return
    if c>theta(b) and a_slope(z/2,b,c,d)<0:return
    if i==1 and x/2>=h:return
    if i==2 and (y<=x/2 or K(-x/2,y)>=h):return
    if i==2:u=K(-x/2,y)
    elif i==1:u=x/2
    else:u=0
    lam=a*(h*h-u*u)/(h*(a*a-u*u))
    omit=row[:i]+row[i+1:-1]
    swap=row[:i]+(a,)+row[i+1:-1]
    A=sorted(row)
    def run(o):
        states=root(o[0].as_integer_ratio())
        value=o[0]/4
        active=0
        final=0
        for j,t in enumerate(o[1:],2):
            states,g=advance(states,t.as_integer_ratio(),j)
            if j==7:final=g
            else:
                value+=g
                active+=g>0
        return value,active,final
    v,m,r=run(row)
    D,_,_=run(omit)
    W,_,_=run(swap)
    assert (1-lam)*D+lam*W>v,(row,i)
    if not r and m==5:
        codes=[''.join(str(A.index(t)) for t in o) for o in (row,omit+(a,h),swap+(h,))]
        values=[rho(A,o) for o in codes]
        assert values==[joint(A,o) for o in codes]
        assert values[0]<max(values[1:])
    return i,b<2*c,c>b,m==5 and not r,c>theta(b)

def run():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(871)
    results=[]
    for _ in range(2000):
        x,y,h,a,b,c,d=[Q(v,160) for v in rng.sample(range(1,160),7)]
        h,a,d,c,b=sorted([h,a,b,c,d])
        for B,C in [(b,c),(c,b)]:
            for i in range(3):
                w=[x,y,B,C,d,a]
                w.insert(i,h)
                r=trial(tuple(w),i)
                if r:results.append(r)
    cnt=[sum(i==j for i,*_ in results) for j in range(3)]
    extra=[sum(v) for v in list(zip(*results))[1:]]
    assert all(cnt+extra)
    print('[PASS]',*cnt,'exact comparisons by opening position,',extra[0],'b < 2c,',extra[1],'c > b,',extra[2],'canonical k=6,',extra[3],'slope extension')
if __name__=='__main__':
    try:run()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
