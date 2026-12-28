# Eliminating ten weak openings

Let $M=a_7$, normalize by $M$, and set $t=M^2$. Assume
$$
 0<x<y\le1/2,\qquad 0<e<d\le1/2<\min(z,c),\qquad
 \max(z,c)\ge8/13 .
$$
If $x<d$, then $(x,y,z,1,c,d,e)$ is strictly suboptimal. In the [nineteen-order table](../nineteen/README.md) this removes the openings $01,02,12,03,13$ before either $46$ or $56$. For lower $\max(z,c)$ the [ratio theorem](../four_close/README.md) already gives sufficiency.

## Proof

Set $m=\min(y,d)$ and $H=\max(z,c)$. Since $x<m$, the [small-opening comparison](../r4small/bounds.md) applies when $m\le9/64$ or when $H\le13/16,\ m\le3/16$. Use panels 0 and 1 in the first case, 4 and 2 in the second, according as $m=y$ or $m=d$.

For the rest, the [exchange and direct bounds](exchange.md) suffice, with one refinement for $x<d<y$. Raise $e$ to $d$ for the incumbent, and retain only the first six votes of $(y,\min(z,c),\max(z,c),1,d,x,e)$. Let $G$ be the resulting rival minus incumbent in units $4(\rho-1/2)/M$. On each box, use the [centered derivative bound](../t4zc/README.md#direct-comparison-and-centered-bound) on $G$ with that fixed assignment. Both tails decrease, so a fifth voter who copies leaves no further gains.

At the coordinate midpoint $b$ rounded down on the grid, use four times the difference between the prefix lower bound and the incumbent upper bound. The latter uses the same final ability twice. Add the lower endpoints of $(u_j-b_j)\partial_jG$ over the box for $u=(x,y,z,c,d,t)$. The two appearances of $d$ are differentiated together. Coordinate three in the zero-based derivative array stores the $t$ derivative in place of the fixed fourth ability. Sorting is fixed within each panel. Midpoints respect $x\le d$, $x\le y$ and the order of $z,c$ by endpoint propagation. The segment to every admissible point therefore stays in the applicable domain. No relation between $d,y$ is needed for this direct bound.

## Coverage

The [integer verifier](verify.cpp) bisects $(x,y,z,c,d,e,t)$ with weights $(5,5,6,6,5,0,1)$, using $2^{-26}$ endpoints and signed overflow traps. Start $x,e\in[0,1/2]$, $y,d\in[9/64,1/2]$, $z,c\in[1/2,1]$, $H\ge\lfloor 2^{26}\cdot8/13\rfloor/2^{26}$ and $t\in[0,1]$. Intersect with the order constraints and enforce $m\ge3/16$ when $H_U\le13/16$. Try the direct test first and from depth 14 also try the exchange, then the centered test if eligible. Every accepted box requires a positive lower bound. Each bisection retains both closed halves. A visit or depth limit is fatal.

| Panel | Ordering | Visits | Direct leaves | Centered leaves | Depth |
|---|---|---:|---:|---:|---:|
| 0 | $d<y,\ z<c$ | 3,455,433 | 1,018 | 1,291,263 | 37 |
| 1 | $d<y,\ c<z$ | 11,964,049 | 2,508 | 2,027,904 | 38 |
| 2 | $y<d,\ z<c$ | 9,697,539 | 3,295,040 | 0 | 32 |
| 3 | $y<d,\ c<z$ | 7,638,743 | 1,791,579 | 0 | 33 |

All other leaves use the exchange. No subdivision in $e$ is needed. Replay with `sh n7/t4weak/run.sh` from the workspace root, optionally appending one panel number.

The [independent diagnostic](check.py) tested 576 rational secants, 532 successful direct tests and 285 successful centered comparisons. At $(1,100,141,142,501,998,999)/1000$, $0346521$ beats $2346501$ and $2346510$ by more than $0.0047$, yet $3456210$ beats $0346521$ by more than $0.0089$. This rules out relying on the first–sixth exchange alone.
