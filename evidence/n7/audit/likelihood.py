"""Compute wrong-majority mass by integrating integer signal tails in both states."""
from fractions import Fraction as Q
from itertools import permutations
from math import gcd
from pathlib import Path
import sys

# Fixed independent transcription of the interior profiles, in increasing rank.
WITNESSES = {
    '3456210': ((1,2,3,4,5,6,7),10),
    '2456310': ((1,2,3,4,5,6,7),13),
    '2356410': ((1,4,5,10,11,12,13),52),
    '3456120': ((18,19,20,30,49,52,53),57),
    '3465210': ((2,3,4,12,14,15,16),62),
    '3564210': ((10,13,14,104,105,106,118),1237),
    '4563210': ((4,5,6,1076,1077,1088,1367),4222),
    '3465120': ((56,57,58,137,177,178,192),1127),
}
SEAMS = (
    ((11,12,13,14,15,16,20),21),
    ((5,6,7,8,9,10,12),15),
    ((5,6,7,8,9,10,11),12),
    ((1,5,6,7,8,9,10),11),
    ((1,2,3,4,5,6,8),10),
    ((1,2,3,4,5,8,13),15),
    ((1,2,3,4,5,6,100),101),
)

def check(ok, reason):
    if not ok:
        raise ArithmeticError(reason)

def exhaustive(nums, den):
    # The live record (P,Q,D,k) represents likelihoods P/D, Q/D and k plus votes.
    found={}
    equalities=0
    def walk(prefix, unused, live, error):
        nonlocal equalities
        if not unused:
            check(not live,'undecided after seven')
            found[prefix]=1-error/2
            return
        i=len(prefix)+1
        for j in unused:
            next_live=[]
            err=error
            def add(p,q,d,k):
                nonlocal err
                if k==4:
                    err+=Q(q,d)
                elif i-k==4:
                    err+=Q(p,d)
                else:
                    g=gcd(gcd(p,q),d)
                    next_live.append((p//g,q//g,d//g,k))
            a=nums[int(j)]
            for p,q,d,k in live:
                v,r=den*(q-p),a*(p+q)
                if abs(v)>=r:
                    equalities+=int(abs(v)==r)
                    add(p,q,d,k+int(v<0))
                    continue
                g=gcd(v,r)
                v,r=v//g,r//g
                size=4*den*r*r
                pos,neg=r+v,r-v
                u=2*den*r
                # Integrate each state on both sides of the rational cut v/r.
                pp,pm=neg*(u+a*pos),pos*(u-a*neg)
                qp,qm=neg*(u-a*pos),pos*(u+a*neg)
                check(pp+pm==size==qp+qm and min(pp,pm,qp,qm)>0,'mass')
                add(p*pp,q*qp,d*size,k+1)
                add(p*pm,q*qm,d*size,k)
            walk(prefix+j,unused.replace(j,''),next_live,err)
    walk('','0123456',[(1,1,1,0)],Q(0))
    check(found.keys()==set(map(''.join,permutations('0123456'))),'permutation inventory')
    return found,equalities

def audit(label,nums,den):
    a=tuple(Q(x,den) for x in nums)
    check(all(0<x<y<=1 for x,y in zip(a,a[1:]+(1,))),'domain')
    truth,seams=exhaustive(nums,den)
    best=max(truth.values())
    winners={o for o,s in truth.items() if s==best}
    q=sum(2*x<=a[-1] for x in a)
    gap=best-max(s for s in truth.values() if s<best) if len(winners)==1 else Q(0)
    if label in WITNESSES:
        check(winners=={label} and 2*a[2]<a[6]<2*a[3],label+' witness failed')
    check(bool(winners & WITNESSES.keys()),f'family fails {nums}/{den} {max(truth,key=truth.get)}')
    # Import the implementation under test only after the independent result exists.
    from exact import scores, rho
    from select_order import solve
    from n7.v3quarter.choose import choose, shortlist
    at=dict(scores(a,80))
    check(truth.keys()==at.keys(),'fixed score inventory')
    for o,v in truth.items():
        check(at[o]<=v*(1<<80)<at[o]+35,f'enclosure {label} {o}')
        check(rho(a,o)==v,f'exact score {label} {o}')
    names,value,_=solve(a)
    pick,score=choose(a)
    check(value==score==best and set(names)==winners and pick in winners,f'selector {label}')
    short=len(shortlist(a))
    check(short<=(7,7,6,8,6,4,4)[q],f'shortlist {label}')
    print(f'[PASS] {label} q={q}, 5040 scores, ties={len(winners)-1}, '
          f'threshold nodes={seams}, gap floor/10^15={int(gap*10**15)}',flush=True)
    return seams

if __name__=='__main__':
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
    sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
    try:
        tests=list(WITNESSES.items())+[(f'seam{i}',a) for i,a in enumerate(SEAMS)]
        hits=sum(audit(name,*data) for name,data in tests)
        check(hits>0,'no threshold equality reached')
        print(f'[PASS] {5040*len(tests)} exact scores, {hits} copying equalities')
    except Exception as exc:
        print(f'[FAIL] {type(exc).__name__} {str(exc)[:150]}')
        sys.exit(1)
