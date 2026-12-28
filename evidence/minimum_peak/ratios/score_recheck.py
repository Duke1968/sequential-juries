"""Cross-check by evaluating endpoint scores in strongest units."""
from fractions import Fraction as R
from regions import TABLE

def homogeneous(x,c,t):
    if t==0 or x>=c:
        return x
    return c-(c-x)*(c+x)*R(3,4)**(t-1)/(2*c)

def ballot(x,h,f):
    if x>=h:
        return f(x)
    a=(h+x)/2
    d=h-a
    return (a*f(a)+d*f(d))/h

def check(k,B,H):
    M=R(1)
    b=R(B,100)
    if not (b*(100+H)<=100 and 3*H*b<=100 and H<=75):
        return False
    for J in range(1,129):
        y=R(J,128)
        u=y-R(1,128)
        p=R(1)
        for _ in range(k):
            p*=max(u,R(1,2))
            u=2*u-1
        for i in range(0,H,2):
            c=b*R(min(i+2,H),100)
            low=b*R(i,100)
            A=(4+b*b)/8+low*low*(3-b*b)/32
            def tail(x):
                return homogeneous(x,c,k-2)
            def last(x):
                return ballot(x,b,tail)
            x=y*c
            U=ballot(x,M,last)
            if A<=p*x+(1-p)*U:
                return False
            x=min(y*b,(b+c)/2)
            loss=ballot(x,M,lambda z:homogeneous(z,c,k-1))-(1+x*x)/2
            if p*(A-x)<=(1-p)*loss:
                return False
    return True
if __name__=="__main__":
    for k,row in TABLE.items():
        for b,h in row:
            if not check(k,b,h):
                print("[FAIL]",k,b,h)
                raise SystemExit(1)
        print("[PASS] endpoint score comparisons n =",2*k+1)

