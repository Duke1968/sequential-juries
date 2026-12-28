"""Nine voters. Position six. Upper and lower bounds in strongest units."""
from fractions import Fraction as R
from functools import lru_cache
from math import prod,ceil
from seventh import lower,weights

N=256
CAP=R(2,5)
S=2**22

@lru_cache(None)
def transitions(x):
    u,t=R(x,N),R(x+1,N)
    for_h=[]
    for h in range(x,N):
        v,w=R(h,N),R(h+1,N)
        a=int(N*(u+v)/(2+u*(v-u)*CAP))
        e=max(0,(h-x-1)//2)
        lo=R(0) if t>=v else (1-t/v)*(2-t*(t+w)*CAP)/4
        hi=(1-u/w)/2
        for_h.append((a,e,lo,hi))
    return for_h

@lru_cache(None)
def loss(i,l,r=3):
    out=[0]*(N+1)
    if max(i,l)+r<=5:
        return out
    if max(i,l)==5:
        for x in range(N):
            u=R(x,N)
            out[x]=ceil(S*(1-u-R(3,4)**(r-1)*(1-u*u)/2))
        return out
    if r==2:
        assert max(i,l)==4 and min(i,l)<=2
        for x in reversed(range(N)):
            u,v=R(x,N),R(x+1,N)
            if i==4:
                y=(1+u)/(2+CAP*u*(1-u))
                val=(1-y)**2*(1+v)*(2+CAP*v*(1-v))/8
            else:
                val=(1-u)*(1+v)**2/16
            out[x]=max(out[x+1],ceil(S*val))
        return out
    assert r==3
    A,B=loss(i+1,l,2),loss(l+1,i,2)
    for x in reversed(range(N)):
        val=max(A[x],out[x+1])
        for a,e,p,q in transitions(x):
            gap=B[e]-A[a]
            val=max(val,A[a]+ceil(gap*(q if gap>0 else p)))
        out[x]=val
    return out
def test(b,Qn=512,Tn=8):
    best=1
    cells=0
    @lru_cache(None)
    def maxd(i,l):
        a=loss(l+1,i)
        out=[R(0)]*(N+1)
        for x in reversed(range(N)):
            out[x]=max(out[x+1],R(x+1,N)*b*b*a[x]/S)
        return out
    for j in range(Tn):
        lo=b*b*j/Tn
        q=b*b*(j+1)/Tn
        wd=weights(q)
        cap=0
        for i in range(5):
            cap=(1+cap)/(2+lo*cap*(1-cap))
        @lru_cache(None)
        def leaf(i,l,run):
            table=[]
            for k in range(N-N//(2**run)):
                a=R(k,N);c=R(k+1,N)
                z=(1+b*a)/(2*b+q*a*(1-b*a))
                p=(1+b*c)*(2+b*c*(1-b*c))/4
                g=b*p*loss(i+1,l)[min(N,int(N*z))]/S
                d=maxd(i,l)[min(N,int(N*(1-b*c)/(2*b)))]
                table.append(g+d)
            return table
        for step in range(Qn):
            y=R(step,Qn)
            if y>=cap:break
            Y=min(cap,y+R(1,Qn))
            L=lower(y,q,wd,lo)
            d=[max(R(1,2),1-2**(3-j)*(1-y)) for j in range(4)]
            def Z(j):
                def rec(i,l,r):
                    if i+l==4-j:
                        start=y/2 if not copy and r>=2 else R(0)
                        return max(leaf(i,l,r)[int(N*start):ceil(N*Y)],default=0)
                    a,c=rec(i+1,l,r+1),rec(l+1,i,1)
                    D=d[i+l+j]
                    return max(a+(1-D)/D*c,(a+c)/(2*D))
                return rec(1,0,1)/prod(d[:j+1])
            for copy in (False,True):
                if copy:
                    if y>R(15,16):continue
                    d=d[1:]+[R(1)]
                cells+=1
                A=0;P=1;B=1
                for j in range(3):
                    B=min(Z(j),B)
                    A+=B*P*(1-d[j]);P*=d[j]
                g=R(1,2)+b*b*L/2-b*max(Y,b*L)-A
                if g<best:best=g
    if best<=R(2,1000):
        raise ArithmeticError('sixth position bound too weak')
    print(f'[PASS] {cells} cases, normalized gap factor > {int(best*10**6)}/10^6')
if __name__=='__main__':
    test(R(3,5),512,6)
