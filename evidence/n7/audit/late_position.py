"""Late-position audit. No production imports or previous certificates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product,combinations_with_replacement
import sympy as sp

def verify(test,reason):
    if not test:
        raise SystemExit("[FAIL] "+reason)

def formulas():
    C,b,v,t,B,z=sp.symbols("C b v t B z")
    n=0
    def eq(a,b,label):
        nonlocal n
        verify(sp.cancel(a-b)==0,label)
        n+=1
    D=lambda s,h:2+t*s*(h-s)
    K=lambda s,h:(h+s)/D(s,h)
    P=lambda s,h:(h+s)*D(s,h)/(4*h)
    I=(b*b-v*v)*(1-t*v*v)**2/((2-t*v*v)**2-t*t*v*v*b*b)
    eq(sum(P(i*v,b)*K(i*v,b)**2 for i in (-1,1))-v*v,I,"moment increment")
    eq(sum(P(i*v,C)*K(i*v,C) for i in (-1,1))*2*C-C*C,v*v,"strongest score")
    eq(2*C*v-C*C-v*v,-(C-v)**2,"stopped score")
    F=(1-z)**2/((2-z)**2-z*B)
    eq((4-3*z)*((2-z)**2-z*B)-16*(1-z)**2,z*(4*(1-B)+3*z*(B-z)),"coarse increment")
    eq(F.diff(z)*((2-z)**2-z*B)**2,(1-z)*(-4+B+(2+B)*z),"monotone increment")
    H=z+(B-z)*F
    k=(B-z)/(1-z)
    eq(H.diff(z,2),2*(k**3+16-8*k+4*z*(1-k))/(4-k*z)**3,"convexity")
    eq(H.diff(z).subs(z,0),(3-B+B**2/4)/4,"beta")
    for i in [-1,1]:
        eq(K(i*v,C).diff(C),2*(1-t*v*v)/D(i*v,C)**2,"ability endpoint")
        eq(K(i*v,C).diff(v),i*(2-t*(C*C-2*i*C*v-v*v))/D(i*v,C)**2,"prior endpoint")
        eq(P(i*v,C).diff(C),i*v*(t*(C*C+v*v)-2)/(4*C*C),"probability")
        eq((4*C*P(i*v,C)).diff(v),i*(2+t*(C*C-3*v*v)),"weight prior")
        eq((4*C*P(i*v,C)).diff(C),2+2*i*t*C*v,"weight ability")
    d=C+v
    Dp=D(v,C)
    q=d/Dp
    eq((d*(Dp-d)**2/(4*Dp)).diff(C),(Dp-d)*(1-3*q+t*v*q*(1+q))/4,"one final confirmation")
    eq((z*(1-z)*(3-z)**2).diff(z),(3-z)*(3-9*z+4*z*z),"tie envelope")
    eq((1-z)**2/4+(1-z)*(1+z)**2/32,(1-z)*(3-z)**2/32,"two final dissent")
    a=z*b
    eq(P(a,b)*(b-K(a,b))**2/(4*b),
       b*(1+z)*(1-z)**2*(1+t*b*b*z)**2/(16*(2+t*b*b*z*(1-z))),"two final confirmation")
    eq((1-z*z)/4-z*(1-z)**2/8-(1-z)/4,z*(1-z*z)/8,"terminal confirmation slope")
    print(f"[PASS] {n} independent moment, endpoint and terminal identities")

def branches():
    allm={0:{0}}
    for j in range(1,6):
        new=set()
        for m in allm[j-1]:
            if m+j-1==8: continue
            for i in (-1,1):
                new.add(1+i*m)
        verify(new==set(range(max(2,2*j-6)-j,min(j,8-j)+1,2)),"margin state")
        allm[j]=new
    for j in [4,5]:
        for h in allm[j]:
            if j+h==8:continue
            for i in (-1,1):
                new=1+i*h
                verify((i*h>0)==(j+1+new==8),"live after C")
                if i*h<=0 and j==4:
                    verify(new==(1 if h==0 else -1),"terminal sign")
    retained=live=0
    for i,j,k,m in product((-1,1),repeat=4):
        votes=[1,i,i*j,i*j*k,i*j*k*m]
        alive=max(Counter(votes).values())<4
        keep=(i<0 or j==m) if k==-1 else ((i<0 or j<0) and m<0)
        verify(not keep or alive,"suppressed sixth gain")
        retained+=keep
        live+=alive
    verify((retained,live)==(9,10),"ADO retained histories")
    print("[PASS] All margin transitions and 9/10 live ADO branches retained through five")

def caps():
    # Tied caps included. Grid ranks represent all weak order types up to
    # relabelling, for the next ability-cell edge and the ordered cap list.
    tests=0
    for bits in [2,3,4]:
        masks=range(1<<bits)
        for row in combinations_with_replacement(range(bits+3),bits):
            vals=(*row,bits+2)
            for m in masks:
                free=[j+1 for j in range(bits) if m>>j&1]
                fail=False
                for w in range(bits+2):
                    legal=[j for j in [0]+free if vals[j]>w]
                    if bits==2:
                        used=(2 if w>=vals[1] else 1 if w>=vals[0] and m&1
                              else 2 if w>=vals[0] else 0)
                        if used not in [0]+free:used=None
                    else:
                        used=0
                        if w>=vals[0]:
                            bit=next(1<<j for j in range(bits) if vals[j+1]>w)
                            while bit<(1<<bits) and not m&bit:bit*=2
                            used=bit.bit_length() if bit<(1<<bits) else None
                    verify(used==(min(legal) if legal else None),"cap charge")
                    verify(not fail or used is None,"early break")
                    fail=used is None
                    if used is not None:
                        # Any originally assigned cap still dominates the removed one.
                        verify(all(vals[j]>=vals[used] for j in legal),"exchange")
                    tests+=1
                first,second=sorted(
                    [vals[j] for j in free]+[vals[0]]*2,reverse=True)[:2]
                if bits==2:
                    verify(first==(vals[2] if m&2 else vals[1] if m else vals[0]),"two-bit suffix")
                if bits==3:
                    b=vals[3] if m&4 else vals[2] if m&2 else vals[1] if m else vals[0]
                    a=vals[2] if m&6==6 else vals[1] if m&6 and m&1 else vals[0]
                    verify((b,a)==(first,second),"three-bit suffix")
                if bits==4:
                    b=a=vals[0]
                    for j in range(4):
                        if m&(1<<j): a,b=b,vals[j+1]
                    verify((b,a)==(first,second),"four-bit suffix")
    print(f"[PASS] {tests} cap transitions, including tied caps, exhaustion and ordered suffixes")
def cover():
    S=1<<20
    for n in [32,64,128,256,512]:
        verify(S%n==0 and S%(n*n)==0,"grid alignment")
        for k in range(n):
            j=k//2
            verify(2*j<=k<k+1<=2*(j+1),"first posterior cell")
    for low,high in [(Q(6,5),Q(5,4)),(Q(5,4),Q(7,5)),(Q(5,4),Q(3,2))]:
        a,b=int(low*S),-int((-high*S)//1)
        verify(Q(a,S)<=low<high<=Q(b,S),"outward enclosure")
        for n in [4,8]:
            knots=[a+j*(b-a)//n for j in range(n+1)]
            verify((knots[0],knots[-1])==(a,b) and all(x<y for x,y in zip(knots,knots[1:])),"shared knots")
    for c,C,T in [(Q(1199,1000),Q(5,4),Q(695,1000)),(Q(5,4),Q(3,2),Q(641,1000))]:
        verify(2+T*(c*c-3)>0 and 2-2*T*C>0 and 2-T*(1+C)>0,"weight rectangle")
    verify(Q(33,64)>Q(25,49) and Q(33,64)*2<3*Q(139,200)-1,"confirmation sign")
    a,b=Q(40692,100000),Q(40694,100000)
    verify(3-9*a+4*a*a>0>3-9*b+4*b*b and b*(1-a)*(3-a)**2<Q(13,8),"F0")
    verify(Q(3,2)*Q(7,2)/8<Q(5,6),"F2")
    knots=(0,10,11,12,14,16)
    for x,y,r in product(range(16),repeat=3):
        hits=[x<14,x>=14 and y<12]
        hits.extend(x>=14 and y>=12 and u<=r<v for u,v in zip(knots,knots[1:]))
        verify(sum(hits)==1,"lower fifth partition")
    print("[PASS] Cell alignment, ratio endpoints, terminal signs and seven lower-fifth rectangles")

if __name__=='__main__':
    formulas()
    branches()
    caps()
    cover()
