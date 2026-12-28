# Four fixed orders above a ratio of seven fourths

**Theorem.** In the [seven-voter model](../README.md) suppose $C=a_7/a_6\ge7/4$. Then
$$
 \max_{\pi\in S_7}\rho(\pi)=
 \max\{\rho(3456210),\rho(2456310),\rho(2356410),\rho(3456120)\}.
$$
Digit $i$ denotes ability $a_{i+1}$. Every maximizer begins $3456,2456$ or $2356$. Each of these four orders is necessary even at $C=7/4$, by [strict global witnesses](../second_d_below/witnesses.md). In fact, $2356410$ is still uniquely optimal at $C=1501/800$. The [exact scan](lower.py) takes $p=1184057/10^7$, $(a_1,\ldots,a_6)=p(76309073,77225582,99985011,99999378,99999483,100000000)/10^8$ and $a_7=Cp$. Its gap to every other order exceeds $237/10^{14}$, by the same integer enclosure as in the strict-witness proof. Continuity implies that the supremum of ratios admitting such a win is strictly above $1501/800$, and the three-order theorem bounds it by two.

The theorem is computer-assisted. Conditional threshold tests recover all ties without another score.

The [verification record](audit.md) lists the certificates and explains the two-part check of the longest traversal.

## 1. Restricting the opening

Use the [three-order theorem](../three/README.md) at $C\ge2$. For the rest measure abilities in units of $p=a_6$. The [ordered-opening theorem](../positions/openings.md) gives $x,y,1,C$ with $x<y$. If $8a_7\ge4a_6+2a_5+17a_4$ the [sharp uniform rule](../weakfive/joint.md) gives exactly six tied completions of $3456$. Otherwise the [small-pair comparison](../small_open/second.md) forces $y>1/2$.

Let $a<b<c$ be the three remaining abilities. For each prefix, the [two-suffix comparison](../suffix_ordered/README.md) gives a best completion among $cba,bca$. It excludes $acb$ strictly whenever $a$ can use a signal as the fifth voter on any positive-probability history. From the three orders with decreasing final pair we can therefore analyze just two for the maximum.

* For $cba$, the [first–sixth exchange](../first_d_below/README.md) excludes $x<b$, even when $b>y$ or $a>x$.
* For $bca$, the [second–sixth exchange](../second_d_below/README.md) excludes $y<c$. Take $y>c$. Let $r_0$ be the smallest magnitude on a tie after four votes. If $b\le r_0$, [copying dominance](../suffix/README.md) makes $cba$ at least as good. If $b>r_0$ and $x<b$, the [first–sixth exchange for this suffix](../first_b_below/README.md) improves strictly.

Thus in every optimal prefix $b<x<y$. Equivalently, $x,y$ are two of the three largest among the five weaker abilities, taken in increasing order. This gives exactly the three possible prefixes. The comparisons are between fixed orders, and excluding both representative suffixes excludes the whole prefix, also at ties.

## 2. Which suffixes require scoring?

At $3456$ retain both. At $2356$ the strict second–sixth exchange always excludes $bca$. At $2456$ we have $b<x<c<y$. With $t=p^2$ put $K(v,d)=(d+v)/(2+tv(d-v))$ on informative observations. Then
$$
 r_0=K(-K(K(-x/2,y),1),C).
$$
Indeed, a split after two followed by confirmation gives the larger pre-$C$ magnitude among split histories. Dissent by $C$ reverses this ordering. A tie after agreement needs confirmation by $C$, giving magnitude at least $C/2\ge r_0$.

If $b\le r_0$, $cba$ weakly dominates as before. If $b>r_0$, two comparisons suffice:

* For $b/c\le17/20$, the [weighted suffix comparison](../low_b_below/README.md) proves $2456310$ strictly better than $2456130$.
* For $b/c\ge17/20$, the [high-ratio exchange](../first_b_below/README.md) proves $3456120$ strictly better than $2456130$.

This proves the four-score rule. The final two inequalities overlap at equality.

