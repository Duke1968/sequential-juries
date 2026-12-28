# Weak openers near a fixed interior top quadruple

The two local exchanges in [weak_threshold](../weak_threshold/README.md) and [nonunanimous](../weak_threshold/nonunanimous.md) are valid even when the bottom three gaps vanish arbitrarily fast. This gives existence of a smallness radius, with no numerical radius asserted. The matching [curvature](../weak_threshold/curvature.md) and [moving expansion](../weak_threshold/expansion.md) also hold at the clipping seams.

## Dependency boundary

Use the [four-order theorem](ratio_assembly.md) at $8a_7\ge13a_6$. Otherwise the [fixed-top boundary theorem](../weak_search/boundary.md) and the four-list ranking give either four strong ballots followed by copiers, or a weak opener followed by one of the optimal four-lists $T=(x,y,z,b)$, $x<y<z$ and $b\le U=K(K(x/2,y),z)$. In the first case descending weak suffixes give 3456210, 3465210, 3564210, 4563210. In the second the last pair can be sorted. All abilities below are physical.

To exclude $T=3465$ one needs the **closed** zero-opener face of [five_last](five_end.md#eliminating-23465). [last.cpp](../five_last/last.cpp) lines 107–130 start the auxiliary voter at the full interval from zero and include $a_6/a_7=8/13$. The clamps preserve equality. The tests require strict scalar separation or a strictly positive secant with divisor $(a_6-a_5)/a_7>0$. An opener of ability tending to zero becomes a fair public coin. For 23465 its agreement with the unanimous strong triple could censor only a copy since $b\le U$, yielding the unrestricted four-value. The three rival limits are bounded above by the unrestricted four-values for 3456, 3564, 4563 respectively. Thus 3465 cannot maximize the four-value here. A theorem merely strict at positive auxiliary abilities would not justify that step. The full five_last replay remains a separate certificate dependency.

Set $r=K(-x/2,y)$ and $q_0=K(x/2,y)$. The [insertion lemma](../weak_search/insertion.md) at lines 24–52 is a strict four-observation comparison for any such triple. It gives $b>K(-r,z)$ even when four-lists tie. Only this lemma and the positive-margin stability of the tree are needed here, not uniqueness of the maximizing list in the separate insertion theorem. Since $0<r<q_0$, the two dissent magnitudes after $z$ are below $b$. The only possible equalities are $b=U$ and $b=K(r,z)$. With no equality, the strong tree has finitely many strictly positive reached magnitudes and strict distances to copying switches. Continuity gives a common neighborhood where the suffix copies. Stopping on agreement then suppresses only a copy, so the [strict observation lemma](observation7.md) favors the largest weak opener. The remaining cases below yield the same choice. For $T=3564,4563$ these representatives are 2356410, 2456310. Taking the minimum radius over finitely many maximizing lists is legitimate.

## Conditional formulas and fixed thresholds

Write $K(v,h)=(h+v)/(2+v(h-v))$, $P(v,h)=(h+v)(2+v(h-v))/(4h)$ on active votes, $g(h,v)=(h-v)_+^2/(4h)$ on nonnegative magnitudes. Condition on a positive first vote of ability $w$, retaining its reflected mass. Through $x,y,z$ every path is active in a neighborhood of $w=0$. The $x,y,z$ prior magnitudes at zero are $0,x/2$ and either $q_0$ or $r$.

**Unanimous threshold.** For $b=U$, write $F(v)$ for expected squared bias after $y,z$ from $v$. On $s=v^2$ near $x^2/4$, the high endpoint square and its probability increase and the lower square decreases. In differentiating the expectation of the [one-step moment](moment.md) of $z$, lower-bound the secant and high-end slope by the lower-end slope, keeping the negative lower-end derivative with its actual slope. This gives the derivative in $s$ at least the product of the two lower slope bounds $1/2$, hence $F'(x/2)\ge x/4$. Tangency of the even convex $F$ and the mean magnitude $x/2+w^2/(8x)$ after $x$ imply $M(w)-M(0)\ge w^2/32$. Even analyticity implies $M'(w)\ge(1/16-o(1))w$.

Only the agreeing unanimous history stops before $b$. Its magnitude $m_+=b+Lw+O(w^2)$, and the opposing unanimous magnitude $m_-=b-Lw+O(w^2)$. Both masses are $\pi+O(w)$, $\pi\le1/2$. Here $0<L\le1/8$ by the posterior derivative bounds below. Through five,
$$H=\frac12+\frac{b^2+M(w)-\pi_+(m_+-b)^2}{4b}.$$
Therefore $H'\ge(1/64-\pi L^2/2-o(1))w/b$. Only the opposing unanimous history followed by dissent can reach a live vanishing magnitude. Its signs are $+---+$, favoring the trailer.

**Nonunanimous threshold.** For $b=K(r,z)$ the two limiting equalities are $++--$ and $+-++$ including the opener. On the first the prior for $b$ has magnitude $K(K(-K(w/2,x),y),z)=b-Lw+O(w^2)$ with $0<L\le1/16$. The other magnitude uses $-w$, so $b$ copies. The emerging history $++--+$ favors the leader. The first four positive votes suppress only a copy.

For a convex increasing differentiable function $f$ of magnitude, let $T_h f$ average after ability $h$. At $0<v\le h/2$ write $s=K(v,h)$, $l=K(-v,h)$, $P=P(v,h)$ and $\alpha=f'(h/2)\ge\beta=f'(l)\ge0$. Bound $f(s)-f(l)$ from below using slopes $\alpha,\beta$ on the corresponding subintervals and $f'(s)$ from below by $\alpha$. Then
$$(T_h f)'(v)\ge\beta v/h+(\alpha-\beta)[P(s-h/2)]'\ge3\alpha v/(4h)$$
because the latter derivative is $[h(2-h^2)+4v+3hv^2]/(8h)$ and $2v\le h$. For $f=T_b(|\cdot|/2)$ one has $f'(z/2)=z/(4b)$ since $b>z/2$. Two applications give $(T_yT_z f)'(x/2)\ge9x/(256b)$. Tangency after $x$ gives $H(w)-H(0)\ge9w^2/(2048b)$. The copy threshold for $f$ is a continuously differentiable join, and each finite branch admits a one-sided analytic expansion near zero. Hence $H'\ge(9/1024-o(1))w/b$.

**Cost of changing the last pair.** In either case let $m=b-Lw+O(w^2)$ be the approaching input, $\pi(w)$ its mass and $D=2(1-b^2)>0$. The path mass $R=\pi(w)P(-m,b)$ and magnitude $v=K(-m,b)$ satisfy
$$R'=\pi(0)LD/(4b)+O(w)>0,\qquad Rv'=(\pi(0)L^2/4+o(1))w/b.$$
Thus $R\le(1/32+o(1))w/b$ in the first case and $(1/64+o(1))w/b$ in the second.

For a decreasing pair $p\ge q$, only sixth confirmation in the first case or sixth dissent in the second can reach seven. Its conditional gain when $v<p$ is $G=g(p,v)+P(\pm v,p)g(q,K(\pm v,p))$, zero for $v\ge p$. For confirmation, $0<K_v\le1$, $K_p>0$, $P_v\ge0$, $P_p\le0$ and $-1/2\le g_v\le0$, $0\le g_p\le1/4$. Thus $G_v\ge-1$ and each ability derivative is at most $1/4$. For dissent the inner magnitude decreases with $v$, favorable for the lower derivative. Use $|\partial_vP(-v,p)|\le3/(4p)$, $|\partial_p P(-v,p)|\le1/(2p)$ and $g(q,\cdot)\le p/4$ to obtain $G_v\ge-1$, $G_p\le3/8$, $G_q\le1/4$. At $v=p$ the confirmation leaves no seventh gain and the dissent has zero probability. These bounds survive arbitrarily small $q$.

Consequently $\partial_w(H+RG)$ at fixed pair is at least $(5/512-o(1))w/b$ or $(17/2048-o(1))w/b$ respectively. Replacing the largest weak voter $e$ in the pair by $w<e$ and sorting decreases the two coordinates by a total $e-w$. At fixed opener the costs are at most $R(w)(e-w)/4$ or $3R(w)(e-w)/8$. Integrating in the opener from $w$ to $e$ now gives lower gaps
$$\frac{e-w}{1024b}[5e-3w-o(e)],\qquad
\frac{e-w}{4096b}[17e-7w-o(e)].$$
Both are strict. The errors are uniform since the Taylor coefficients concern only the fixed strong paths and the suffix derivative bounds have no inverse weak-ability factor left.


## Sharpening for moving thresholds

For the [curvature lemma](../weak_threshold/curvature.md), $K_v=[2+2v^2-(h-v)^2]/[2+v(h-v)]^2\le1/2$ at $|v|\le h/2$. For $q_0\le3z/4$, the bound $(2+2q_0^2)/(2+q_0^2/3)^2$ increases up to $q_0^2=9/16$ and there is below $2/3$. With the initial factor $1/2$ this gives $L\le1/12$ on the unanimous path. Also $P(x/2,y)\le27/32$ so $\pi\le27/64$.

Let $\beta=3/4-z^2/4+z^4/16$. If $f(v)-a v^2$ is even convex, averaging it preserves even convexity, by adding a strictly increasing quadratic and taking a limit if necessary. The one-step moment less $\beta v^2$ is even convex for abilities no larger than $z$, including at copying. Thus after $x,y,z$ the quadratic lower coefficient is at least $\beta^3$, applied at $w/2$. For $\alpha=M''(0)/(2\pi)$ and $A=\sqrt\alpha$ this gives $A^2\ge16\beta^3/27$. When $z\le3/4$ use $A\ge3/8,D\le2$. Otherwise $A\ge8/25,D\le55/32$ by $b\ge z/2$. The slack
$$A^2-L^2-DL/4-(D/8-L/2)_+ A$$
increases in $A$, decreases in $D$ and is concave in $L$. Its values at the adverse endpoints and $L=0,1/12$ are $3/64,1/72$ and $673/20000,12187/2880000$. All are strictly positive.

In the [moving expansion](../weak_threshold/expansion.md), the top tuple converges to a strict interior limit with $b=U$. The weak input is $ue$, $0\le u\le1$, and $(b-U)/e\to\delta$. Local active denominators and $D$ are bounded away from zero. Finitely many analytic paths have Taylor errors uniform in $u$, including one derivative. Evenness removes the linear term of $M$. All nonunanimous strong paths are uniformly separated from the fifth threshold. The plus path always stops, even when $m_+<b$. Only the excess on the minus path is clipped. With the current centering of [uniform](../weak_threshold/uniform.md), scaling by $4b/(\pi e^2)$ yields
$$\alpha u^2-(\delta-Lu)^2-(-\delta-Lu)_+^2+o(1).$$
Its derivative error is uniform by continuous differentiability of the squared positive part.

The emerging mass satisfies $R=\pi e[D(\delta+Lu)_++o(1)]/(4b)$, with $R$ nondecreasing for all large indices. On activity the leading derivative of $b-m_-$ is $e(L+o(1))$, while the changes of the other factors contribute $O(e^2)$. There $v'=e(L/D+o(1))$. With $G_v\ge-1$ the scaled derivative loss is at most $L(\delta+Lu)_++o(1)$. On inactive pieces $R=0$. Thus for $\delta<0$ the combined derivative is bounded below by $(2\alpha-4L^2)u+o(1)$, with additional $L(\delta+Lu)$ when $\delta+Lu>0$. For $\delta\ge0$ the lower bound is $(2\alpha-3L^2)u+L\delta+o(1)$. Integrating from $s$ to one retains the factor $1-s$ in all errors. The fixed-opener cost for replacing the last pair is at most $(1-s)[D(\delta+L\sigma)_+/4+o(1)]$ in these units. The limiting pair function follows by $P(ev,e)\to(1+v)/2$ and $K(ev,e)/e\to(1+v)/2$ on activity. At the endpoint $\eta=0$, $g(\eta,\cdot)\le\eta/4$ gives continuity. See [weak_uniform](weak_uniform.md) for the separate sequence and final comparison.

## Reproduction

    .venv/bin/python3 -B n7/audit/weak_local.py --global tmp/n7/independent_audit

[PASS] The checker matched 13 sources to the frozen initial archive and bound both fresh pyextra01 receipts by source, driver and log digest. It independently generated the exact profiles of [check.py](../weak_threshold/check.py) and [nonunanimous.py](../weak_threshold/nonunanimous.py), comparing posterior decompositions to [rational state integration](ratio_assembly.py). All 348 and 160 strict exchange checks passed, with 220 active and 20 copying sixth ballots in the latter test. The 160 additional moving examples include exact coincidence with either unanimous input. Across these there were 64 absent dissent paths, 94 active sixth votes and two sixth copies. The optional global pass checked 65,520 [state enclosures](state_enclosure.py), refining 50 overlapping scores exactly over the 13 published scans. These finite examples serve as diagnostics. The five_last certificate and the boundary and ratio theorems remain external inputs to the global reduction.
