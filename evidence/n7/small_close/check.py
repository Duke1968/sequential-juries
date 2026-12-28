"""Exact state-likelihood checks, separate from the five inequalities."""
from fractions import Fraction as Q
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'five'),str(root/'core')]
from exact import ORDERS,scores,joint
from verify import joint_five

def cases(row):
    p=max(row[:3]+row[4:])
    x,y,z,C,u,d,e=(b/p for b in row)
    if C<=1:return ()
    m=max(x,y)
    h,r=sorted((x,y,z,u,d,e))[-2:-4:-1]
    return (max(m,z)<=Q(5,8),
            z==1 and 2*max(u,d,e)>=C and m<=Q(7,16),
            u==1 and z>=Q(5,8) and m<=Q(15,32),
            u==1 and z>=Q(5,8) and m<=Q(5,8) and 5*p*p>=1,
            u==1 and z>=Q(19,20) and d>=Q(4,5) and d>e and
            m<=Q(3,4) and 10*p*p>=3,
            u==1 and z>=Q(9,10) and d>=Q(7,10) and d>e and
            m<=Q(5,8) and 5*p*p<=1,
            z==1 and m<=Q(15,32) and 8*C<4+2*h+17*r,
            u==1 and z>=Q(9,10) and d>=Q(7,10) and d>e and
            min(x,y)<=Q(3,8) and m<=Q(7,10))

def test():
    if not __debug__:raise RuntimeError("assertions disabled")
    count=[0]*8
    visited=set()
    for C in (Q(13,8),Q(105,64),Q(7,4)):
        for p in (Q(1,5000),Q(9,20),Q(11,20),Q(9999,10000)/C):
            for v in ((1,11,14,15,20),(6,12,14,26,30),(8,14,15,27,31),
                      (10,19,20,26,31),(21,23,24,26,31),(16,19,20,23,29)):
                a=tuple(p*x/32 for x in v)+(p,C*p)
                ref=Q(1,2)+joint_five(tuple(a[j] for j in (3,4,5,6,2)),True)
                vals=dict(scores(a,100))
                rows=[[] for _ in count]
                for name in ORDERS:
                    if name[3]!='6':continue
                    order=tuple(a[int(j)] for j in name)
                    for j,hit in enumerate(cases(order)):
                        if hit:rows[j].append(name)
                for i,names in enumerate(rows):
                    if not names:continue
                    leader=max(names,key=vals.get)
                    assert (vals[leader]+35)<ref*(1<<100),(a,i,leader)
                    count[i]+=len(names)
                    if (a,leader) not in visited:
                        assert joint(a,leader)<ref,(a,i,leader)
                        visited.add((a,leader))
    assert min(count)>0
    print('[PASS] eight opening exclusions',*count,'and',len(visited),'joint scores')

if __name__=='__main__':
    try:test()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)

