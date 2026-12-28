# A finite rule for every fixed top quadruple as the lower three abilities vanish

**Theorem.** Fix arbitrary $0<a_4<a_5<a_6<a_7<1$. For all sufficiently small $0<a_1<a_2<a_3$, the optimal orders obey one of two descriptions.

* All four strongest voters act first. Every maximizing four-observation order is then optimal, with all six suffix permutations.
* Exactly one weak voter opens. The four strongest then act in a maximizing four-observation order whose last voter copies after unanimous predecessors at zero starting bias. The last two voters can be sorted in descending order. At most **nine** seven-vote values need comparison before tie recovery.

This includes ties among four-observation maximizers and exact herding thresholds. The following constructive rule gives a sufficient upper bound on $a_3$ and distinguishes the two cases.

## Inputs and tests

Use $B,K,P$ from the [insertion theorem](insertion.md), $e=a_3$, $\eta=(a_1+a_2+a_3)/4$ and $L=(1-a_7^2)^{-2}$. Let $\mathcal M$ be the set of all permutations of $a_4,\ldots,a_7$ maximizing $B$. Let $\delta$ be the gap to the highest value strictly below that maximum, or infinity if no lower value exists. The [four-observation comparison](../four_rotation/README.md) gives $\mathcal M\subseteq\{3456,3465,3564,4563\}$, in zero-based ranks.

For each $T=(x,y,z,b)\in\mathcal M$, let
$$
 q=K(x/2,y),\quad U=K(q,z),\quad t=K(-K(-x/2,y),z).
$$
Let $m_4$ be the least absolute posterior bias after $T$ at zero initial bias on a history of positive probability. Write $\gamma_3$ for the least magnitude after any of the first three votes or distance between a voter's ability and incoming magnitude before any of those votes. These quantities depend on $T$.

Require $\eta<\delta$ and, for every $T\in\mathcal M$, $e<m_4$ and the corresponding test
$$
\begin{array}{ll}
 b>U: & \eta<(b-U-e)_+^2/(32b),\\[2mm]
 b\le U: & \eta<(z-q-e)_+^2/(32z),\qquad
 2L^4 e<\min\{\gamma_3,b-t\}.
\end{array}
$$
All conditions hold for sufficiently small $e$. Indeed $\eta<3e/4$, $m_4>0$ by positive probability, $\gamma_3>0$ and $z>q$ since $x<y<z$, and $b>t$ by [the insertion lemma](insertion.md).

## Selection and proof

Discard every order whose four strongest voters in their relative order do not belong to $\mathcal M$. This is strict by the [deletion bound](../four_rotation/tails.md), since $\eta<\delta$. Write $B_*=\max B$.

For each $T$ with $b>U$, the same [stopping argument](../four_rotation/tails.md) excludes placing any weak voter before $b$. All orders starting with $T$ have reliability $1/2+B_*$ since $e<m_4$. If all $T$ pass this first test, these orders give exactly the first case.

Now assume some $T$ has $b\le U$. For each such $T$, opening with any weak voter $w$ and following with $T$ gives reliability at least
$$
 1/2+F_T(w/2)>1/2+B_*,
$$
where $F_T$ is the expected half absolute terminal bias after the four unstopped observations from signed bias $w/2$. This follows from [strict monotonicity](../opening/README.md). The only possible early stop before $b$ is unanimity of the first four voters. Their posterior magnitude is at least $U$, by monotonicity in the agreeing prior, so $b$ would copy even at $b=U$. Further votes have nonnegative gains. Thus the first case is excluded.

As in the [insertion proof](insertion.md), two or more weak voters before $z$ lose at least $(z-q-e)_+^2/(32z)$ by premature stopping relative to the unrestricted observations. If no weak voter opens, a lone weak voter before $z$ must copy. So do any weak voters inserted after $z$ and before $b$ by $\gamma_3>2L^4 e$, and those after $b$ by $m_4>e$. Their value cannot exceed $1/2+B_*$. Thus one weak voter must act first followed by $x,y,z$.

If an additional weak voter precedes $b$, all such extra votes before $b$ are deterministic copies by the three-step stability bound. Defer them to the end, keeping all other voters in order. This improves strictly. On $++-+$, the next weak voter decides the verdict while $b$ is still informative by $b-t>2L^4 e$. The [deferral lemma](../opening/README.md) preserves the old gains and recovers at least this positive one. This argument permits informative weak votes **after** $b$, even when a zero-mass branch at the unperturbed threshold becomes possible.

Therefore for each eligible $T$ compare the three orders beginning with $w,T$, for $w=a_1,a_2,a_3$, placing the remaining pair in descending order. The [suffix lemma](../suffix/README.md) preserves at least one maximizing completion of each prefix. Among maximizing prefixes also include the reversed pair exactly when its value ties. At most three tuples are eligible since $3456$ has $b>U$. This proves the second case.

## Exact implementation

[The selector](small_rule.py) returns all maximizing orders and their rational reliability, or no decision if the tests fail. It evaluates all 24 four-observation values to obtain the gap, independently of the rotation reduction. Two tests take $(x,y,z)=(106,118,125)/2629$ and $(59,64,81)/2871$ with $b=K(K(x/2,y),z)$ exactly and $(a_1,a_2,a_3)=(1,2,3)/10^{12}$. Their unique winners are $2456310$ and $2356410$ respectively. The additional six examples and both threshold cases are checked against all 5,040 orders.
