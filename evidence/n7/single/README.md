# One sufficiently weak voter

**Theorem.** Fix any $0<a_2<\cdots<a_7<1$. For every sufficiently small $a_1>0$, the optimal value and the **entire set of optimal orders** are independent of $a_1$. Every optimum can move its weakest voter to the end without losing value. No optimum starts with that voter.

Use physical abilities and zero-based ranks. For a permutation $S$ of ranks $123456$, define $V_j(S)$ as expected correctness of the posterior favorite at the first time one side has $j$ votes or after all six votes, whichever comes first. Set
$$
 B_j=\max_S V_j(S),\qquad \Delta=B_4-B_3,\qquad
 L=\frac12+\sum_{i=2}^7\frac{3}{8a_i}.
$$
Let $m$ be the minimum magnitude of the signed posterior bias after at least one vote at every positive-probability node of every six-voter tree stopped at four votes, including terminal nodes. Both $\Delta$ and $m$ are strictly positive. A sufficient range is
$$
 0<a_1<a_2,\qquad a_1\le m,\qquad L a_1<\Delta . \tag{1}
$$

### Exact selection and ties

* The optimal reliability is $B_4$. Take every maximizing $S$ and insert rank 0 after $i$ strong voters, $i=1,\ldots,6$.
* In the tree of $S$, consider every positive-mass history immediately before an informative vote, meaning that the next ability strictly exceeds the incoming bias magnitude. Disallow slot $i$ if such a history has length at least $i$ and the sign of its $i$th ballot occurs three times in that history.
* The remaining insertions give exactly all winners. Slot 6 always survives. Other permitted slots need not be consecutive.

**Computing the maxima.** For $B_3$ omit one of the six and compare the two [five-voter candidates](../../abbreviated/README.md) on the other five, for 12 scores total. The following counts for $B_4$ exclude the separate calculation of $m$ and tie tests.

| Ratio $C=a_7/a_6$ | Permutations needed for $B_4$ | Count |
|---|---|---:|
| $C<3/2$ | [Full-domain representatives](../six_positions/seven.md) | ≤6 |
| $3/2\le C<2$ | $345621,245631,235641$ | 3 |
| $C\ge2$ and at least one extra inequality below | $345621$ | 1 |
| Other $C\ge2$ | $345621,245631$ | 2 |

The [one-score conditions](../twofold/pool.md) are $8a_7\ge4a_6+17a_5$, $50a_7\ge123a_6$ or $8a_7\ge6a_6+17a_4$. For all reduced rows also check the last-pair reversal of each maximizing strong order for equality in $V_4$. Apply the insertion rule separately to every such tie.

## Proof

**Positive constants.** A third vote for some side is inevitable by vote five. Thus $B_3$ is the largest five-voter optimum over the six subsets. On a subset attaining it, the [strict gap theorem](../pair/gap.md) gives a possibly different order with five-observation $V_4$ strictly above $B_3$. Appending the omitted voter cannot reduce expected correctness, proving $\Delta>0$.

The posterior bias is the probability of state $+$ minus that of state $-$. At incoming signed bias $v$ toward the prospective ballot and $|v|<d$, a voter of ability $d$ gives this ballot with probability and resulting magnitude
$$
 P(v,d)=\frac{(d+v)[2+v(d-v)]}{4d},\qquad
 K(v,d)=\frac{d+v}{2+v(d-v)}.
$$
At $|v|\ge d$ the vote copies the current favorite. Thus each positive-mass ballot points to the new favorite and leaves nonzero bias, even at a copying threshold. The minimum $m$ is over a finite nonempty set of positive numbers. The conditional increase in expected correctness from another observation is
$$
 g(d,|v|)=\frac{(d-|v|)_+^2}{4d}
$$
by the [posterior calculation](../opening/README.md). This also justifies the weak increase under appending a voter above.

**Strong first.** By induction, until a decision any weak ballot after a strong voter sees exactly a strong-tree bias of magnitude at least $m$. It copies the immediately preceding strong ballot without changing that bias. Thus it can only suppress later gains by making the tally close sooner. Appending the weak ballot attains $V_4(S)$ even if the strong list ends 3–3. An earlier insertion after vote $i$ suppresses a positive gain exactly when an informative strong vote has a preceding live history with three ballots of the sign repeated at $i$. Indeed on this history adding that copy has already closed the tally. Conversely any suppressed gain occurs on such a history in the strong tree. This gives the slot test, including copying equalities.

**Weak first.** First replace the initial vote by an independent fair ballot with zero informational content. Subsequent voters know this convention. The accuracy for a fixed $S$ is exactly
$$
 \frac{V_3(S)+V_4(S)}2 . \tag{2}
$$
Generate all six strong votes without stopping, independently of the fair ballot. Let $A$ be the first side to reach three strong votes. If the fair ballot is for $A$, the decision occurs at the third vote for $A$. Otherwise the decision occurs at its fourth vote or at the end of the list. Indeed the other side cannot reach three strong votes before the sixth, since $A$ reached three first. At a final 3–3 the sixth vote favors that other side and also names the posterior favorite. Conditional on the full strong sequence the two cases each have probability $1/2$. The decisions coincide pathwise with the two stopped rules, proving (2).

