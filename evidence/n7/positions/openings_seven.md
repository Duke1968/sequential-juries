# Restrictions on the first four voters

Let $M=a_7$ and divide all abilities by $M$. Count positions from one and number ability ranks from zero.

## Strongest third

For **every maximizing order** $(x,y,1,w,c,d,e)$, $w>1/2$. The [insertion theorem](../seven_thirdlow/README.md) treats seven informative voters. The [deletion proof](../seven_thirdlow/copier.md) covers all copier placements, including indifference at copying. Consequently all first four voters are informative. In fact $x$ and $1$ always observe, $y>x/2$ since deletion cannot put the strongest second, and $w$ observes after third dissent at least on the opening agreement path.

If any voter copies throughout, the first four are the four strongest in the order prescribed by the [six-voter theorem](../six_thirdx/README.md). To see this delete one copier, which must be in the last three. The remaining six-list is optimal and retains the first four. Every omitted voter is weaker than every informative voter by the [rank theorem](../six_all/README.md).

The [high-second theorem](../high_second/README.md) gives **$y>1/2$ at every ratio**. In particular two of the nonmaximal voters among the first four exceed half. If $x\ge2/3$ and $w\ge7/8$, the [opening secant](../seven_thirdinc/README.md) also forces $x<y$. With a copier, deletion leaves the increasing pair of the six-list.

### Exactly three weak voters

For $q=3$ and the strongest third, [voter six is weak](../late_high/README.md). A weak opener now forces a [high fifth voter](../third_high5/README.md), which is strictly suboptimal. Otherwise the final three are weak and [the opening increases](../v3third/README.md). The [weakest-first suffix exclusion](../v3third/acb.md) leaves exactly the prefixes $3465,3564,4563$ with one of $210,120$. For $120$ use the [small-voter comparison](../v3bsmall/README.md), the [4563 exclusion](../v3b0/README.md) and the [complete 3564 exclusion](../q3mid/README.md). This leaves $3465210,3465120,3564210,4563210$.

For $q=2$, first and fifth cannot both be weak by [the high last-pair comparison](../q2last/README.md). If only the first and seventh are weak, the [lower](../q2low/README.md) and [upper](../q2weak/README.md) fourth-ability comparisons apply. Sorting the last pair leaves no further weak-opener case.

## Strongest fourth

In $(x,y,z,1,c,d,e)$ put $H=\max(c,d,e)$. If $H\le1/2$, **every maximizing order has $x<y$**. For a fully informative order this is the [opening comparison](../seven_fourinc/README.md). If a tail voter is a copier, delete it. The six-list still has the strongest fourth, so its opening pair must increase. A copier among the first three is impossible here, since deleting it would put the strongest third and $c\le1/2$ fourth, contradicting the [six-voter fourth-position bound](../six_wtail/README.md).

For $x\ge3/4,\ H\le5/8$ the same comparison forces $x<y$ for fully informative orders. So does the [separate last-pair test](../seven_fourinc/coverage.md) when $x\ge7/8$, $z\ge3/4$ and $e<c<d$. Any exception with a copier would require that **only voter two** always copies and $2y\le x$. A tail copier would again leave a six-list with increasing pair. If the sole copier were voter three, deleting it would leave $x,y$ as the opening pair of a six-list. Deleting a third-position copier also rules out copiers in both positions two and three, since the resulting optimal six-list must have an increasing pair.

A [two-suffix theorem](final_three.md) applies for every prefix with strongest fourth. Thus on informative maximizers $e<\min(c,d)$. With $x,z\ge3/4$ and $e<c<d$, a [sharper opening comparison](../u7bca/README.md) forces $x<y$.

**Which voters must exceed half.** Suppose $q\le3$, where $q$ counts the abilities at most half. In a fully informative maximizer $z>1/2$ and $y>1/2$. For $C=M/a_6\ge13/8$ this follows from the [three possible prefixes](../four_close/README.md). Otherwise $a_6/M>8/13$.

