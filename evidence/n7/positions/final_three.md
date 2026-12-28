# Two endings after the strongest votes fourth

**Theorem.** Let $M=a_7$ vote fourth. Fix the first three voters in any order, with $a<b<c$ remaining. Then
$$
 \max_{\sigma\in S(a,b,c)}\rho(x,y,z,M,\sigma)
 =\max_{\sigma\in\{bca,cba\}}\rho(x,y,z,M,\sigma).
$$
In every optimal completion with all seven informative, the weakest remaining voter acts last. This statement is local to the given prefix.

**Proof.** [Last-pair sorting](../suffix/README.md) leaves $acb,bca,cba$. For $acb$, use the following exhaustive partition in physical units.

| Hypothesis | Comparison with $bca,cba$ |
|---|---|
| $2b\le M$ | [Joint estimate on agreement](../q4credit/README.md) |
| $2a\le M<2b$ | [Extended joint estimate](../eight7middle/README.md) |
| $M<2a$ | [Informative split ties and a paired bound](../strong_suffix/README.md) |

Each comparison sums conditional differences with one common coefficient. It chooses a fixed order before the signals arrive. If $a$ observes with positive probability in $acb$, one of the two rivals wins strictly. Otherwise $cba$ is at least as good by conditional sorting. Threshold equality makes the relevant dissent probability zero, including when the second or third voter copies on agreement.

All three proofs use integer interval bounds. The [selector](../core/select_order.py) applies the strict exclusion only to seven informative voters. For the global problem, [informative subsequences](../six_positions/seven.md) and [slot expansion](../six_all/slots.md) handle orders with copiers, including all possible ties.

**Limits.** With the strongest third, a [fixed prefix can require $acb$](../suffix_all/gap.md). Even with the strongest fourth, a decreasing opening need not benefit from reversal. At $(10,19,6500,6600,9700,9920,9990)/10000$, order `1046352` beats `0146352` by more than 0.0019, while `3456210` wins against both. [Two exact computations](../strong_suffix/reversal.py) verify the inequalities.