## 3. Recovering every tie

Keep all maximizing representatives. Process each winning prefix separately, using physical abilities $a<b<c$ for its unused voters. At $3456$ start with exactly the winning suffixes from the two scored. At $2456,2356$ start with $cba$. At each prefix with $cba$ retained, the following tests add the other eligible suffixes with decreasing last pair. Require the indicated condition on **every** positive-mass history after vote four that has no winner yet and absolute bias $u<c$. Use $K(v,w)=(w+v)/(2+v(w-v))$ now in physical units.

| Add | 3–1 | 2–2, writing $v=K(-u,c)$ |
|---|---|---|
| $bca$ at $2456$ | Trailer favored and $u\ge b$ | $u\ge b,\ v\ge b$ |
| $acb$ at any of the three | Trailer favored and $u\ge a$ | $u\ge a,\ K(u,c)\ge b$, and either $v\ge b$ or $K(-v,b)\ge a$ |

For $bca$ at $2456$, §2 forces copying on every tie, while for $acb$ the two-suffix comparison forces copying everywhere. The [conditional equality calculation](../three/README.md#4-all-ties-from-the-three-scores) now applies. At 3–1 it uses strict adjacent sorting if the weaker fifth voter is active, and a strict gain on moving $c$ ahead of a leader-favored copy. On a tie require every extra gain of $cba$ over the copying order to vanish. Histories with $u\ge c$ require no condition.

Finally, for every retained $fgh$ with $g>h$, add $fhg$ exactly when the signed bias toward the trailer on every live 3–2 history after $f$ lies outside $(-g,h)$. This is [last-pair equality](../suffix/README.md). Sorting the last pair of any maximizing order preserves its value, so these tests exhaust all 5,040 possibilities including endpoint ties.

The [selector](../core/select_order.py) implements this as `four_orders(a)`. The [independent audit](check.py) reconstructs maximizing sets from full scans and state likelihoods, including exact herding thresholds. The [main verification script](../run.sh) includes the interval certificates on which the proof depends.

## 4. The weakest ability as a symbolic parameter

Fix the six strongest abilities with $7/4\le C<2$. For $0<w=a_1<a_2$, all four representatives end with $w$. As in the [three-order formula](../three/README.md#6-a-symbolic-rule-as-the-weakest-ability-varies), for each order $o$ write $L_o$ for correctness through vote six using the posterior favorite on a tie. Then
$$
  4w\rho_o(w)=4wL_o+\sum_h m_h(w-u_h)_+^2 ,
$$
where $h$ ranges over 3–3 histories of positive mass $m_h$ with magnitude $u_h<a_2$. Combine reflected histories. The coefficients do not depend on $w$.

Each 3–1 history after vote four can reach 3–3 by only one path, while a 2–2 history has at most two paths. A copy before the end can eliminate paths. Let $+$ denote confirmation by vote three of the incoming favorite, and $-$ dissent. The bounds on relevant 3–3 histories are

| First two | Third | Fourth dissents | Fourth confirms |
|---|---|---:|---:|
| agree | $+$ | 1 | 0 |
| agree | $-$ | 1 | 2 |
| split | $+$ | 2 | 0 |
| split | $-$ | 2 | 1 |

For the zero on the split row, the third-vote magnitude is at least $1/2$ in units of $p$. The fourth-vote confirmation gives magnitude at least $(7/4+1/2)/(2+(16/49)(3/4))>1$ by monotonicity. Thus each order has at most nine interior thresholds. The four lists have at most **36** distinct thresholds, giving up to 37 pieces with four quadratic scores. Pairwise comparison requires only quadratic roots and sign tests, including the case of identical polynomials.

The bound is attained by $(a_2,\ldots,a_7)=(9990,9993,9997,9998,10000,17500)/18000$. The [exact check](knots.py) verifies all 36 thresholds, matching derivatives at every junction, and checks each score inside every piece against state likelihoods. The maximizing order can change fewer times than the formula.
