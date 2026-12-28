# Direct comparisons

Normalize the score to $(\rho-1/2)/M$ and put $t=M^2$. Rank the six abilities increasingly from one. Use [stopped-score bounds](../six_positions/bounds.md) at integer scale $2^{26}$. Compare the upper bound for $(x,y,1,z,c,d)$ against lower bounds for $345621$, $245631$, $235641$, requiring a strict win by at least one. First try $345621$ through vote four, with and without correcting the incumbent's upper bound for missed gains. Sort lower and upper ability endpoints separately.

The [large-tail proof](direct.cpp) covers $b=\max(z,c,d)\ge8/13$. With $L=[0,5/8], H=[5/8,2/3], A=L\cup H$, use

| $(x,y)$ | $z\le13/16$ | $z\ge13/16,\ d\ge7/8$ |
|---|---:|---:|
| $L,L$ | 27,745,079 | 2,710,067 |
| $H,A$ | 49,122,295 | 545,495 |
| $L,H$ | 33,047,315 | 887,733 |

The [intermediate proof](mid.cpp) covers $1/4\le b\le8/13$. Replace $5/8$ in $L,H$ by $8/13$. Only $H,A$ and $L,H$ are needed, with 56,902,957 and 48,521,255 visits.

All unconstrained coordinates, including $t$, range over $[0,1]$. Round endpoints outward and bisect closed boxes on the longest weighted side in $(x,y,z,c,d,t)$ with weights $(4,5,6,4,3,1)$. Enforce $2y\ge x$. Discard boxes where no tail coordinate reaches the rounded-down lower bound for $b$ and impose it on a sole feasible coordinate. Counts include all surviving visits, maximum depths 45 and 38.

**Obstructions.** At physical abilities $(295,342,491,492,999,1000)/10000$, $236541$ beats $345621$. At $(8,99,100,993,999,1000)/10000$, $236145$ beats $231645$. See [exact comparisons](check.py).
