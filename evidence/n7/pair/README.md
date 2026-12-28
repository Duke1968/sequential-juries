# A rule for every fixed set of five strongest abilities

**Theorem.** Fix $0<a_3<\cdots<a_7<1$. For all sufficiently small $0<a_1<a_2$, every optimum admits an equal-value order placing the five strongest first. Its optimal reliability is independent of $a_1,a_2$. The following rule gives an explicit sufficient range and recovers **all ties**, including possible earlier placements of copying voters.

Work in physical units. For a permutation $S$ of the five strongest, let $V_j(S)$ be the probability of correctness of the posterior favorite when stopping at $j$ votes on one side or after all five observations, whichever comes first. Put
$$
 B_j=\max_S V_j(S),\qquad
 \Delta=B_4-B_3,\qquad L=\frac12+\sum_{i=3}^7\frac3{8a_i}.
$$
The [strict gap theorem](gap.md) proves $\Delta>0$ without any genericity assumptions. Let $m$ be the minimum absolute posterior bias at any positive-probability node after one through five votes of a strong permutation, stopping at four, including the last vote. There are finitely many nodes and each vote leaves a strictly positive magnitude almost surely, so $m>0$ even at copying thresholds. Require
$$
 L(a_1+a_2)<\Delta,\qquad a_2\le m. \tag{1}
$$

1. For $B_4$ compare $V_4$ on the [six possible maximizers](../five_last/README.md), or on just $34562,24563$ if $8a_7\ge13a_6$. Keep the full set of 120 for $m$ and $B_3$. Every maximizing $S$ followed by the two weakest in either order is optimal. The value is $B_4$.
2. To recover all ties, consider each such maximizing strong sequence and insert the two weakest in either relative order anywhere **except first**. Keep exactly the insertions that suppress no positive gain of a strong voter. In the tree of $S$, the inserted voters simply add votes for the current favorite. If the resulting tally closes earlier, every omitted live vote of $S$ must have ability at most the incoming bias magnitude on every positive-mass continuation of that branch. This is a finite posterior test.

The first test in (1) alone rules out either weak voter in position one. The second test alone ensures that any order starting with a strong voter has value at most $B_4$ and obeys the insertion test for equality.

## Proof

If a strong voter opens, any weak voter on a live history sees a bias of magnitude at least $m$ by induction on the strong votes already cast. Thus both weak voters copy and leave all other posterior updates unchanged. They can only remove subsequent gains by hastening the decision. A strong sequence followed by the two weak voters has value exactly $V_4(S)$. This proves the upper bound and equality test for these orders.

Now suppose a weak voter $h$ opens. Call the other one $b$. For each ordering $S$ of the five strongest, consider a hypothetical initial ballot, equally likely to favor either side, independent of the state and signals, followed by $S$. Stop at four votes or when $S$ ends. This process has exact correctness
$$
 \frac{V_3(S)+V_4(S)}2 . \tag{2}
$$
Indeed generate the whole strong vote sequence without stopping. Exactly one side wins at least three of the five. If it has the initial ballot, we stop on its third vote. Otherwise we stop on its fourth vote or at the end of the list. Conditional on the entire strong sequence either alternative has probability $1/2$. The initial ballot provides no information.

For a fixed initial ballot and tally, a continuation using only the strong voters has expected correctness Lipschitz in the signed prior bias, with constant at most $L$. To see this, the terminal payoff $(1+|v|)/2$ has constant $1/2$. Adding one more voter of ability $d$ to the front increases the constant by at most $3/(8d)$. Indeed the two conditional values lie in $[1/2,1]$, and the vote probability has derivative at most $3/(4d)$ in absolute value. The signed posterior children are increasing and their weighted sum of derivatives is at most one by differentiating the posterior martingale, as in the [continuity lemma](../regimes/neighborhoods.md). Copying also satisfies the bound. At the threshold the disappearing branch has zero mass and the surviving branch agrees with copying, so the pieces join continuously.

The actual first ballot is marginally fair and leaves signed bias $\pm h/2$. Inserting $b$ anywhere after it costs at most $Lb/2$ in the upper bound. Indeed, count its posterior update but ignore its vote in the tally. This can only delay stopping and hence weakly increases expected correctness. The continuation now uses only strong voters, with the same tally as if $b$ were absent. For signed bias $v$ and child $V$,
$$
 \mathbb E|V-v|=\frac{(b^2-v^2)_+(1-v^2)}{2b}\le b/2
$$
by the two-point posterior formula. This also applies if the continuation is empty. Finally replacing the initial bias by zero costs at most $Lh/2$. Thus any weak opening satisfies
$$
 \rho\le \frac{V_3(S)+V_4(S)}2+\frac L2(h+b)
 \le B_4-\frac{\Delta-L(a_1+a_2)}2<B_4 .
$$
Playing the maximizing strong list first always attains at least $B_4$, proving the claim.

**Dependencies.** The positive gap invokes the [symbolic five-voter theorem](../../symbolic/README.md). At a particular input the two maxima may instead be evaluated over all 120 permutations. The [exact rule](rule.py) and [checks](check.py) use this second approach.
