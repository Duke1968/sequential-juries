# Analytical selector with arbitrary nonempty seeds

[Plain mode](../core/select_order.py#L249) needs neither candidate classification nor interval results. Each valid seed gives a lower integer. [Floors](likelihood.md) lose $<35$ units, including prefix plus unbalanced continuation. Tied terms round upward separately. Thus $U\le L$ excludes strictly. Refinement keeps every potential tie, even at one bit.

* **Prefix.** [Deferral](observation7.md) preserves each pre-stop gain. Equality forbids any newly informative input on extra play. Fewer than four active names lose by unstopped prepending. Defer the first inactive among positions 2–4 repeatedly, decreasing inactive-before-active inversions.
* **Suffix.** [Sorting](suffix_base.md) covers 3–1 and the final pair. On 2–2 use [variance and last gain](../core/README.md#L62), the latter bounded by $\max s(1-s)^2=4/27$ on $[0,1]$. Copying first loses weakly to descending. Otherwise maximum confirmation minimizes following dissent. An inactive last vote on tied descendants triggers [fixed mixture](six_ranks.md#L68) or [conditional twofold](../twofold/README.md#L13). The latter uses $r\ge5/[8(1-t)]$, giving $(3-4t)r^2>1$, and assumes strongest fourth.
* **Ranks.** [Four to six](six_ranks.md#L16) includes corrected fourth comparison. For $d<c$ apply [third](six_strong.md), [tangency](six_insertion.md), [split](six_ranks.md#L128), then slope/curvature. Twofold gives $d<c$, $R\ge d$. The $d\le c/2$ guard is unreachable since $R\ge c/2$. For $c<d\le\theta(c)$ the [extra guard](../sixstrong/README.md#L89) avoids the $B$ join or agreement copies. $J'(0)\le0$ gives decreasing penalty by log concavity. Then $3J\le d/6<1/4$ ensures strict split convexity via (1).
* **Recovery.** Each winning informative prefix retains a winner. Test six completions then reverse deterministic insertions recursively by exact equality, including coexistence.

[Checker](plain_selector.py) passed symbolic identities and three independent seed tests.
