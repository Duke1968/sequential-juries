# Six observations with quota four

**Theorem.** Take $0<a_2<\cdots<a_7<1$ and write digit $j$ for $a_{j+1}$. Stop on reaching four votes on either side or after six observations, deciding for the posterior favorite. Let $M=a_7$, $C=M/a_6$.

Every maximizing six-list puts the strongest third or fourth. The [second-place exclusion](../six_second/README.md) completes the position proof. The final [representative theorem](seven.md) uses integer interval certificates.

| $C$ | Positions for the strongest | Maximum scores to compare before recovering ties |
|---|---|---:|
| $(1,3/2)$ | 3, 4 | 6 |
| $[3/2,2)$ | 4 | 3 |
| $[2,\infty)$ | 4 | 2 |

Every maximizing six-list begins with an increasing pair. If the strongest votes fourth, the first three increase and the third voter is second strongest. The two remaining voters include the weakest.

## Proof

[First](../six_front/README.md), [fifth](fifth.md) and [sixth](../six_late/README.md) are each strictly excluded. To use seven-voter results, append a sufficiently weak $a_1>0$ by the [one-weak-voter theorem](../single/README.md). Every maximizing six-list then extends to a seven-voter optimum. This gives the [six-fifths](../early_lower/sixths.md) and [conditional third-place](../third_lower/README.md) restrictions. At $C\ge13/8$ use the [separated rules](../single/README.md#exact-selection-and-ties).

In the remaining comparisons divide abilities by $M$ and use $t=M^2$ and $K(v,b)=(b+v)/(2+tv(b-v))$ on active votes.

**Strongest second.** Write $(x,1,z,w,c,d)$. If $z\le K(-x/2,1)$ it copies everywhere. Deferring it to the end would preserve optimality and every previous gain. With the additional weakest voter, the result would have at most five informative voters and strongest second, violating the [five-voter position theorem](../five_positions/README.md).

For
$$
 K(-x/2,1)\le z\le K(x/2,1)
$$
we have $1/4\le z\le3/4$. Since $C<6/5$, $\max(x,w,c,d)\ge5/6$. The [direct comparison](second.cpp) proves strict domination by one of $345621,346521,245631$. It applies the [stopped-score bounds](bounds.md), first trying just four observations of $345621$ as a lower bound. The initial six coordinates $(x,z,w,c,d,t)$ range over the unit cube with $1/4\le z\le3/4$. The two $K$ bounds tighten $z$ using the upper endpoint of $x$ and lower endpoint of $t$. If only one ability can reach $5/6$, impose this lower bound on it. Bisection weights are $(5,3,5,2,2,1)$. The proof visits 76,047,901 boxes after contraction, depth at most 40.

Therefore $z>K(x/2,1)$. A [further exchange](../six_front/active.md) excludes $z\le7/8$, $\max(x,z)\ge5/6$ and $\max(w,c,d)\le3/8$ simultaneously. Sorting the triple can fail on either side of the agreement threshold. At physical abilities $(12,42,47,86,91,100)/1450$, $362415$ beats $236415$ by more than $6943\cdot10^{-9}$ but loses to $345621$. The active exchange link gives an example above the threshold.

In fact every maximizing six-list with strongest second must use all six signals. If any voter always copies, appending a sufficiently weak voter gives an optimum with at most five informative voters and the strongest second, which is impossible. In particular, putting $U=K(x/2,1)$, we must have $w>K(-U,z)$. Since $z>U$, the minimum magnitude after three votes is attained by dissent after agreement. This history has positive probability and all histories are live through vote three.

The [two local comparisons and six remaining cases](../six_second/README.md#proof-for-six) contradict these necessary conditions for second.

**Strongest third.** If $y\le x/2$ the second voter copies. Deferral puts the strongest second with at most five informative voters after appending a weak voter, again impossible. The [weak opener exclusion](../six_weakop/README.md) gives $\max(x,y)>2/3$, in strongest units. The [opening theorem](../six_third_inc/README.md) then gives $x<y$. Thus $y>2/3$ and $C<3/2$.

The [fourth-voter exclusion](../six_thirdw/README.md) requires $w$ to copy everywhere if $w\le1/2$. The [copy comparison](../six_wtail/copy.md) rules this out. In fact [$w>\max(1/2,c,d)$ and $c<7/8$](../six_wtail/README.md). The [first-voter comparison](../six_thirdx/README.md) and its [extension](../six_thirdx/higher.md) give $x>\max(c,d)$. Thus ranks $3,4,5,6$ fill positions one through four. The [tail comparison](../six_tail12/README.md) discards $356412,456312$ except for ties.

**Strongest fourth.** By the [last-pair theorem](../six_last/README.md) keep $xy z\,1\,cd$ with $c>d$. Recover a reversed pair only if the retained order wins and reversal preserves its score. With $x>y$, [sorting the opening](../six_inc/README.md) strictly improves if $c\le1/2$. For $c>1/2$, the same comparison follows from [the continuation bound](../six_inc/README.md#6-wider-range-for-a-sufficiently-unequal-opening-pair) or [its extension](../six_inc/high.md) when
$$
 d\le K(1/2,c),\qquad (2y^2\le x^2\ \text{or}\ 2d\le3x).
$$
These comparisons also apply at equality in the stated weak bounds.

The [full comparison](../six_fourinc/README.md) handles the remaining decreasing openings. This also excludes a decreasing opening with $c<d$, since reversing its last pair preserves or increases its value.

With $x<y$ the [copying](../six_midcopy/README.md) and [active](../six_midcopy/active.md) cases force $y<z$. In particular $z>K(x/2,y)$, since $K(x/2,y)<y$. The [third–sixth comparison](../six_zd/README.md) excludes $z<d$, and the [third–fifth comparison](../six_zc/README.md) excludes $d<z<c$. Now $z>c>d$. The [first–sixth comparison](../six_xd/README.md) gives $x>d$. Hence $z$ ranks fifth and $d$ first. See the [rank audit](fourth_audit.md).

## Reproduction

Call `six_orders(strong)` in [the exact rule](../single/rule.py) with six increasing rational inputs. It returns all maximizing words and the common probability. Pass `exhaustive=True` for a full comparison. The [seven-voter selector](../core/select_order.py) uses the [copier consequence](seven.md).

Run `sh n7/run.sh` for all dependencies. The [audit](check.py) compares the rule with 720 orders on 28 profiles, 17 with ties. Nine scans independently integrate both signal likelihoods. The tests are diagnostics, separate from the interval proofs.
