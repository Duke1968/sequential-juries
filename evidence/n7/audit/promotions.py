"""Independent algebra, rank and branch audit for pushsix7 and pushfive7."""
from fractions import Fraction as F
from itertools import permutations, product
from collections import Counter
import sympy as sp

def verify(ok,label):
    if not ok:
        raise SystemExit("[FAIL] "+label)

def ranks():
    counts=Counter()
    words=set()
    for x,y,z,c,d,e in permutations(range(6)):
        if not (x<y<z and e<d<c): continue
        for weak in [0,1]:
            if weak and e!=0: continue
            if z<d:
                counts[6,weak]+=1
            elif e<x and z<c:
                counts[5,weak]+=1
                words.add(''.join(map(str,(x,y,z,6,c,d,e))))
    verify(counts=={(6,0):4,(6,1):1,(5,0):3,(5,1):3},"rank partition")
    verify(words=={"2346510","1246530","1346520"},"remaining fifth words")
    for A,B,C,D,E in permutations((0,1,2,4,5)):
        roles=[(C,D,E,3,B,A,6),(B,D,E,3,C,A,6),(B,C,E,3,D,A,6),
               (C,D,E,3,A,B,6),(0,1,4,3,2,5,6),(5,1,2,3,4,0,6),(1,5,2,3,4,0,6)]
        labels={a:b for b,a in enumerate((6,A,B,C,D,E,3))}
        verify([''.join(str(labels[i]) for i in role) for role in roles[:4]]
               ==['3456210','2456310','2356410','3456120'],"rival labels")
        for role in roles:
            verify(sorted(role)==list(range(7)) and role[3]==3 and role[6]==6,"center permutation")
            derivative=[None]*7
            for j,k in enumerate(role): derivative[k]=j
            verify(all(role[derivative[i]]==i for i in range(7)),"gradient scatter")
    panels6={(i,s,m) for i in range(4,8) for s,m in product((0,1),(0,2))}
    panels5={(i,j) for i in range(4,8) for j in range(4,i+1)}
    high={(i,m) for i in range(4,8) for m in (0,1)}
    verify((len(panels6),len(panels5),len(high))==(16,10,8),"panels")
    S=1<<26
    for n in (1,3,8):
        cuts=[j*S//n for j in range(n+1)]
        verify(cuts[0]==0 and cuts[-1]==S and all(a<b for a,b in zip(cuts,cuts[1:])),"e/d")
    verify(F(5,8)*F(1,16)-F(3,8)*F(13,128)==F(1,1024),"conditional margin")
    print("[PASS] Promotion ranks, 120 center sorts, 34 panel indices, shared cuts and 1/1024 margin")

def tallies():
    paths=0
    for agree,i,j,s,k in product((False,True),(-1,1),(-1,1),(-1,1),(-1,1)):
        # Favorite after two has positive sign in both cases. Enumerate
        # actual yes/no counts independently from signed margins.
        votes=[1 if agree else -1,1]
        old=1
        for step,sign in enumerate([i,j,s,k],3):
            old*=sign
            votes.append(old)
            m=sum(votes)*old
            won=max(votes.count(1),votes.count(-1))==4
            verify((abs(m)+step>=8)==won,"quota")
            if step==4:
                v=1+j*(1+(2*i if agree else 0))
                verify(m==v and won==(v==4),"fourth")
            elif step==5:
                verify(won==(v==2*s),"fifth decision")
                if not won:
                    w=1+s*v
                    verify(m==w and abs(w)==1,"fifth continuation")
            elif step==6:
                verify((not won)==(k==-w),"sixth tie sign")
            if won: break
        paths+=1
    print(f"[PASS] {paths} conditional sign patterns, including early stops")

def algebra():
    h,v,u,t,d,z,r=sp.symbols("h v u t d z r")
    count=0
    def eq(a,b,label):
        nonlocal count
        verify(sp.cancel(a-b)==0,label)
        count+=1
    D=lambda s,b:2+t*s*(b-s)
    P=lambda s,b:(b+s)*D(s,b)/(4*b)
    K=lambda s,b:(b+s)/D(s,b)
    L=1-t*v*v
    def moment(b):
        return (b*b-v*v)*L*L/(4*L-t*t*v*v*(b*b-v*v))
    eq(sum(P(i*v,h)*K(i*v,h)**2 for i in (1,-1)),v*v+moment(h),"second moment")
    eq((moment(d)-moment(z))/(d-z),4*L**3*(d+z)/
       ((4*L-t*t*v*v*(d*d-v*v))*(4*L-t*t*v*v*(z*z-v*v))),"moment secant")
    T=t*v*v
    q=t*(h*h-v*v)/L
    Z=4-q*T
    H=moment(h)
    eq(H.diff(v),2*v*L*(q*(q-T)/Z**2-(1+q)/Z),"moment prior derivative")
    eq(H.diff(h),8*h*L/Z**2,"moment ability derivative")
    eq(H.diff(t),-2*(h*h-v*v)*v*v*(2-q)/Z**2,"moment scale derivative")
    eq(P(v,h).diff(v),(2+t*(h*h-3*v*v))/(4*h),"mass v")
    eq(P(v,h).diff(h),v*(t*(v*v+h*h)-2)/(4*h*h),"mass h")
    eq(P(v,h).diff(t),v*(h*h-v*v)/(4*h),"mass t")
    gain=(h-v)**2/h
    eq(gain.diff(v),-2*(1-v/h),"gain v")
    eq(gain.diff(h),1-(v/h)**2,"gain h")
    for i in (-1,1):
        s=i*v
        k=K(s,h)
        eq(k.diff(v),i*(1-k*t*(h-2*s))/D(s,h),"update v")
        eq(k.diff(h),(1-k*t*s)/D(s,h),"update h")
        eq(k.diff(t),-k*s*(h-s)/D(s,h),"update t")
        eq((P(s,d)-P(s,z))/(d-z),-s*(2-t*(v*v+z*d))/(4*z*d),"third P")
        eq((K(s,d)-K(s,z))/(d-z),2*L/(D(s,z)*D(s,d)),"third K")
        eq((P(i*u,1)-P(s,1))/(u-v),i*(2+t*(1-v*v-v*u-u*u))/4,"fourth P")
        eq((K(i*u,1)-K(s,1))/(u-v),i*(1-K(s,1)*t*(1-i*(v+u)))/D(i*u,1),"fourth K")
        # Old fifth ability d, new z. The v,u are already clipped.
        dv=(u-v)/(d-z)
        eq((P(i*u,z)-P(s,d))/(d-z),
           i*(v*(2-t*(v*v+z*d))/(z*d)+dv*(2+t*(z*z-v*v-v*u-u*u))/z)/4,"fifth P")
        M=(K(i*u,z)+K(s,d))/2
        eq((K(i*u,z)-K(s,d))/(d-z),
           (i*t*M*(v+u)/2-1+i*dv*(1-t*M*((z+d)/2-i*(v+u))))/
           ((D(i*u,z)+D(s,d))/2),"fifth K")
        # t here denotes the rescaled terminal parameter L.
        k=K(i*u,1)
        g=(1-u)**2+P(i*u,1)*(r-k)**2/r
        A=(2+t*(1-3*u*u))/4
        B=(1+i*u)*(1-k*t*(1-2*i*u))/2
        eq(g.diff(u),-2*(1-u)+i*(1-k/r)*((r-k)*A-B),"active terminal")
        eq(D(i*u,1)*(1-k*t*(1-2*i*u)),2-t*(1-2*i*u-u*u),"terminal signs")
    eq((v*v/z-u*u/d)/(d-z),(v/z+u/d)*(v-u)/(d-z)+(v/z)*(u/d),"fifth clipped secant")
    print(f"[PASS] {count} exact secant and gradient identities")

if __name__=="__main__":
    ranks()
    tallies()
    algebra()
