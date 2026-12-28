# No fourth-position copier after the strongest

Suppose $(x,y,1,w,c,d)$ maximizes the six-vote score, $x<y$, $y>2/3$, and $w$ always copies. Use units of $M$, $t=M^2$, and
$$
 K(v,h)=\frac{h+v}{2+tv(h-v)},\quad U=K(x/2,y),\quad s=K(-U,1),\quad q=K(U,1).
$$
[Prepending](../six_positions/prepend.md) implies $s<c\le q$, $K(-s,c)<d<\min(x,c)$. Deleting $w$ gives a [five-vote winner](../six_thirdw/README.md). The [comparison](copy.cpp) contradicts this.

**Comparison.** Use half magnitude. The old order $(x,y,1,c,d)$ can gain nothing after three confirmations, since $q\ge c>d$. On other branches bound both remaining gains by the [unstopped recursion](../six_positions/bounds.md). Compare this continuation to the following improvements over the common three-vote baseline.

* Insert $h\in\{c,d\}$ into the opening in sorted order, then use $1$ and the other ability. Apply the [insertion lower bound](../six_thirdw/gains.md). Add the remaining gain by branching through four votes, omitting it on unanimity.
* Alternatively compare [stopped scores](../six_positions/bounds.md) directly against $34562,24563,23564$ in five ranks numbered $2,\ldots,6$. Append zero for the shared routine. Zero never contributes a gain.

**Coverage.** As $U\le3/4$, $1/8\le c\le7/8$. Begin with this interval, $2/3\le y\le1$ and $x,d,t\in[0,1]$. Contract by the displayed constraints with weak inequalities. Outward arithmetic at $2^{-26}$ and bisection with weights $(4,5,6,3,1)$ on $(x,y,c,d,t)$ establish strict improvement in 6,612,847 visits, depth 32.
