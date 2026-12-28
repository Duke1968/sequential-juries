# Excluding the strongest voter from the first two positions

**Theorem.** If $a_7\ge4a_6/3$, every fixed order putting $a_7$ first or second is strictly worse than ADO, whose zero-based ranks are $3456210$. This excludes 1,440 orders. The proof uses a seven-variable integer interval certificate for $4/3\le a_7/a_6\le2$. The [analytical comparison](../late/early.md) covers the rest.

Put $p=a_6$, $t=p^2$, $C=a_7/p$, and divide all abilities and posterior biases by $p$. The weak abilities in decreasing order are $1,q,r,s,d,e$. Thus $tC^2<1$. The comparator is $(r,q,1,C,s,d,e)$. Use the scaled score
$$
 W=4C[(\rho-1/2)/p-C/4].
$$
By the [gain identity](../opening/README.md), through the vote of $C$ this equals the expected square of its incoming normalized bias. After that vote each live observation of ability $w$ adds $4C$ times the conditional gain $g(w,v)=(w-v)_+^2/(4w)$ at magnitude $v$. We write
$$
 D_t(v,w)=2+tv(w-v),\quad
 K_t(v,w)=(w+v)/D_t(v,w),\quad
 P_t(v,w)=(w+v)D_t(v,w)/(4w).
$$
At $0\le v<w$, use arguments $v,-v$ for the magnitude and probability of confirmation and dissent. At $v\ge w$ the voter copies, preserving the magnitude.

## 1. An upper bound that retains the unanimous decision

For a list $T$ let $G_t(v,T)$ denote its expected gain if every listed vote is observed, ignoring any majority and choosing the final posterior favorite. Thus $v/2+G_t(v,T)$ is the expected final half magnitude. Set $G_t(v,\varnothing)=0$. For $v<w$,
$$
 G_t(v,wT)=g(w,v)+\sum_{j=\pm1}P_t(jv,w)G_t(K_t(jv,w),T).
$$
On copying skip $w$. A zero ability may be omitted, including at zero prior.

By the [observation lemma](../opening/README.md), the expected final half magnitude is even convex in the prior and nondecreasing in each ability. It decreases weakly in $t$ with normalized inputs fixed. Indeed at each active vote the two possible magnitudes move inward as $t$ increases, with mean $(w^2+v^2)/(2w)$ unchanged. Apply the chord inequality to the convex continuation and iterate backwards. These arguments include $t=0$ by continuity. They apply equally with final squared magnitude as payoff. Consequently $G_t$ is convex on $v\ge0$, nonnegative and zero above the largest remaining ability, hence nonincreasing. When all abilities of $T$ are at most one,
$$
 zG_t(z,T)\le H(v)vG_t(v,T)\quad (z\ge v>0),\qquad
 H(v)=
 \begin{cases}
 1/[4v(1-v)]&v<1/2,\\
 1&v\ge1/2 .
 \end{cases} \tag{1}
$$
For $v\le z<1$ use $G_t(z,T)\le (1-z)G_t(v,T)/(1-v)$ and maximize $z(1-z)$ on $[v,1]$.

Consider a rival with $C$ first or second, with incoming magnitude zero or half the opener's ability. Write $U$ for its score if all votes are observed. The actual score is at most
$$
 U-4C\Pr(\mathcal A)G_t(v_4,T_4), \tag{2}
$$
where $\mathcal A$ is unanimity through vote four, $v_4$ its magnitude and $T_4$ the three remaining voters. Indeed the election ends there. All other omitted gains are nonnegative. The unanimity term matters. Some rivals in the [exact diagnostics](check.py) have $U$ strictly larger than the actual ADO score.

## 2. Enclosing the rival

Use subscripts $L,H$ for lower and upper box endpoints. Fix the rank of the opener if $C$ acts second. Bound $U$ above by using every weak ability at its upper endpoint, and $t=t_L$. For the opener round half the upper ability upwards to $v$, equivalent to slightly raising that ability, still at most one. Use $v=0$ if $C$ acts first. Keep $C$ unchanged initially. The unstopped score is
$$
 v^2+\sum_{j=\pm1} k_jD_{t_L}(jv,C)^2G_{t_L}(k_j,T),\qquad k_j=K_{t_L}(jv,C),
$$
where $T$ is the list after $C$. This uses $4CP_{t_L}(jv,C)=k_jD_{t_L}(jv,C)^2$ and includes both reflections if $v=0$.

Let $k,h$ be lower roundings of $K_{t_L}(-v,C_L),K_{t_L}(v,C_L)$. Both update magnitudes increase with $C$. Also $h\ge1/2$. Apply (1) first at the exact endpoint updates, then round the gains upwards using $k,h$. Since $H$ is nonincreasing, we obtain
$$
 U\le v^2+
 (C_L-v)D_{t_L}(-v,C_L)H(k)G_{t_L}(k,T)
 +\frac{(C_L+v)D_{t_L}(v,C_H)^2}{D_{t_L}(v,C_L)}G_{t_L}(h,T). \tag{3}
