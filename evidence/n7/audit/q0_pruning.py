"""Independent algebra and rank audit. Optional --replay points to a fresh batch."""
from argparse import ArgumentParser
from itertools import permutations
from pathlib import Path
import re
import subprocess
from sympy import symbols, Rational as Q, diff, together, cancel


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def same(f, message):
    require(cancel(together(f)) == 0, message)


def ranks():
    orders=set(permutations(range(6)))
    opening={(x,y,z,c,d,e) for x,y,z,c,d,e in orders if y<x and e<min(c,d)}
    third={(x,y,w,c,d,e) for x,y,w,c,d,e in orders if x<y and e<d}
    fifth={o for o in third if o[3]<o[5]}
    fourth={o for o in third if o[2]<o[5]<o[3]}
    first={o for o in third if o[0]<o[5]<min(o[2:5])}
    retained={o for o in third if o[5]==0}
    require([len(j) for j in (opening,third,fifth,fourth,first,retained)]==[120,180,60,30,30,60],'rank counts')
    require(fifth|fourth|first|retained==third,'rank coverage')
    # Include the fixed maximum only after undoing the chronological slot map.
    perm=[(3,4,5,2,1,0),(2,4,5,3,1,0),(2,3,5,4,1,0),(3,4,5,2,1,0),(3,5,4,2,1,0),(4,5,3,2,1,0)]
    codes=['3456210','2456310','2356410','3465210','3564210','4563210']
    for i,a in enumerate(perm):
        j=3 if i<3 else 2
        require(''.join(map(str,a[:j]+(6,)+a[j:]))==codes[i],'midpoint codes')
    for sigma in orders:
        for j in [2,3]:
            seq=sigma[:j]+(6,)+sigma[j:]
            # kth score gradient is pulled back to its input ability index.
            require(all(seq[i+(i>=j)]==sigma[i] for i in range(5)) and seq[6]==sigma[5],'gradient indexing')
    print('[PASS] ranks 120, 180 = 60 + 30 + 30 + 60, both gradient maps')


def kernels():
    v,h,t,X,k,T,r,u=symbols('v h t X k T r u')
    P=(h+v)*(2+t*v*(h-v))/(4*h)
    same(diff(P,v)-(2+t*(h*h-3*v*v))/(4*h),'P_v')
    same(diff(P,h)-v*(t*(v*v+h*h)-2)/(4*h*h),'P_h')
    same(diff(P,t)-v*(h*h-v*v)/(4*h),'P_t')
    for i in (1,-1):
        D=2+t*i*v*(h-i*v)
        K=(h+i*v)/D
        same(D*diff(K,v)-i*(1-K*t*(h-2*i*v)),'K_v')
        same(D*diff(K,h)-(1-K*t*i*v),'K_h')
        same(D*diff(K,t)+K*i*v*(h-i*v),'K_t')
        DU=D.subs(v,u)
        KU=K.subs(v,u)
        same((DU+D)*(KU-K)/2-i*(u-v)*(1-t*(KU+K)*(h-i*(u+v))/2),'K secant')
    same(P.subs(v,u)-P-(u-v)*(2+t*(h*h-v*v-u*v-u*u))/(4*h),'P secant')
    H=h*h-v*v
    J=H*(1-t*v*v)**2/((2-t*v*v)**2-t*t*v*v*h*h)
    R=t*H/(1-t*v*v)
    D=4-R*t*v*v
    same(diff(J,v)-2*v*(1-t*v*v)*(R*(R-t*v*v)/D**2-(1+R)/D),'moment input')
    same(diff(J,h)-8*h*(1-t*v*v)/D**2,'moment ability')
    same(diff(J,t)+2*H*v*v*(2-R)/D**2,'moment scale')
    same(diff(-(v-h)**2/h,v)+2*(v-h)/h,'fourth copy input')
    same(diff(-(v-h)**2/h,h)-(v-h)/h*(2+(v-h)/h),'fourth copy ability')
    # Slope of the moment function in squared bias. Independent coordinates T,k.
    D=4-k*T
    G=4+4*k-k*k*(1+T)
    F=1-(1-T)*G/D**2
    same(diff(F,k)*D**3+4*(1-T)*(2-k)*(2+T),'moment slope k')
    same(diff(F,T)*D**3-G*(4-2*k+k*T)-(1-T)*k*k*D,'moment slope T')
    same(F.subs({k:R,T:t*v*v})-1-diff(J,v)/(2*v),'moment slope')
    print('[PASS] 20 derivative, secant and one-step moment identities')


