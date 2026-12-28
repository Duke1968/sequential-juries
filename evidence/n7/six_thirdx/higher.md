# Excluding a fifth voter stronger than the opener

Suppose $d<x<c$ with $x<y$, $y>2/3$ and $w>1/2$. Use [tests A and C](certificate.md) only. The direct test compares the six listed rivals. The other test exchanges only ballots three and four and retains the final pair.

The [second checker](higher.cpp) uses the same directed arithmetic. Set $(x,y,w,c,d,t)$ in $[0,1]^6$, intersect $y$ with $[2/3,1]$ and $w$ with $[1/2,1]$, and partition $x$ into quarters. Contract $d\le x\le\min(y,c)$ by endpoint propagation. Split on the widest side with weights $(3,3,5,3,1,2)$. All visited boxes below are counted after contraction.

| Chart | $x$ | Visits | Maximum depth |
|---|---|---:|---:|
| 0 | $[0,1/4]$ | 2,884,423 | 41 |
| 1 | $[1/4,1/2]$ | 29,964,847 | 38 |
| 2 | $[1/2,3/4]$ | 107,483,883 | 34 |
| 3 | $[3/4,1]$ | 69,873,631 | 32 |

Strict improvement throughout excludes every such rank word. The first three charts used a separate driver before consolidation. [Exact likelihood checks](higher.py) cover 114 additional rational profiles.
