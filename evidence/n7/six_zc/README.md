# The fifth voter after an increasing triple

Use the [six-vote problem](../six_positions/README.md) at quota four, with score twice expected normalized posterior magnitude. Write $t=M^2$, where $M$ is the strongest physical ability. Consider
$$
 (x,y,z,1,c,d),\qquad x<y<z<c<1,\quad d<z .
$$
The [separated proof](../single/README.md) already excludes this order for $c\le8/13$. For the rest the [verifier](verify.cpp) uses three tests. It accepts only strict improvements, including at copying thresholds.

## Interval verification

All 12 charts passed in 158,982,108 visits at maximum depth 44. Entries count visited boxes.

| Rank case | Quarter 0 | Quarter 1 | Quarter 2 | Quarter 3 |
|---|---:|---:|---:|---:|
| 0 | 519 | 25,569 | 15,104,023 | 81,680,817 |
| 1 | 571 | 25,697 | 10,655,117 | 48,437,185 |
| 2 | 591 | 24,567 | 889,613 | 2,137,839 |

The [driver](run.sh) consolidates the separate rank and chart runs. The [audit](audit.md) checks the derivation. The [rational tests](check.py) are independent diagnostics.

## 1. Fixed orders

Use the [stopped bounds](../six_positions/bounds.md) for a direct comparison. The alternatives are $345621$ in increasing ranks, $(x,y,c,1,z,d)$ and $(x,z,c,1,y,d)$. The first four ballots of $345621$ alone give a further lower bound. All bounds within this test use the same units, one quarter of our score.

## 2. Exchange the third and fifth voters

Put $\delta=c-z>0$. Compare $(x,y,c,1,z,d)$ with the original. Use the [third–sixth formulas](../six_zd/README.md#1-conditional-comparison) through ballot four, replacing the entering ability $d$ there by $c$. Condition on agreement or split and average the two conditional lower bounds at the more adverse endpoint of the agreement probability $P(x/2,y)\le27/32$. Indeed $x/2\le y/2$ and $t\le1$. Apply this test only for $z\ge1/4$.

At a live margin $m$ after four let $a,b$ be the old and new magnitudes, $s=(b-a)/\delta$. The continuation is
$$
 T(h,e)=g(e,h)+\sum_{i=\pm1,\ m\ne2i} P(ih,e)g(d,K(ih,e)),\qquad g(e,h)=(e-h)_+^2/e.
$$
Here $T=0$ when $h\ge e$, since $d\le z\le e$. Bound its secant on the segment from $(a,c)$ to $(b,z)$. On the active portion write $r=h/e$, $L=te^2$, $D_i=2+iLr(1-ir)$. Differentiating with $\dot h=s,\dot e=-1$ gives
$$
 e\dot P(ih,e)= i\{s[2+L(1-3r^2)]+r[2-L(1+r^2)]\}/4,\qquad
 \dot K(ih,e)=\frac{2(Lr^2-1)+is[2-L(1-2ir-r^2)]}{D_i^2}.
$$
Thus each summand has derivative $\dot P g-2P\dot K(1-K/d)_+$. For the first gain minimize $v^2-2(1+s)v$ on the range of $v=(1-h/e)_+$, bounded by its endpoints. If clipping is possible include zero in the derivative range. This is valid by continuity at the clipping boundary. For each history of initial mass $p$ use $\dot p T+p'\dot T$, also bounding the secant of $pT$ directly when $\delta$ stays positive. At zero ability endpoints use continuous bounds on gains and $0\le(1-K/d)_+\le1$ if the fraction is indeterminate.

## 3. Comparing scores at a common center

For $y\ge1/10,z\ge1/4$, use a second bound. Throughout one rank region each of $345621,245631,235641$ and the incumbent has an increasing triple, strongest fourth and a decreasing last pair. Evaluate the [whole-score bounds](../six_positions/bounds.md) on the coordinate midpoints rounded down. Choose the rival with greatest certified lower score there. The same rival must work over the entire box.

Let $F$ be the score difference, rival minus incumbent, in twice-magnitude units. Multiply the whole-score gap at the center $b$ by four. For a box $B$ it suffices that
$$
 \underline F(b)+\sum_j\inf\big((B_j-b_j)\, [\partial_j F](B)\big)>0.
$$
The coordinate constraints are linear and preserved at $b$. Segment integration suffices, since the score is continuous and piecewise smooth. At a clipping boundary use one-sided derivatives on both sides. On a segment in the boundary the two formulas have identical tangential derivatives.

**Derivatives.** The recursion starts just after ballot one with input $v=x/2$ for an opening ability $x$. At a node before ballot $k$ of ability $h$, write $p=P(v,h)$, $u_i=K(iv,h)$, $i=\pm1$ on the active part. Combine children $R_i$ as
$$
 R=J+pR_++(1-p)R_-,
 \qquad J=0\ (k=2,3),\quad v^2\ (k=4),\quad g(h,v)\ (k=5,6).
$$
A stopped or exhausted child contributes zero. The score is $1+R$ since the fourth voter is strongest. The last voter contributes only $g$. The first four act on all histories. If voter five copies then $R=0$, including the [gain from voter six](../six_last/README.md).

Use
$$
 \nabla R=\nabla J+(R_+-R_-)\nabla p+
 p\nabla R_++(1-p)\nabla R_-.
$$
With coordinates $(v,h,t)$ and $D_i=D(iv,h)$, the local derivatives are
$$
 \nabla p=\tfrac14\left(\frac{2+t(h^2-3v^2)}h,
 \frac{v[t(v^2+h^2)-2]}{h^2},\frac{v(h^2-v^2)}h\right),
 \quad
 \nabla u_i=\frac{(i[1-tu_i(h-2iv)],1-tu_i iv,-u_i iv(h-iv))}{D_i}.
$$
Apply the chain rule at each child. The gain derivative is $(-2l,l(2-l),0)$ for $l=(1-v/h)_+$. For ballot five clip the input intervals to the active region and include zero when copying is possible. The lower bound on the incoming magnitude is positive since the third-ballot output is at most $7/8$. Reorder all derivatives by physical voter and add the contribution of $t$ separately.

## 4. Coverage

The three regions place $d$ before $x$, between $x,y$, or between $y,z$. They correspond to incumbent ranks $234651,134652,124653$ respectively. Intersect with the indicated weak ordering, $c\ge8/13$ rounded down and each quarter of $0\le z\le1$. Subdivide $(x,y,z,c,d,t)$ along a widest side weighted by $(2,3,5,6,2,1)$. The verifier rounds outward with denominator $2^{26}$ and signed overflow traps.

Run `sh n7/six_zc/run.sh`. The [independent audit](audit.md) checks the derivatives, the exchange and the three rank regions. [Exact examples](check.py) test the comparisons and copying boundaries separately.
