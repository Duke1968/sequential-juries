# Two weak voters with $y<z<c$

Let $M$ be the strongest ability. In units of $M$ the order
$$
 A=(x,y,z,1,c,d,e)
$$
is strictly suboptimal whenever
$$
 0<x,e\le1/2<y<z<c<1,\quad 1/2<d<1,\quad \max(c,d)\ge 8/13 .
$$
Only strict ability profiles are claimed. This excludes
`0346521`, `1346520`, `0246531`, `1246530`, `0236541`, `1236540`, `0236451`, `1236450`.
Comparisons use $t=M^2$ and score $4(\rho-1/2)/M$.

## Regions and rivals

| Region | Conditions | Tests |
|---|---|---|
| [High](high.cpp) | $d\ge z$ or $d\ge5/8$ or $x\le1/4$ | Direct and centered |
| [Low](low.cpp) | $d\le z$, $d\le5/8$, $x\ge1/4$ | First–sixth exchange and centered |

In the high region sort $y,z,c,d$ as $a<b<f<h$. Try the six-vote prefixes
$$
 (b,f,h,1,a,x),\qquad (a,f,h,1,b,x),\qquad (a,b,h,1,f,x).
$$
Compare each with $A$ at $e=1/2$. The actual rival appends $e$ to the prefix. The final gain is nonnegative and increasing in the last ability. For direct comparison bound the incumbent from above by [unstopped value minus lost gains](../seven_deep/README.md#local-comparison), taking $d$ at its upper endpoint by [final-pair monotonicity](../sorted_three/pair.md) and retaining variable $c$. Compare with [prefix lower bounds](../six_positions/bounds.md), also trying four votes for the first rival.

In the low region the centered comparison uses
$$
 (y,z,c,1,d,x),\quad (d,z,c,1,y,x),\quad (d,y,c,1,z,x),\quad(d,y,z,1,c,x).
$$
The last order also gives the first–sixth exchange. With $e$ unchanged, [the secant calculation](../q3up/exchange.md) lower bounds its advantage divided by $d-x>0$. Here $d$ can exceed $y$. The only required opening condition is that votes two and three stay active. Both $x/2,d/2\le5/16<y$ and each second-vote posterior is at most the second ability, which is at most the third. The fifth ability $c>1/2$ covers all fourth dissents, and $c\ge d\ge x,e$ makes every fifth copy kill all later gains. The seventh-loss estimate uses only $e\le d$. Thus the same secant applies even on boxes reaching $x=d$ from the strict side.

The exchange alone can fail. For $M=127/128$ and $(x,y,z,1,c,d,e)=(1,65,66,128,127,67,64)/128$, its reliability change is less than $-1/500$, as checked by [exact likelihoods](check.py).

## Centered tests

Select a rival by a six-vote lower estimate at the rounded center. Hold this permutation fixed across the box. Let $F$ be rival through six minus incumbent through seven with the indicated artificial last ability. At the midpoint $p$ rounded down in each coordinate of $B=(x,y,z,t,c,d)$ require
$$
 \underline{F(p)}+\sum_i\inf\left([\partial_i F](B)(B_i-p_i)\right)+C>0 .
$$
The strongest position carries the $t$ derivative. Map rival derivatives to the same coordinates before subtracting. The center respects the propagated order inequalities. Integrating along the segment from $p$ justifies the test across copying thresholds by continuity and the one-sided derivative bounds.

* High uses $C=0$ and the [full recursion](../v3reverse/README.md#centered-calculation) for both scores and derivatives. The incumbent's last ability is fixed at $1/2$, so its derivative contributes nothing. A fifth copy can still leave a sixth gain when $c<d$.
* Low uses artificial $e=d$ and the [sorted-tail recursion](../t4zc/README.md), including both occurrences of $d$ in the derivative. Each rival has a decreasing fifth–sixth pair and active first four ballots by the same opening bound. The equal-terminal denominator $2+iLu(1-iu)$ for $i=\pm1$, $0\le u\le1$, $L=td^2$, is at least $2-2(5/8)^2=39/32$. The center gap uses [lower](../six_positions/bounds.md) and [upper](../seven_deep/README.md#local-comparison) bounds multiplied by four. Raising $(c,d,d)$ to the sorted upper corner uses [triple monotonicity](../sorted_three/README.md).

In the low region write $G_P(h)$ for the expected seventh gain on live ties after prefix $P$. For $r=e/d$, convexity gives $G_A(e)\le rG_A(d)$, while the rival $R$ satisfies $G_R(e)\ge G_R(rx)$ by $x\le d$. Thus $C$ can be zero or a uniform lower bound on
$$
 (1-r)G_A(d)+G_R(rx).
$$
Use [eight equal intervals](../t4zc/bonus.hpp) for $r\in[0,1]$, the upper endpoint in the first term and the lower endpoint in the second. This permits $e>x$.

## Coverage and replay

Both verifiers use outward integer intervals at scale $2^{26}$ with signed overflow traps. Start $x,z$ in eighths $i=0,\ldots,3$ and $j=4,\ldots,7$, and $t\in[0,1]$. High inserts $d$ into the increasing triple $y,z,c$ in four possible positions $m=0,1,2,3$. Only $m<2$ with $i\ge2$ imposes $d\ge5/8$. Low takes $i=2,3$ and $d\in[1/2,5/8]$ without ordering $y,d$. Propagate endpoint inequalities and round the strongest high voter's cutoff $8/13$ down. Bisect a longest weighted side with weights $(3,4,5,2,5,5)$ for high and $(3,4,5,2,5,4)$ for low, or use the largest adverse center contribution. Children share their cut. Every nonempty terminal box requires strict success.

| Region | Products | Visits | Direct | Centered | Exchange | Max depth |
|---|---:|---:|---:|---:|---:|---:|
| High | 64 | 1,389,104 | 1,101 | 693,483 | 0 | 28 |
| Low | 8 | 2,208,248 | 0 | 539,774 | 564,354 | 28 |

Run `sh n7/q2promote/run.sh` at the workspace root. Append `high m i j` or `low i j` for one product, `coverage` for all products alone, or `diagnostics` for [144 exact conditional-likelihood tests](check.py) of values and finite directional slopes, including 72 terminal corrections and exchange secants. These tests supplement the exhaustive interval proof.
