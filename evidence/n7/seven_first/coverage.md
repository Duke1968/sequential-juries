# Domain and integer certificate

Use the [theorem's coordinates](README.md) $(x,z,w,c,d,e,t)$. Start with $x\in[1/2,1]$ and all others in $[0,1]$. Intersect the rank constraints in the table. For $c<e<d$, the [suffix theorem](../suffix_all/README.md) requires $15e<7c+8d$. Keep $e_H$ at most the **ceiling** of $(7c_H+8d_H)/15$ in grid units. Intersect with the opening bounds, raising the lower endpoint of the sole possible runner-up to $8/9$ rounded down if unique.

For $z\le3/4$ use [low.cpp](low.cpp) at $2^{26}$ with weights $(5,3,5,4,3,1,1)$. For $z\ge3/4$ use [high.cpp](high.cpp) at $2^{24}$ with weights $(4,4,4,3,2,1,2)$, lifting exactly to $2^{26}$ for [direct tests](direct.md). Split a widest weighted side at a shared midpoint. Signed overflow traps are enabled. All bounds round outward.

Quarter $j$ denotes $[j/4,(j+1)/4]$ for the named voter. Entries count nonempty visits / maximum depth.

| Voter, quarter | $e\le d\le c$ | $e\le c\le d$ | $c\le e\le d$ |
|---|---:|---:|---:|
| Third 0 | 4,597,805 / 35 | 1,896,348 / 36 | 2,247,334 / 36 |
| Third 1 | 41,387,977 / 40 | 17,934,812 / 41 | 18,591,530 / 41 |
| Third 2 | 21,194,469 / 37 | 8,350,882 / 36 | 5,511,450 / 35 |
| Fourth 0 | 3,445,273 / 32 | 1,998,635 / 33 | 1,084,317 / 34 |
| Fourth 1 | 3,972,335 / 32 | 1,807,441 / 29 | 723,066 / 28 |
| Fourth 2 | 7,587,751 / 34 | 2,927,833 / 31 | 1,232,730 / 30 |
| Fourth 3 | 11,541,711 / 31 | 14,564,709 / 30 | 6,001,203 / 31 |

The last column uses fresh runs after correcting the upper rounding. Earlier floor rounding could omit feasible profiles. The [regression test](probe.cpp) checks both grids. The other columns do not use this constraint.
