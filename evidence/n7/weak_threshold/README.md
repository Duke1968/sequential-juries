# Eight suffice near every fixed top quadruple

The [uniform extension](uniform.md) also handles moving top abilities on compact subsets of the strict interior. The [separation theorem](separation.md) now rules out the nonunanimous equality for a maximizing four-list. The direct exchange below remains valid independently.

**Theorem.** Fix $0<a_4<a_5<a_6<a_7<1$. For some $\epsilon>0$ depending on these four, a member of the [eight](../README.md) maximizes reliability whenever $0<a_1<a_2<a_3<\epsilon$. The weak gaps can shrink arbitrarily fast. If $a_7/a_6<13/8$, six representatives suffice here:
$$
3456210,\ 3465210,\ 3564210,\ 4563210,\ 2356410,\ 2456310.
$$

**Reduction.** The [four-order theorem](../four_close/README.md) handles $a_7/a_6\ge13/8$. Otherwise use the [boundary theorem](../weak_search/boundary.md). Either the top four act first (the first four representatives), or a weak opener precedes a maximizing four-list $T=(x,y,z,b)$ with
$$
 x<y<z,\quad b\le U=K(K(x/2,y),z),\qquad K(v,h)=\frac{h+v}{2+v(h-v)}.
$$

Exclude $T=3465$ by the closed [five-voter certificate](../five_last/last.md) with auxiliary first ability zero. Equivalently let the opener tend to zero, a fair public coin. The disputed $23465$ tends to the unrestricted four-value for $3465$, since stopping after four unanimous ballots loses zero at $b\le U$. The three competing limits are bounded by the unrestricted values for $3456,3564,4563$. Strictness at zero matters. The [checker](../five_last/last.cpp) includes the face $x_{\rm aux}=0$. Each covering box certifies a strictly positive score gap or a strictly positive gap divided by $(a_6-a_5)/a_7$, fixed and positive here. Thus the zero limit preserves strict separation. Only $3564,4563$ remain.

Write $e=a_3$ and $r=K(-x/2,y)$. The [insertion lemma](../weak_search/insertion.md) gives $b>K(-r,z)$, excluding both dissent thresholds. For $b<U$ the only possible exact threshold is therefore $b=K(r,z)$. The [nonunanimous exchange](nonunanimous.md) then favors opening with $e$. Otherwise [stability](../weak_search/insertion.md) ensures the last two always copy for sufficiently small $e$, so the [strict observation inequality](../opening/README.md) favors the same opener. The case $b=U$ follows below.

## Exact threshold $b=U$

Use physical abilities. Write $w$ for a weak opener. Put $M(w)$ equal to the expected squared bias after $w,x,y,z$. Then
$$
 M'(w)\ge(1/16-o(1))w .
$$
Indeed let $F(v)$ be the expected squared bias after $y,z$ from prior bias $v$. It is [even convex](../opening/README.md). Its derivative at $v=x/2$ is at least $v/2$. To see this, the [one-vote second moment](../moment/README.md) as a function of squared bias has increasing slope at least $1/2$. For $y$ let $u,l$ denote higher and lower output squares and $p$ the higher probability. As $s=v^2$ increases locally, $p',u'\ge0$, $l'\le0$. For the moment function $h$ of $z$,
$$
 \frac{d F(\sqrt{s})}{ds}
 =p'[h(u)-h(l)]+ph'(u)u'+(1-p)h'(l)l'
 \ge h'(l)[pu+(1-p)l]'\ge1/4 .
$$
Apply the tangent of $F$ at $x/2$ after $x$. Mean magnitude there is $x/2+w^2/(8x)$, giving $M(w)-M(0)\ge w^2/32$. The first three strong votes are active near zero, so $M$ is even analytic and the derivative bound follows.

Let $m_\pm$ be the magnitude after three unanimous strong votes with or against $w$, with probabilities $\pi_\pm$. They satisfy
$$
 m_\pm=b\pm Lw+O(w^2),\qquad \pi_\pm=\pi+O(w),\quad \pi\le1/2,\quad 0<L\le1/8.
$$
Indeed the first two successive derivatives of $K$ in the prior are at most $1/2$ at priors $0,x/2$, the third at most one, with initial factor $1/2$. All nonunanimous strong paths have limiting magnitude strictly below $b$.

Let $H$ be correctness through vote five using the posterior favorite when live. Only $m_+$ stops after four. Applying the active fifth-vote formula with its correction there yields
$$
 H=\frac12+\frac{b^2+M}{4b}-\pi_+\frac{(m_+-b)^2}{4b},
 \qquad H'\ge(1/64-\pi L^2/2-o(1))w/b .
$$

Only $m_-$ followed by dissent can leave a live bias tending to zero. The tally becomes 3–2 with the trailer favored. The path mass and resulting magnitude are
$$
 R=\pi_-\frac{(b-m_-)[2-m_-(b+m_-)]}{4b},\qquad
 v=\frac{b-m_-}{2-m_-(b+m_-)} .
$$
Consequently $R'>0$ near zero, $R\le(1/32+o(1))w/b$ and $Rv'=(\pi L^2/4+o(1))w/b$.

For sorted remaining abilities $p\ge q$, correctness equals $H+RG$, where the [pair gain](../core/order.md) vanishes for $v\ge p$ and otherwise equals
$$
 G(v;p,q)=g(p,v)+P(v,p)g(q,K(v,p)),\quad
 g(h,v)=\frac{(h-v)_+^2}{4h},\quad P(v,p)=\frac{(p+v)[2+v(p-v)]}{4p}.
$$
On each piece $G_v\ge-1$ and $G_p,G_q\le1/4$. Indeed $g_v\ge-1/2$, $g_h\le1/4$, $0<K_v\le1$, $K_p>0$, $P_v\ge0$ and $P_p\le0$. Continuity permits integration through switches.

Holding the suffix fixed thus gives
$$
 \partial_w(H+RG)\ge(1/64-3\pi L^2/4-o(1))w/b
 \ge(5/512-o(1))w/b .
$$
At an opener $w<e$, replace $e$ in the sorted suffix by $w$ and sort again. The coordinate decreases sum to $e-w$, costing at most $R(w)(e-w)/4$. Then raise the opener to $e$. Net improvement is at least
$$
 \frac{e-w}{1024b}\big[5(e+w)-8w-o(e)\big]>0 .
$$
All error bounds depend only on $T$ and hold uniformly for suffixes up to $e$. This proves the claim, including tied four-list maxima by finiteness.

**Audit.** The local exchanges are analytical. The global reduction uses earlier computer-assisted theorems. The smallness bound is existential. Run `python3 -B n7/weak_threshold/check.py` for [348 exact exchanges and 13 full scans](check.py) and `python3 -B n7/weak_threshold/nonunanimous.py` for [160 further exchanges](nonunanimous.py).
