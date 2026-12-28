# Ten openings from a ratio of seven fourths

The [extension to thirteen eighths](threshold.md) retains these openings and requires at most three suffixes per pair.

**Theorem.** In the [seven-voter model](../README.md), let $p=a_6$ and $C=a_7/p\ge7/4$. Every maximizer, including each tie, has prefix
$$
 (a_i,a_j,a_6,a_7),\qquad 1\le i<j\le5.
$$
Given such a prefix, write $a<b<c$ for the three remaining abilities. For the global maximum the following fixed orders suffice.

| Ratio | Prefixes to consider | Suffixes | Maximum number of distinct scores |
|---|---|---|---:|
| $7/4\le C<15/8$ | all ten | $cba,bca,acb$ | 30 |
| $15/8\le C<2$ | all ten | $cba,bca$ | 20 |
| $2\le C$ | $3456,2456$ in zero-based digits | $cba,bca$ at $3456$, $cba$ at $2456$ | 3 |

These are intermediate bounds. The [four-order theorem](../four/README.md) further reduces the first two rows to four scores. The reductions use integer interval arithmetic.

## Proof of the prefix restriction

For $C\ge2$ apply the [earlier opening theorem](../ordered/README.md). For $7/4\le C<2$ measure abilities and posterior magnitudes in units of $p$. Write $t=p^2$,
$$
 K(v,h)=\frac{h+v}{2+tv(h-v)}\quad(0\le v<h),\qquad K(v,h)=v\quad(v\ge h).
$$

1. The [position exclusion](README.md) forces the strongest fourth. Write the prefix as $x,y,z,C$. If $y\le x/2$, voter two copies with probability one. [Deferring](../opening/README.md) that voter would give a weakly better order with the strongest third, a contradiction. The [agreement exclusion](../middle_below/copy.md) also gives $z>K(x/2,y)$, including for a reversed pair.
2. The [unit exchange](../unit_below/README.md) gives $\max(x,y,z)=1$. Its strict improvement for a unit ability in the suffix does not require the opening pair to be sorted.
3. If $x>y$, set $Y=x$, $X=y/x$. Then $1/2<X<1$, $\max(Y,z)=1$, $z>K(Y/2,XY)$. Sort the final pair without loss. The [pair comparison](../open_pair/active.md) now improves strictly. This proves $x<y$.
4. If $y=1$, the [middle exchange](../middle_below/unit.md) with $z>K(x/2,1)$ improves strictly. Hence $z=1$, as claimed.

These implications use a fixed comparator for all histories in each exchange. The [additional exclusion](../small_open/pair.md) gives $a_j>17p/32$ if $c>a_7/2$.

## Selection and equalities

Evaluate the indicated scores by the [exact recursion](../core/README.md). The [last-pair dominance](../suffix/README.md) proves the first row. The [two-suffix theorem](../suffix_below/README.md) proves the second and strictly excludes an informative $a$ in $acb$. The [three-order theorem](../three/README.md) proves the last and gives its own equality rules.

For the first two rows keep every maximizing representative. For the second row add $acb$ when $cba$ is retained and the following conditions hold on **every** live history after four votes with absolute bias $u<c$. Use physical units and put $k(v,w)=(w+v)/(2+v(w-v))$.

* Require $u\ge a$. At 3–1 the trailing side must be favored.
* At 2–2 require $k(u,c)\ge b$. Write $r=k(-u,c)$. Require $r\ge b$ or $k(-r,b)\ge a$.

Indeed if $a$ copies everywhere, descending order weakly dominates on every history. These are exactly the [conditional equality conditions](../ordered/README.md#exact-tie-recovery-without-additional-scores), which use only copying and last-pair dominance after the exclusion of informative $acb$.

In both rows, for each retained $fgh$ with $g>h$, include $fhg$ exactly when no live 3–2 history after $f$ has bias **toward the trailer** in $(-g,h)$. This is the [last-pair equality rule](../suffix/README.md). All thresholds use positive-mass histories. Sorting the last pair of any optimal order preserves optimality, so this list exhausts the ties.

The [independent diagnostic](openings.py) checks the cases below two at and around both cutoffs, including exact copying switches. It tests all ten prefixes separately and compares the complete maximizing sets to scans of all 5,040 orders.
