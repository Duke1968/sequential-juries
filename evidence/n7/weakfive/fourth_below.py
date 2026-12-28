"""Ordered openings. Rational enclosure for the omitted ability a5."""
from fractions import Fraction as F

def post(v,w,t):
    d=2+t*v*(w-v)
    return (w+v)/d,(w+v)*d/(4*w)

def expect(v,w,t,fn):
    if v>=w:return fn(v)
    h,p=post(v,w,t)
    l,_=post(-v,w,t)
    return p*fn(h)+(1-p)*fn(l)

def prior(q,h,t,fn):
    return expect(q/2,h,t,lambda v:expect(v,1,t,fn))

def moment(q,h,t):
    return prior(q,h,t,lambda u:u*u)

def tail(k,t,seq):
    if not seq:return F(0)
    w,*rem=seq
    if k>=max(seq):return F(0)
    return max(w-k,0)**2/(4*w)+expect(k,w,t,lambda v:tail(v,t,rem))

def upper(q,h,t,c):
    def component(v):
        k,_=post(v,c,t)
        d=2+t*v*(c-v)
        return (c+v)*d*tail(k,t,(h,q,q))
    return prior(q,q,t,lambda v:v*v+component(v)+component(-v))

def visit(box,depth=0):
    (q,r),(b,B),(s,t)=box
    b=max(b,(1+7*q)/8,F(5,8)-3*r/16)
    c=max(F(7,4),F(3,4)+17*q/8)
    t=min(t,1/(c*c))
    if b>B or t<s:return (0,0)
    if moment(q,b,t)>upper(r,B,s,c):return (1,depth)
    assert depth<40,(q,r,b,B,s,t)
    parts=[(q,r),(b,B),(s,t)]
    j=max(range(3),key=lambda i:(parts[i][1]-parts[i][0])*(2,1,1)[i])
    a,u=parts[j]
    parts[j]=(a,(a+u)/2)
    l,d=visit(parts,depth+1)
    parts[j]=((a+u)/2,u)
    m,e=visit(parts,depth+1)
    return l+m,max(d,e)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions disabled')
    q,b=F(5873,10000),F(9999,10000)
    c=F(3,4)+17*q/8
    assert moment(q,b,F(16,49))-upper(q,b,0,c)<-F(3,1000)
    print('[PASS] cross-scale bound obstruction checked exactly',flush=True)
    n,d=visit(((F(0),F(10,17)),(F(0),F(1)),(F(0),F(16,49))))
    print('[PASS] fourth-ability extension',n,'rational boxes, depth',d)
