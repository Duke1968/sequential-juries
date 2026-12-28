# Promoting the sixth voter from a middle-first suffix

Normalize by $M=a_7$, $t=M^2$. Suppose
$$
 0<x,y\le1/2<c<H<1,\qquad 0<a<b\le1/2.
$$
Consider $(x,y,H,1,b,c,a)$. If $b$ observes the signal on any live history, this order cannot maximize reliability. Otherwise $(x,y,H,1,c,b,a)$ is at least as good.

**Proof.** If $b$ always copies, [suffix sorting](../suffix/README.md) gives weak domination. For $x>2y$ the second voter always copies. [Deletion](../seven_thirdlow/copier.md) would leave an optimal six-list $(x,H,1,b,c,a)$, contradicting the [fourth-voter bound](../six_wtail/README.md). Assume $x\le2y$. Put $K(v,h)=(h+v)/(2+tv(h-v))$ and
$$
 r=K(-K(K(-x/2,y),H),1).
$$
Every tied magnitude after four is at least $r$. An opening agreement requires fourth confirmation to reach a tie, leaving at least $1/2$. After a split the minimum occurs on third confirmation and fourth dissent. At $x=2y$ the split has zero mass. In all cases $r\ge1/2-H/4-y/8\ge3/16$.

If $b\le r$, [suffix sorting](../suffix/README.md) applies. On a 3–1 history where $b$ observes, signed bias toward the trailer lies in $(-b,b)\subset(-c,b)$. Sorting strictly increases the two-vote bias mass, and the final gain over choosing the leader increases strictly with that mass. For $b\ge r$, the [secant comparison](exchange.md) proves
$$
 \rho(x,c,H,1,b,y,a)>\rho(x,y,H,1,b,c,a).
$$
This exchange allows $a>y$ and proves strict improvement even at $b=r$.

**Coverage.** Use $(j,y,H,b,c,a,t)$ with $j=x/(2y)$, $j,t\in[0,1]$, $H,c\in[1/2,1]$, remaining coordinates in $[0,1/2]$. Intersect with $4jy\le1$, $c\le H$, $a\le b$ and the lower bounds on $b$. Cut $j$ in halves and $y,c$ at eighths. Bisect a longest side weighted by $(2,5,4,6,5,1,2)$ with shared midpoints. The [verifier](verify.cpp) uses outward rounding at $2^{-26}$, overflow traps and fatal unresolved limits. It took 4,835,925 visits, 2,417,635 accepted leaves and maximum depth 28.

Run `sh n7/r4middle/run.sh` at the root. For intervals starting at $s/2,i/8,k/8$ append $16s+4i+k-4$. [Exact likelihood tests](check.py) are diagnostics.
