# The informative voters are exactly the strongest voters

**Rank theorem.** On the [strict seven-voter domain](../README.md), a voter is informative if on some positive-probability live history both votes have positive conditional probability. If an optimal order has $k$ informative voters, they are precisely the $k$ strongest. This includes every tied optimum and allows copying ballots between informative ballots.

**Proof.** Defer each noninformative ballot to the end, preserving the relative order of all others. The [coupling](../opening/README.md) retains every previously realized gain. At an optimum no new positive gain is possible, so the informative subsequence is unchanged. At least four voters are informative. The results for [four](../opening/README.md) and [five](../five/README.md) are known, and seven is automatic. The new case is six.

Write the deferred order $(x,y,z,b,c,d,a)$ in physical units with $a$ always copying. Suppose $a$ is not weakest. The [rank lemma](../ranks/README.md) gives $b,c,d>a$, so the weakest ability $h$ occupies one of the first three positions. The [split test](../sixstrong/split.md) requires $d>2a$ and an informative input to $d$ descended from a tied tally after four votes. By [curvature](../sixinsertion/curvature.md), $d<c$ requires $8b<7d$. The [separated case](../single/informative.md) already settles $C=a_7/a_6\ge13/8$.

For $C<13/8$ the [tie lemma](tie.md) and [finite comparisons](certificate.md) exclude every remaining ordering of the other five voters, for every $0<h<a$ consistent with these conditions. This contradiction proves the theorem. The proof uses integer interval arithmetic. See the [independent review](audit.md).

## Consequences for the optimal value and all ties

For $4\le j\le7$, let $B_j$ be the largest probability of choosing correctly by observing the $j$ strongest in some fixed order, stopping when either side reaches four votes or the list ends, and then taking the posterior favorite. Here the subscript counts observations, unlike the stopping threshold in the [one-weak-voter rule](../single/README.md). Then
$$
 B_4\le B_5\le B_6\le B_7=\rho_*,
 \qquad
 \min_{o:\rho(o)=\rho_*}k(o)=\min\{j:B_j=B_7\}.
$$

Appending observations gives the inequalities. A deferred optimum with $k$ informative voters achieves $B_7$ through its first $k$, so $B_k=B_7$. Conversely any $B_j$ maximizer at equality extends optimally by appending the other voters in any order. No appended ballot can be informative. In particular $B_7>B_6$ is necessary and sufficient for every optimum to use all seven signals on some live inputs, which may differ by voter.

The optimal informative subsequences of length $j$ are precisely the $B_j$ maximizers with all $j$ voters informative, provided $B_j=B_7$. The [insertion test](slots.md) recovers all tied orders from these subsequences. Ranking the fully informative lists remains a separate problem.
