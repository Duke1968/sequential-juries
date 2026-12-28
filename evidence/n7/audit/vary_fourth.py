"""Independent endpoint and switching checks for fixed six coordinates."""
from fractions import Fraction as Q
from itertools import permutations
from math import lcm
from likelihood import exhaustive
from sympy import symbols, cancel
def check(ok,label):
    if not ok:raise ValueError(label)

def algebra():
    t,s,C,H,h=symbols('t s C H h')
    f=1-t*s
    D=lambda y:(2-t*s)**2-t*t*s*y
    M=lambda y:s+(y-s)*f**2/D(y)
    ids=[M(C*C)-M(H)-4*(C*C-H)*f**3/(D(C*C)*D(H)),
         D(H)-(4-t*s)*f-t*s*(1-t*H),
         (4-t*s)**2-16*f-t*s*(8+t*s),
         16*C*(1-7/(16*C)-(C+1)/4)-1-4*(C-1)*(2-C),
         M(h*h).subs(s,0)-h*h/4]
    for v in ids:check(cancel(v)==0,'algebra')
    print('[PASS] five identities including a uniform lower bound at the collapsed opener',flush=True)

def top(a,order):
    states=[(Q(1),Q(1))]
    for j in order:
        b=a[int(j)]
        children=[]
        for u,v in states:
            z=(v-u)/(b*(v+u))
            if abs(z)>=1:
                children.append((u,v))
            else:
                P=(1-z)/2
                R=b*(1-z*z)/4
                children.extend([(u*(P+R),v*(P-R)),(u*(1-P-R),v*(1-P+R))])
        states=children
    check(sum(u+v for u,v in states)==2,'state masses')
    return sum(max(u,v) for u,v in states)/2

def profile(C,p,x):
    return tuple(p*k for k in (Q(1,10**12),Q(2,10**12),Q(3,10**12),x,1-Q(1,10**6),Q(1),C))
def switch(a):
    return top(a,'3456')-max(top(a,k) for k in ('3465','3564','4563'))
def certify(a,position):
    D=lcm(*(x.denominator for x in a))
    ns=tuple(int(v*D) for v in a)
    check(0<ns[0] and ns[-1]<D and all(u<v for u,v in zip(ns,ns[1:])),'domain')
    words,_=exhaustive(ns,D)
    bypos={k:max(v for w,v in words.items() if w.index('6')+1==k) for k in range(1,8)}
    check(max(bypos.values())==bypos[position] and all(bypos[k]<bypos[position] for k in bypos if k!=position),
          'wrong strongest position '+str((a[3],a[-1]/a[5])))
    value=bypos[position]
    tops={''.join(w):top(a,w) for w in permutations('3456')}
    eta=sum(a[:3])/4
    check(max(tops.values())<=value<=max(tops.values())+eta,'top sandwich')
    for w,v in words.items():
        check(v<=tops[''.join(d for d in w if d>='3')]+eta,'pointwise deletion')
    return sum(v==value for v in words.values())

def verify():
    algebra()
    for C,p in [(Q(101,100),Q(1,20)),(Q(6,5),Q(1,10)),
                (Q(5,4),Q(1,10)),(Q(32,25),Q(1,4))]:
        lo,hi,g=1000,999998,10**6
        row=lambda k:profile(C,p,Q(k,g))
        check(switch(row(lo))>0>switch(row(hi)),'endpoint comparison')
        n=certify(row(lo),4)
        m=certify(row(hi),3)
        print('[PASS]',C,'left and right multiplicities',n,m,flush=True)
        if C==Q(6,5):
            while hi-lo>1:
                mid=(lo+hi)//2
                if switch(row(mid))>0:lo=mid
                else:hi=mid
            a,b=row(lo-1),row(hi+1)
            check(a[:3]+a[4:]==b[:3]+b[4:],'fixed six')
            check(switch(a)>sum(a[:3])/4 and switch(b)<-sum(b[:3])/4,'margin')
            certify(a,4)
            certify(b,3)
            print('[PASS] C=6/5 tie bracket in a4',a[3],b[3],flush=True)
    print('[PASS] 50400 direct comparisons and weak-voter deletion bounds')
if __name__=='__main__':
    try:verify()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:165])
        raise SystemExit(1)
