# A lower bound on the second opening ability

**Theorem.** In units $p=a_6$ write $C=a_7/p\in[7/4,2]$, $H=a_5/p$, $Q=a_4/p$, $t=p^2$. Outside the region $8C\ge4+2H+17Q$, every optimal order has the form $x,y,1,C,\ldots$ with
$$
 x<y,\qquad y>1/2 .
$$
Inside that region the [three-ratio theorem](../weakfive/joint.md) already gives exactly the six completions of $3456$.

The [ten-opening theorem](../positions/openings.md) gives the prefix and $x<y$. Assume $y\le1/2$. Since $Q<H<1$, the strict reverse inequality implies $H>10/19$, $Q>8/17$. Thus $H$ belongs to the suffix. Write the remaining abilities in decreasing order as $H,d,l$ and put $h=\max(y,d)=Q$.

Apply the [small-pair comparison](pair.md#1-reduction) with $b=H$ and $X=\min(Q,1/2)$. The rival starts $Q,H,1,C,l$. For the upper bound, after last-pair sorting, remove stopping and increase both openers to $X$ and $d$ to $Q$. This leaves suffixes $H,Q,l$ or $Q,H,l$ or $l,H,Q$. These bounds require only that $X$ dominate both opening abilities and the magnitude before $C$ be bounded by $1/2+3X/8<3/4$. The earlier condition $H>C/2$ is unnecessary.

The second run of [the verifier](pair.cpp) uses the same [directed rounding](pair.md#2-bounds-implemented-in-the-certificate) on boxes in $(H,Q,l,C,t)$, now starting at
$$
 [10/19,1]\times[8/17,1]\times[0,1]\times[7/4,2]\times[0,16/49].
$$
It rounds lower endpoints down and upper endpoints up. In addition to ordering and $tC^2\le1$, impose
$$
 C_{\rm hi}\le(4+2H_{\rm hi}+17Q_{\rm hi})/8,\qquad
 Q_{\rm lo}\ge(8C_{\rm lo}-4-2H_{\rm hi})/17
$$
with outward rounding. Run `sh n7/small_open/pair.sh`. The strict comparison passes on 3,891 boxes at depth at most 24.