For either fixed initial ballot, the continuation using $S$ has expected correctness Lipschitz in the signed prior bias with constant at most $L$. The terminal value $(1+|v|)/2$ has constant $1/2$. A preceding voter of ability $d$ adds at most $3/(8d)$. Indeed $|P_v|\le3/(4d)$ and both continuation values belong to $[1/2,1]$. On the active range the signed child biases $K(v,d),-K(-v,d)$ are increasing. Their probability-weighted derivatives sum to at most one by differentiating the posterior martingale and using $P_v\ge0$. Copying preserves the preceding bound. At equality the vanishing branch has zero mass and the surviving branch joins continuously. This proves the bound by induction over the piecewise smooth continuation, as in the [continuity lemma](../regimes/neighborhoods.md).

The actual first ballot is marginally fair with posterior bias $\pm a_1/2$. Conditional independence allows the same continuation at this altered bias. Hence the reliability of every weak opening satisfies
$$
 \rho(0S)\le \tfrac12(V_3(S)+V_4(S)+La_1)
 \le B_4-\tfrac12(\Delta-La_1)<B_4 .
$$
This proves the theorem before any rank reductions.

**The reduced rows.** Fix the six abilities and take any positive $a_1$ satisfying (1), which exists by the strict gap. Appending it to *each* $V_4$ maximizer gives a seven-voter optimum. Thus at $C\ge2$ every such sequence has rank 6 fourth by the [position theorem](../third/README.md), and at $C\ge123/50$ it begins $3456$ by the [opening theorem](../lower_open/README.md). For a fixed prefix with the strongest fourth, $V_4$ cannot decrease on placing the stronger remaining voter fifth. At a 2–2 tally both observations enter the stopped value, so use the [two-observation comparison](../twofold/README.md). At 3–1 the trailer must win both observations to be selected, including by the posterior favorite on a 3–3 finish. Use [consecutive-vote sorting](../suffix/README.md). Thus each maximizer with an increasing last pair has a maximizing reversal, justifying reversal-based tie recovery without any assumption that all six positions are informative.

The [two-candidate theorem](../twofold/two.md) proves the remaining reduction among descending representatives. The general comparison uses integer certificates. The [three-ability theorem](../weakfive/wedge.md) gives an independent analytical shortcut whenever $C\ge2$ and $8a_7\ge4a_6+17a_5$, regardless of $a_1$.

For $C<2$ apply the [six-vote theorem](../six_positions/README.md). A strongest-third order requires $3a_6>2a_7$. At equality and above, at most three strongest-fourth representatives remain. There is also an independent argument from $13/8$.

For $13/8\le C<2$, append the same sufficiently weak voter to each maximizer as above. The [four-order theorem](../four_close/README.md) restricts the openings to $3456,2456,2356$. The [weighted comparison](weighted.md) proves that a decreasing final pair weakly dominates separately for each opening. Test the reversal of every maximizing representative for equality. The [direct proof at 3456](split_pair.md) gives a separate hand argument for that prefix from $7/4$ onward.

All three representatives are necessary even at $C=13/8$. For the six strongest take $(v,79,80,130)/1000$ with $v=(10,41,61),(31,52,69),(49,52,78)$ respectively. The [exact scans](witnesses.py) verify each unique maximum among the 720 strong lists and reconstruct the first two scores from state likelihoods.

## Implementation and checks

For the six-vote objective alone, `six_orders(strong)` returns every maximizing word and its exact probability. The [position theorem](../six_positions/README.md) justifies the first two rows. When the strongest is fourth, the [last-pair proof](../six_last/README.md) permits reversal-based tie recovery at every ratio.

[rule.py](rule.py) uses exact rational arithmetic and the Python standard library. Pass six strictly increasing abilities to <code>constants</code> to get $(B_3,B_4,m,L)$ and a dictionary of permitted slots for each maximizing strong sequence. Pass all seven to <code>solve</code> for the sorted tuple of maximizing orders and their common reliability. Outside (1) it returns <code>None</code>. Use integers, fractions or decimal strings for exact inputs. Both functions support <code>exhaustive=True</code> to compute the two maxima over all 720 strong permutations directly. Outside the three-ability region the default reduction in $2\le C<12/5$ also uses the computer-assisted position theorem. Direct evaluation of $\Delta>0$ at an input is independent of the general five-voter gap proof.

The implementation takes the minimum over the full prefix tree, reflecting the first ballot. It records all forbidden insertion slots in a bit mask. This traversal for $m$ is still required when very few scores suffice for $B_4$.

Run <code>python3 n7/single/check.py</code>. The [checks](check.py) reconstruct posterior values from state likelihoods, test the fair-ballot identity, compare both modes and verify all ties against 5,040 orders on 15 rational inputs. Examples include

* $(10^{-8},.075,.078,.081,.097,.099,.209)$, with exactly $3456021$ and $3456210$ optimal. Slots 4 and 6 survive while slot 5 fails.
* $(10^{-7},.009181,.010585,.017598,.017752,.017756,.026081)$, with unique winner $2456310$.

These are examples within the sufficient region. Neither the optimum nor the sufficiency of (1) is inferred from sampling.