* The [weak-triple theorem](../weak_triple/README.md) excludes three weak voters. If $z$ is weak and only one opener exceeds half, use the [mixed-pair comparison](../u7x/README.md).
* If $z$ is weak with both openers high, $e<\min(c,d)$ leaves one of $c,d$ high [when $q=3$](../u7xy/README.md) and both high [when $q=1,2$](../u7xy/high.md). One of two six-voter prefixes gives a strict improvement. This requires an informative third vote.
* When $x,y$ are weak and $z$ is high, informativeness gives $x<2y$. At $q=3$ two suffix voters exceed half and the weakest acts last. At [$q=2$](../u3weak/high.md) all three exceed half. In either case the largest nonmaximal ability occurs among $z,c,d$. The [two weak openers comparison](../u3weak/README.md) gives a strict improvement.
* If $x$ is high and $y$ weak, the all-weak suffix case is already excluded by the decreasing-opening rule. Otherwise $H=\max(c,d)>1/2$. Apply the [weak-second comparison](../u7yx/README.md) with $e<\min(c,d)$. For $q=2$, if all three opening voters are high, [the first pair increases](../u7yx/both.md).
* For $q=2$ the [weak-opener exclusions](two_weak.md) remove all remaining words starting with ranks $0,1$. This argument treats both orders of the weak abilities and all third-ballot copying thresholds.
* For $q=3$, three high opening voters must be in [increasing order](../v3front/README.md) since the tail is weak. If the opener is weak, exactly one suffix voter is high. A high sixth voter is suboptimal for both [increasing](../v3late/README.md) and [decreasing](../v3reverse/README.md) high pairs. In these two comparisons the largest nonmaximal ability exceeds $8/13$ when $C<13/8$. At and above that ratio use the [four-order result](../four_close/README.md). For a high fifth voter [the second and third must increase](../v3high/README.md).
* In $(x,y,z,1,H,W,e)$ with $q=3$ and weak opener $x$, if $x<W$ and $H<z$ apply the [lower](../v3six/README.md) and [upper](../q3down/README.md) first–sixth comparisons. For $x<W$ and $H>z$ apply [mode 1](../v3quarter/README.md#mode-1) and [its upper extension](../q3up/README.md). For $x>W$ and $H>z$ use [third–fifth promotion](../v3promote/README.md). The two remaining weak-opener words are $2356410,2456310$. With three high opening voters [the last three](final_three.md) give $3456210,3456120$.

For $q=4$, if just one of $x,y,z$ is above half, [it cannot open](../q4opener/README.md).

## Representative count

Set $C=a_7/a_6$ and $q=\#\{i<7:2a_i\le a_7\}$. With a decreasing final pair the number of orders needed to attain the maximum is at most
$$
 \begin{cases}
 3+4\mathbf1_{\{C<3/2\}}&q=0,1,\\
 3+3\mathbf1_{\{C<3/2\}}&q=2,\\
 4+4\mathbf1_{\{C<3/2\}}&q=3,\\
 4+2\mathbf 1_{\{16a_6>13a_7,\ 3a_5>2a_7\}}&q=4,\\
 4&q\ge5.
 \end{cases}
$$
* **Strongest fourth, $q<4$.** For $q=0,1$ the [high-ability comparisons](../EIGHT_ORDERS.md#strongest-fourth) leave three words ending in $10$. For $q=2$, [three remain](two_weak.md) with $i<j<k=5$ and a descending suffix. For $q=3$ two words have an all-high opening. The [weak-opener comparisons](../v3quarter/README.md) leave two more.
* **Strongest third, $q<4$.** For $q=0,1$ the [high-ability comparisons](../EIGHT_ORDERS.md#strongest-third) leave the same four words as for $q=3$. For $q=2$, [three remain](two_weak.md) with the increasing first pair and suffix $210$. For $q=3$ retain just the four words above. [Rank and tie audit](three_weak.py) enumerates the list and checks complete scans. Apply the [sharper regional rules](README.md) from $13/8$.
* **Exactly four weak voters.** The [reduced table](../four_weak/README.md) leaves four representatives with strongest fourth. The two strongest-third representatives require both [strict thresholds](../r4third/README.md). Each of the six increases up to the strongest voter. These bounds count scores before restoring ties.

For $1<C<3/2$ this gives

| $q$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Upper bound | 7 | 7 | 6 | 8 | 6 | 4 |

The last column uses the [four-order theorem](../half_four/README.md). Whenever $2a_5\le a_7$, every maximizer opens $ij56$ with $i<j\le4$ in zero-based ranks. Only three of the [ten openings](../seven_twohigh/top.md) can attain the maximum. Two need just the descending suffix to represent their maxima when they win.

The [selector](../core/select_order.py) tests only the allowed seeds. The seed set contains six [copier representatives](../six_positions/seven.md), and every seed has an increasing opening pair. In the four-weak region, a strongest-third seed must start $3465$ and satisfy both ability thresholds. The [high-neighbor exchange](../s4swap/README.md) excludes $3564210$ even with copiers. The additional strongest-fourth tests apply only when screening additional fully informative contenders. The [slot expansion](../six_all/slots.md) still recovers all tied interleavings. The [65-profile audit](opening_check.py) checks the count, exact winners, ties and every excluded fully informative order against complete scans.
