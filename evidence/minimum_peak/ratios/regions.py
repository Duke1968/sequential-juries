"""Exact endpoint tests for separated top-three regions, with no third-party dependencies."""
from fractions import Fraction as Q
from math import prod

TABLE={
    4:[(55,59),(60,55),(65,48),(70,42),(75,33),(80,25)],
    5:[(50,66),(55,56),(60,49),(65,43),(70,38),(75,33),(80,25)],
    6:[(45,64),(50,58),(55,54),(60,47),(65,41),(70,37),(75,33),(80,25)],
    7:[(40,65),(45,60),(50,54),(55,50),(60,45),(65,40),(70,36),(75,33),(80,25)],
}
def weak(v,h,n):
    if v>=h or n<=0:
        return 0
    return h-v-Q(1,2)*Q(3,4)**(n-1)*(h*h-v*v)/h

def second(v,h,k):
    if v>=1:
        return 0
    r=(1-v)/2
    return v*(2*r*r+r*weak(r,h,k-2))

def run(k,B,H,L=128,D=2):
    b,h=Q(B,100),Q(H,100)
    m=1/b
    if m-h<1 or m<3*h or h>Q(3,4) or m-(1+h)/2<h:
        return Q(-1)
    best=10
    for j in range(L):
        a,y=Q(j,L),Q(j+1,L)
        p=prod(max(Q(1,2),1-(1-a)*2**i) for i in range(k))
        for top in range(H,0,-D):
            g,l=Q(top,100),Q(max(0,top-D),100)
            G=Q(1,8)+l*l*(3-b*b)/32
            if a<=(1+g)/2:
                u=min(y,(1+g)/2)
                v=(m-u)/2
                A=p*(m*m/2+G-m*u)-(1-p)*v*weak(v,g,k-1)
                best=min(best,A)
            x=g*y
            loss=x*x/2+second((m-x)/2,g,k)+second((m+l*a)/2,g,k)
            Z=p*(m*m/2-m*x)+G-(1-p)*loss
            best=min(best,Z)
    return best

if __name__=="__main__":
    for k,row in TABLE.items():
        for B,H in row:
            z=run(k,B,H)
            if z<=0:
                print("[FAIL]",2*k+1,B,H)
                raise SystemExit(1)
            print(f"[PASS] n={2*k+1} b={B}/100 h={H}/100 margin >= {int(z*10**6)}/10^6")

