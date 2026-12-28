"""Rebuild active-pair inequalities from vote-conditioned moments and probabilities."""
from fractions import Fraction as F
from math import comb, prod, factorial
from sympy.polys.rings import ring
from sympy import ZZ
from collections import defaultdict

R,v,w,t=ring('v,w,t',ZZ)
one=R.one

def require(condition,tag):
    if not condition:
        raise ValueError(tag)

def positive(poly,name,allow_zero=False):
    # On each axis compute degree-n Bernstein control values, scaled by d^n n!.
    co=dict(poly)
    shape=[max(idx[j] for idx in co)+1 for j in range(3)]
    for j,(a,d) in enumerate(((0,2),(1,2),(0,4))):
        n=shape[j]-1
        out=defaultdict(int)
        for ix,c in co.items():
            m=ix[j]
            for i in range(m+1):
                if not a and i!=m:
                    continue
                num=int(c)*comb(m,i)*a**(m-i)*d**(n-m)
                # n!/C(n,i) is integral. Degree elevation sends x^i to C(k,i)/C(n,i).
                num*=factorial(i)*factorial(n-i)
                for k in range(i,n+1):
                    key=ix[:j]+(k,)+ix[j+1:]
                    out[key]+=num*comb(k,i)
        co=out
    n=prod(shape)
    positive=sum(x>0 for x in co.values())
    require(min(co.values())>=0 and (allow_zero or positive==n),name+' sign')
    print('[PASS]',name,positive,'positive,',n-positive,'zero controls',flush=True)

def pair(r,a,b):
    h=2+t*r*(a-r)
    s=a+r
    q=h*h
    z=s*s
    # Match relative signs, retaining the first branch probability.
    post=[((b*h+e*s)*h,2*q+t*e*s*(b*h-e*s)) for e in (1,-1)]
    joint=s*(b*h+s)*post[0][1],16*a*b*q
    moment=s*h*((b*b*q+3*z)*q-2*t*z*(b*b*q+z)),4*a*((2*q-t*z)**2-t*t*b*b*z*q)
    return post,joint,moment

def sub(A,B):
    x,y=A
    z,u=B
    return x*u-z*y,y*u

def verify():
    h=F(11,20)
    high=F(79,50)*(7*h/16)**2
    low=F(7,8)*(3*h/8)
    advantage=(1-F(9,64)*h*h)*(1-h*h)/4
    require(1+F(16,25)**2+F(16,25)**4<F(79,50) and
            high<low and (high+3*low)/4<advantage,'small opening')
    require(F(2)/(F(33,16)**2)>F(7,16)
            and (2+F(25,64)*(F(7,8)-F(7,18)))>F(3,2)*(1+F(25,64)),'tail slope')
    print('[PASS] small opening and confirmation slope',flush=True)
    moment=[]
    for r,tag in ((v,'agree'),(-v,'split')):
        old,L,m=pair(r,one,w)
        new,N,n=pair(r,w,one)
        for a,b,e in zip(new,old,('confirm','dissent')):
            positive(sub(a,b)[0].exquo(1-w),tag+' '+e)
        x,y=sub(L,N)
        positive(x.exquo(1-w),tag+' mass loss')
        positive(((1-w*w)*y-8*w*x).exquo(1-w).exquo(t),tag+' mass cap')
        moment.append(sub(n,m))
    (a,b),(c,d)=moment
    positive((100*(a*d+b*c)-3*(2-3*t)*(1-w*w)*b*d).exquo(1-w),'second moment gain')

if __name__=='__main__':
    try:
        verify()
    except ValueError as exc:
        print('[FAIL]',exc)
        raise SystemExit(1)