def opening():
    r,T,X=symbols('r T X')
    def vote(v,b):
        D=2+T*v*(b-v)
        return (b+v)*D/(4*b),(b+v)/D
    Qold,V=vote(Q(1,2),r)
    P,U=vote(r/2,1)
    _,f=vote(-Q(1,2),r)
    _,a=vote(-r/2,1)
    same((Qold-P)/(1-r)-(1+1/r)*(8-T*(1+r*r))/32,'mass slope')
    same((U-V)/(1-r)-2*(8-T*(2*r*r+r+2))/((8+T*r*(2-r))*(8+T*(2*r-1))),'agreement slope')
    same((a-f)/(1-r)-2*(24-T*(2*r*r+7*r+2))/((8-T*r*(2+r))*(8-T*(2*r+1))),'split slope')
    M=(P*U*U+(1-P)*a*a-Qold*V*V-(1-Qold)*f*f)/(1-r)
    X=r*r
    L=(1+r)*(1-T*(1+(1-T)*X)/4)/16
    A=(8-T)**2-4*T*T*X
    B=(8-T*X)**2-4*T*T*X
    H=4*X**4*T**3*(T-1)+X**3*T*(64-35*T*T-17*T**3)+X**2*(4*T**4-35*T**3+284*T*T-384*T-256)+X*(1792-384*T-4*T**3)+64*T-256
    same(64*A*B*(M-L)-T*T*(1+r)*H,'two-vote moment')
    require(all(-644*z*z+1404*z-256>0 for z in [Q(1,4),1]),'two-vote sign')
    print('[PASS] opening score bound and three divided differences')

def replay(folder):
    eighths=range(4,8)
    for case,letter,summary in [('q0open','m',(20818554,34,5716620,4692661)),
                                ('q0fifth','a',(7815729,35,2239157,1667718)),
                                ('q0fourth','c',(2745626,28,1355867,16951)),
                                ('q0first','x',(8952664,29,2996508,1479829))]:
        path=folder/(case+'--run')/'replay.log'
        labels={(j,i) for j in eighths for i in (range(2) if letter=='m' else eighths)
                if (letter!='c' or j<=i) and (letter!='x' or i<=j)}
        p=subprocess.run(['rg','-NI',r'^\[FAIL\]|^\[PASS\] (q0open m|w[4-7] )',str(path)],
                         stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)
        require(p.returncode==0,case+' missing replay')
        total=depth=centers=swaps=pruned=0
        for line in p.stdout.splitlines():
            if letter=='m':
                m=re.fullmatch(r'\[PASS\] q0open m(\d) j(\d) visits (\d+) max (\d+) center (\d+) reversal (\d+)',line)
                require(m,case+' output')
                i,j,n,d,c,s=map(int,m.groups())
            else:
                m=re.fullmatch(r'\[PASS\] w(\d) '+letter+r'(\d) visits (\d+) centered (\d+) swaps (\d+) depth (\d+)',line)
                require(m,case+' output')
                j,i,n,c,s,d=map(int,m.groups())
            require((j,i) in labels,case+' extra label')
            labels.remove((j,i))
            require(n>0 and c+s>0 and n>=2*(c+s)-1,case+' invalid tree size')
            pruned+=n-2*(c+s)+1
            total+=n
            depth=max(depth,d)
            centers+=c
            swaps+=s
        require(not labels and (total,depth,centers,swaps)==summary,case+' coverage totals')
        require(pruned==(1995 if letter=='a' else 0),case+' trimmed calls')
        print(f'[PASS] {case} {total:,} visits, {pruned:,} trimmed children')


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--replay',type=Path)
    args=parser.parse_args()
    try:
        ranks()
        kernels()
        opening()
        if args.replay:
            replay(args.replay)
    except Exception as err:
        print(f'[FAIL] {str(err)[:120]}')
        raise SystemExit(1)

