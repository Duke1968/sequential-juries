from fractions import Fraction as Q
from itertools import combinations
from signed_two_low import ad, switching

def main():
    count=0
    gates=0
    for low,other in combinations(range(9),2):
        if other==7:
            continue
        h=[1-Q(1+i,2048) for i in range(9)]
        h[low]=switching(h,0,low,1) if low else Q(1,8192)
        h[other]=switching(h,0,other,1)
        if not (0<h[low]<=Q(63,64) and 0<h[other]<=Q(63,64)):
            raise ValueError("abilities outside domain")
        c=max(i for i in range(5) if i not in (low,other))
        margin=1
        for l in range(5,9):
            if l in (low,other):
                continue
            for step in (-1,1):
                v,s=ad(h,0,c,l,step)
                if not isinstance(v,Q) or not isinstance(s,Q):
                    raise TypeError("expected exact dual arithmetic")
                count+=1
                margin=min(margin,step*s)
        if margin<=0:
            H=[x for i,x in enumerate(h) if i not in (low,other)]
            a,b=h[low],h[other]
            if max(ad(H+[a,b],0)[0],ad(H+[b,a],0)[0])<=v:
                print("[FAIL] adverse exact comparison",low,other)
                return 1
            gates+=1
    h=[Q(1,2**32),Q(1,2**20)]+[1-Q(i,2048) for i in (6,5,4,0,3,2,1)]
    v,d=ad(h,0,4,5,1)
    margin,slot=min((ad(h,0,4,j,1)[1],j) for j in range(5,9))
    score=ad(sorted(h[2:],reverse=True)+h[:2],0)[0]
    swap=h.copy()
    swap[4],swap[5]=swap[5],swap[4]
    change=ad(swap,0)[0]-v
    if margin>=0 or score<=v or slot!=5 or change>=0:
        print("[FAIL] expected direct fallback")
        return 1
    print(f"[PASS] strict example for direct fallback: slot={slot+1}, slope={float(margin):.6g}, swap={float(change):.6g}, gain={float(score-v):.6g}")
    print(f"[PASS] exact zero-scale comparisons {count}, fallback profiles={gates}")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
