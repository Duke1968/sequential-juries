"""Independent grid, conditional histories and moment prices for position six."""
from fractions import Fraction as F
from itertools import product
from functools import cache
from math import ceil,prod
from second import moment,plus
N=320
U=1<<40
B=F(3,5)
C=F(2,5)
def up(x,y):
    return -(-x//y)

@cache
def last_two(i,k):
    table=[0]*(N+1)
    if max(i,k)<4:
        return table
    for j in range(N-1,-1,-1):
        a,b=F(j,N),F(j+1,N)
        if max(i,k)==5:
            value=(1-a)*(5-3*a)/8
        elif k==4:
            value=(1-a)*(1+b)**2/16
        else:
            value=(1+b)*(2+C*b*(1-b))*(1-plus(a,C))**2/8
        table[j]=max(table[j+1],ceil(U*value))
    return table

@cache
def after_peak(i,k):
    table=[0]*(N+1)
    if max(i,k)<3:
        return table
    if max(i,k)==5:
        return [ceil(U*F((N-x)*(23*N-9*x),32*N*N)) for x in range(N+1)]
    yes,no=last_two(i+1,k),last_two(k+1,i)
    for x in range(N-1,-1,-1):
        top=max(yes[x],table[x+1])
        for h in range(x,N):
            r=5*N*N*(x+h)//(10*N*N+2*x*(h-x))
            s=max(0,h-x-1)//2
            a=yes[r]
            b=no[s]
            # Maximize using the dissent probability endpoint favoring
            # the larger continuation.
            if b>=a:
                p,d=h+1-x,2*(h+1)
            elif h>x+1:
                p=(h-x-1)*(5*N*N-(x+1)*(x+h+2))
                d=10*h*N*N
            else:
                p,d=0,1
            top=max(top,up((d-p)*a+p*b,d))
        table[x]=top
    return table

@cache
def word_bounds(i,k,q):
    pos=after_peak(i+1,k)
    neg=after_peak(k+1,i)
    rev=[0]*(N+1)
    for j in range(N-1,-1,-1):
        rev[j]=max(rev[j+1],(j+1)*neg[j])
    values=[]
    for j in range(N):
        a,b=F(j,N),F(j+1,N)
        y=B*b
        c=min(N,int((1+B*a)*N/(2*B+q*a*(1-B*a))))
        d=min(N,int((1-y)*N/(2*B)))
        weight=B*(1+y)*(2+y-y*y)/4
        values.append(ceil(weight*pos[c]+B*B*rev[d]/N))
    return values

@cache
def words(length):
    out=[]
    for bits in product((1,-1),repeat=length-1):
        # Tree coordinates are confirmations/reversals. Convert to absolute
        # signs for counts before integrating child pairs in tree order.
        w=[1]
        for direction in bits:
            w.append(w[-1]*direction)
        n=w.count(w[-1])
        run=1
        while run<length and w[-1-run]==w[-1]:
            run+=1
        out.append((n,length-n,run))
    return out

def verify():
    floor=F(1)
    count=0
    G=768
    for h in range(8):
        Q=B*B*h/8
        q=B*B*(h+1)/8
        cap=F(0)
        for _ in range(5):
            cap=plus(cap,Q)
        for j in range(ceil(cap*G)):
            y,hiy=F(j,G),min(F(j+1,G),cap)
            T=moment(y,Q,q)
            delta=F(1,2)+B*B*T/2-B*max(hiy,B*T)
            for last in (3,4):
                if last==3 and y>F(15,16):
                    continue
                d=[max(F(1,2),1-(1-y)*2**i) for i in reversed(range(last))]+[F(1)]*(4-last)
                Z=[]
                for length in (4,3,2):
                    costs=[]
                    for i,k,r in words(length):
                        low=int(N*y/2) if r>=2 and last==4 else 0
                        high=min(ceil(N*hiy),N-N//(1<<r))
                        costs.append(F(max(word_bounds(i,k,q)[low:high]),U))
                    for m in range(3,4-length,-1):
                        a=d[m]
                        costs=[max(a*x+(1-a)*z,(x+z)/2)/a
                               for x,z in zip(costs[::2],costs[1::2])]
                    assert len(costs)==1
                    Z.append(costs[0]/prod(d[:5-length]))
                # Worst masses by summation by parts.
                budget=0
                old=0
                for index in range(3):
                    new=1-prod(d[:index+1])
                    budget+=(new-old)*min(Z[:index+1])
                    old=new
                floor=min(floor,delta-budget)
                count+=1
    if floor<=0:
        raise ArithmeticError('nonpositive sixth-position gap')
    print(f'[PASS] independent {count} cases, normalized gap factor > {int(floor*10**6)}/10^6')

if __name__=='__main__':
    verify()
