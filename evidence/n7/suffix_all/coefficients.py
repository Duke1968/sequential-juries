"""Exact positivity proof for suffix comparison. Python standard library only."""
from math import comb
from itertools import product


def after(i,j,k,u,t,short):
    seq=[]
    for v in (u,-u):
        s=i+v
        D=2+t*v*(i-v)
        r=j*D-s
        if short:
            seq.append((4*k*s*r*r,D))
        else:
            E=2*D*D-t*s*(j*D+s)
            seq.append((s*r*(k*E+D*r)**2,D*D*E))
    (n,d),(m,e)=seq
    return n*e+m*d,d*e


def margin(a,q,y,t,mode):
    b=q+(2 if mode=='short' else 1)*a*(1-q)
    u=a*y
    f,w=after(a,1,b,u,t,False)
    if mode=='swap':
        e,d=after(b,1,a,u,t,False)
        return 16*(b-a)*(a*b-u*u)*d*w+e*w-f*d
    e,d=after(1,b,a,u,t,mode=='short')
    return 16*b*(1-a)*(a-u*u)*d*w+e*w-f*d


def powers(values):
    n=len(values)
    out=[0]*n
    fac=1
    pol=[1]
    for i in range(n):
        c,rem=divmod(values[0],fac)
        assert not rem
        if c:
            for j,u in enumerate(pol):
                out[j]+=c*u
        values=[y-x for x,y in zip(values,values[1:])]
        pol=[(pol[j-1] if j else 0)-i*(pol[j] if j<len(pol) else 0) for j in range(len(pol)+1)]
        fac*=i+1
    return out


def axis(arr,degs,j,op):
    n=degs[j]+1
    stride=1
    for d in degs[j+1:]:
        stride*=d+1
    for h in range(0,len(arr),n*stride):
        for b in range(h,h+stride):
            line=arr[b:b+n*stride:stride]
            if any(line):
                arr[b:b+n*stride:stride]=op(line)


def divide(vals):
    assert sum(vals)==0
    s=0
    for i,v in enumerate(vals):
        s+=v
        vals[i]=s
    return vals


def dropq(line):
    assert line[0]==0
    return line[1:]+[0]


def transform(deg,a,b,d):
    # y=(a+b*X)/(d*(1+X))
    M=[]
    for i in range(deg+1):
        row=[]
        for j in range(deg+1):
            m=d**(deg-j)*sum(comb(j,k)*a**(j-k)*b**k*comb(deg-j,i-k)
                            for k in range(max(0,i+j-deg),min(i,j)+1))
            if m:row.append((m,j))
        M.append(row)
    return lambda line:[sum(m*line[j] for m,j in row) for row in M]


def make(mode):
    degs={'short':(30,4,27,11),'full':(40,5,36,18),'swap':(40,10,36,18)}[mode]
    grid=product(*(range(d+1) for d in degs))
    out=[margin(*idx,mode) for idx in grid]
    for j in [3,1,2,0]:
        axis(out,degs,j,powers)
    if mode!='short': axis(out,degs,0,divide)
    if mode=='swap': axis(out,degs,1,dropq)
    return out,degs


def test(mode):
    out,ds=make(mode)
    cuts=[(0,1,1),(8,15,15),(0,1,1),(0,1,1)]
    if mode=='swap':
        cuts=[(1,2,2),(0,1,1),(0,1,1),(0,1,1)]
    if mode=='short':
        cuts=[(0,1,2),(1,2,2),(0,1,1),(0,1,1)]
    for j in [1,2,0,3]:
        axis(out,ds,j,transform(ds[j],*cuts[j]))
    stride=(ds[1]+1)*(ds[2]+1)*(ds[3]+1)
    assert max(out[::stride])>0
    assert min(out)>=0
    if mode=='swap':assert out[0]>0
    print('[PASS] suffix',mode,'coefficients',len(out))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('[FAIL] assertions required')
    try:
        for mode in ('short','full','swap'):
            test(mode)
    except Exception as exc:
        raise SystemExit('[FAIL] suffix coefficients '+type(exc).__name__)