$$
Here the dissent denominator decreases in $C$ and the confirmation denominator increases. If $k$ reaches the largest upper tail ability the bound is $v^2\le1/4$, strictly below the ADO moment because $q,r>0$.

For the subtracted term of (2) start with weight $4C_L$ and magnitude interval $[C_L/2,C_H/2]$ if $C$ acts first. Otherwise let $x$ be half the lower opener ability rounded down. On unanimity use the lower weight and magnitude interval
$$
 (C_L+x)[2+t_Lx(C_L-v)],\qquad
 [K_{t_H}(x,C_L),K_{t_L}(v,C_H)].
$$
Given the current interval $[l,h]$ on this path, the next confirmation has probability at least $P_{t_L}(l,1)$. Multiply the lower weight by this probability. Replace $h$ by $K_{t_L}(h,1)$, and if $l<e_L$ replace $l$ by $K_{t_H}(l,e_L)$. These follow by monotonicity since all available abilities are between $e_L$ and one. At any step with $h\ge s_L$ one may use zero for the correction and stop its calculation. After four votes multiply the accumulated weight by
$$
 \min_{T'\in\operatorname{Perm}(s_L,d_L,e_L)}G_{t_H}(h,T').
$$
This is valid since the remaining three abilities in sorted order dominate the three smallest weak abilities coordinatewise.

## 3. Lower bound for ADO

For the moment use the exact expectation after $(r_L,q_L,1)$ at $t_H$, by §1. After the first two votes average the [one-vote moment](../moment/README.md)
$$
 H_1(z)=z+\frac{(1-z)(1-t_Hz)^2}{(2-t_Hz)^2-t_H^2z}
$$
at the squared update magnitudes $z$. If $q_L=0$ use $1/4$. For positive $q_L$ the larger magnitude follows agreement, so a lower agreement probability suffices since $H_1$ is increasing.

For suffix gains enumerate both directions on each of ballots two through four. Use $+$ for confirmation and $-$ for dissent, with $i,j$ the signs on two and three. Each branch has weight given by the product of its three probabilities times $4C$. Accumulate $g(s,v)$ and continue only on live signs according to the table. The notation $\pm$ permits both signs.

| $i$ | $j$ | vote four | live signs of vote five | sign of vote six permitting seven |
|---|---|---|---|---|
| $+$ | $+$ | $+$ | election over before five | none |
| $+$ | $+$ | $-$ | $+$ | $+$ |
| $+$ | $-$ | $+$ | $\pm$ | $-$ |
| $+$ | $-$ | $-$ | $-$ | $+$ |
| $-$ | either | $+$ | $-$ | $+$ |
| $-$ | either | $-$ | $\pm$ | $-$ |

Indeed at a tie the fifth ballot creates a favored leader. From 3–1 only a ballot for the trailer keeps the election live, leaving that side favored. Weight the gains $g(d,\cdot),g(e,\cdot)$ by the corresponding live probabilities. Use zero for all remaining gains if activity of the next vote is uncertain.

## 4. Certificate

Run `sh n7/early_two/run.sh`. The [integer verifier](verify.cpp) rounds outward to multiples of $2^{-26}$ with signed overflow traps. The check uses 726,443 accepted boxes of maximum depth 48.

* Treat $C$ first and each of six opener ranks separately. Start with $(q,r,s,C,t,d,e)$ in $[0,1]^3\times[4/3,2]\times[0,4/7]\times[0,1]^2$, rounding outwards. Propagate the weak rank order and $t_H\le1/C_L^2$ with upper rounding. Discard empty intersections.
* Use the [monotone endpoint rules](../third/README.md) for active updates. The confirmation magnitude increases in prior and ability and decreases in $t$. Dissent magnitude decreases in prior and increases in ability and $t$. Confirmation probability increases in prior and $t$ and decreases in ability. For the strong voter first move the prior endpoint at the actual $C,t$, then the ability, then $t$. This avoids using prior monotonicity outside $tC^2\le1$. The enlarged denominators remain positive. Bound $(C\pm u)D_t(\pm u,C)$ directly by interval arithmetic. In $G_t$ round each child magnitude down for upper gains and up for lower gains. Use the probability endpoint favoring the required extremum of the two computed continuation bounds.
* For (3), begin with all tail abilities raised to the largest upper endpoint. Then retain the two largest and raise all others to the second largest, and so on through the actual endpoint list. At each stage check every distinct permutation of the raised list, consistently across both signs. Passing any stage suffices by §1. Require the upper bound in (2) strictly below the lower ADO bound. Otherwise bisect the widest coordinate weighted by $(8,6,5,7,6,3,2)$ at the integer midpoint, including both closed halves. Unresolved boxes halt with an error.
* [Independent diagnostics](check.py) compare 1,440 rivals per profile on 15 rational profiles, including copying equalities. For each of the seven position cases they also evaluate the best rival from the scan, the score allowing only unanimous stops at four, and the unstopped score. These diagnostics are separate from the proof.
