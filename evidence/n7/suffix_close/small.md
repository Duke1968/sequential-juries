# Two small-opening bounds for descending suffixes

Normalize by $p=a_6$. Write $C=a_7/p\in[13/8,7/4]$, $t=p^2$. Consider
$$
 x,y,1,C,c,d,e,\qquad x<y,\quad c>d>e,\quad y\ge15/32.
$$
Each of the following conditions implies strict loss to ADO stopped after five ballots.

1. $d\ge2y$.
2. $y\le17/32$, $c\ge49/50$, $d\le3/20$ and $x<d$.

Use the [unrestricted upper bound and five-ballot lower bound](../small_close/README.md#1-common-estimates). Denote the three largest of $x,y,c,d,e$ by $h,r,l$ in decreasing order with upper box endpoints $H,R,L$.

* In the first case $y<1/2$, $c>d\ge15/16$. Thus $h=c$, $r=d$ and $l=\max(y,e)$. Cap each opener at $\min(1/2,L)$ and the suffix at $(H,R,L)$.
* In the second case $h=c$, $r=y$, $l=d$. Cap the first two abilities at $(L,R)$ and the suffix at $(H,L,L)$.

[small.cpp](small.cpp) checks the strict separation using integers at scale $2^{24}$. It sorts the endpoint bounds on the first three box coordinates and trims $t$ by $tC^2\le1$. The initial boxes for $(h,r,l)$ are $[15/16,1]^2\times[0,1]$ and $[49/50,1]\times[15/32,17/32]\times[0,3/20]$ with outward rounding. Both use the full intervals in $C,t$. Bisect a longest side after weighting the five widths by $(6,6,4,5,4)$ and keep both closed children. The first check accepts 171 boxes to depth 14. The second accepts the initial box.
