# Exact sixth-voter threshold

Fix the five strongest voters. For $0<x=a_2<a_3$, there is an explicit cutoff $\tau\le a_3$ with $B_6(x)=B_5$ exactly when $x\le\tau$. Beyond $\tau$, $B_6$ is strictly increasing. The cutoff uses rational operations and square roots given rational abilities.

**Proof.** The [five](../five_last/README.md) and [six](seven.md) lists coincide after deleting the last digit from each six-vote representative. For a five-word $s$, let $W_s$ be its stopped score and $p_r$ the unconditional probability of surviving five ballots with absolute posterior bias $r$. Then
$$
 B_6(x)=\max_s\left[W_s+\sum_r p_r\frac{(x-r)_+^2}{4x}\right].
$$
Each bracket increases strictly once any gain is positive. For each word take the last $x$ where its bracket is at most $B_5$, allowing endpoints by continuity. Their minimum gives $\tau$.

For the [exact calculation](threshold.py), sort $r<a_3$. Through each successive knot accumulate $A=\sum p_r$, $B=\sum p_r r$, $C=\sum p_r r^2$. Set $D=B+2(B_5-W_s)$. At the first next endpoint $z$ with $Az^2-2Dz+C\ge0$, take $(D+\sqrt{D^2-AC})/A$. Include $a_3$ as the final endpoint and return it if there is no crossing.

For the [mixed profile](../five_last/mixed.md), $45.84<2000\tau<45.85$. At $2000x=50$, $345621$ still scores $B_5$ while $245631$ wins strictly. Testing only the winning five-word misses the transition.
