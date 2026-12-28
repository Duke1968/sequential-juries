"""Signed, independently propagated directional derivatives on stress profiles.
Diagnostics only. The all-profile proof uses interval enclosures."""
from itertools import combinations
from random import Random

def ad(order,t,pos=-1,late=-1,step=1):
    # Signed prior z and direction dz. Return expected signed correctness
    # score and directional derivative without orienting the current voter.
    def go(i,plus,z,dz):
        if plus==5:
            return z,dz
        if i-plus==5:
            return -z,-dz
        h=order[i]
        dh=step*((i==pos)-(i==late))
        if isinstance(h,float) and abs(abs(z)-h)<1e-14:
            z=h if z>=0 else -h
        if z>h or (z==h and dz>=dh):
            return go(i+1,plus+1,z,dz)
        if z< -h or (z== -h and dz<= -dh):
            return go(i+1,plus,z,dz)
        # Differentiate the integral of the state mixture from cut to 1.
        cut=-z/h
        dc=-(dz+cut*dh)/h
        p=(1-cut)/2+t*z*h*(1-cut*cut)/4
        dp=-dc/2+t*((dz*h+z*dh)*(1-cut*cut)-2*z*h*cut*dc)/4
        value=der=0
        for e in (-1,1):
            D=2+t*z*(e*h-z)
            dD=t*(dz*(e*h-z)+z*(e*dh-dz))
            x=(z+e*h)/D
            dx=(dz+e*dh-x*dD)/D
            c,s=go(i+1,plus+(e==1),x,dx)
            mass=p if e==1 else 1-p
            value+=mass*c
            der+=mass*s+e*dp*c
        return value,der
    return go(0,0,0,0)

def switching(h,t,j,index):
    # Select a threshold on a positive-mass live prefix by direct branching.
    current=[(0,0)]
    for i in range(j):
        nxt=[]
        for x,count in current:
            for e in (-1,1):
                c=count+(e==1)
                if c>=5 or i+1-c>=5 or e*x<=-h[i]:
                    continue
                z=x if e*x>=h[i] else (x+e*h[i])/(2+t*x*(e*h[i]-x))
                nxt.append((z,c))
        current=nxt
    values=sorted(set(abs(x) for x,c in current))
    if not values:
        raise ArithmeticError("no live prefix")
    return values[index%len(values)]

def test():
    rng=Random(1873)
    checks=direct=skipped=total=0
    worst=1.
    for low,other in combinations(range(9),2):
        for rep in range(42):
            t=[0.,.2,.99,.9999999,1.,rng.random()][rep%6]
            h=[1-rng.random()/128 for _ in range(9)]
            h[low],h[other]=[(2**-32,2**-20),(2**-13,2**-14),
                (63/64,63/64-1e-7),(.6,.99/2),(.5,2**-13),
                (.1,.25),(.49,.5),(.03,.86),(.76,.69),
                (rng.random()*63/64,rng.random()*63/64)][min(rep,9)]
            if 10<=rep<34 and low>0:
                h[low]=min(63/64,switching(h,t,low,rep-10))
            if 10<=rep<34:
                h[other]=min(63/64,switching(h,t,other,rep-10))
            if min(h)<=0:
                raise ArithmeticError("zero ability")
            total+=1
            if other==7:
                after=h[:-2]+h[-2:][::-1]
                if ad(h,t)[0]>ad(after,t)[0]+1e-12:
                    print("[FAIL] last two",low,other,rep)
                    return 1
                skipped+=1
                continue
            c=max(i for i in range(5) if i not in (low,other))
            margin=1.
            for l in range(5,9):
                if l in (low,other):
                    continue
                for step in (-1,1):
                    v,s=ad(h,t,c,l,step)
                    margin=min(margin,step*s)
                    checks+=1
            if margin<=0:
                H=[x for i,x in enumerate(h) if i not in (low,other)]
                a,b=h[low],h[other]
                gap=max(ad(H+[a,b],t)[0],ad(H+[b,a],t)[0])-v
                if gap<=0:
                    print("[FAIL] adverse derivative and direct comparison",low,other,rep,margin,gap)
                    return 1
                print(f"[PASS] direct fallback at low positions {low+1},{other+1}, rep={rep}, t={t}, margin={margin:.6g}, gap={gap:.6g}")
                direct+=1
                margin=gap
            worst=min(worst,margin)
    print(f"[PASS] profiles={total} directions={checks} last_pair={skipped} direct={direct} margin={worst:.5g}")
    return 0

if __name__=="__main__":
    raise SystemExit(test())
