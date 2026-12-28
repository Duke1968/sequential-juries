# The sharp fourth-ability condition below two

The [projection of the joint threshold](../positions/threshold.md#2-tie-threshold-and-second-ability) now gives this equivalence for every $C\ge13/8$.

**Theorem.** Fix $C=a_7/a_6\ge7/4$ and $Q=a_4/a_6$. Exactly the six completions of $3456$ maximize reliability for **every** admissible profile with these ratios if and only if
$$
 8C\ge 6+17Q.
$$
The [hand proof](fourth.md) covers $C\ge2$. The extension uses the [ordered opening theorem](../positions/openings.md) and 413 further rational boxes. For example the cutoff at $C=7/4$ is $Q=8/17$.

## 1. Sufficiency

Suppose $7/4\le C<2$ and the inequality holds. Normalize by $p=a_6$, set $t=p^2$ and $H=a_5/p$. An optimum begins $x,y,1,C$ with $x<y$. Use the [scaled score](../unit_below/README.md) $4C[(\rho-1/2)/p-C/4]$. Through $C$ this is the expected squared magnitude just before $C$. Let $F(Q,H,t)$ denote that moment for $Q,H,1$.

If $y=H$, the pre-$C$ magnitude is at most $3/4+Q/8$. Even after dissent the magnitude is at least $(C-3/4-Q/8)/2\ge Q$. The suffix copies. The [four-observation rank theorem](../opening/README.md) now forces $x=Q$. All six completions then tie.

Otherwise $x<y\le Q$, hence after $C$ the magnitude is at least
$$
 i=(C-1/2-3Q/8)/2\ge Q.
$$
If $H\le i$, the suffix copies, contradicting the same rank theorem. Take $H>i$. Observe all ballots even after stopping and use the final posterior favorite, giving an upper bound. In this experiment, move $H$ immediately after $C$. Any skipped voters copy before $H$, and observing them after $H$ cannot hurt. Raise the other two suffix abilities and both opening abilities to $Q$ by [observation monotonicity](../opening/README.md). This leaves the unrestricted sequence
$$
 Q,Q,1,C,H,Q,Q.
$$

## 2. Bounding the unrestricted sequence

At pre-$C$ magnitude $u$, the conditional score is
$$
 u^2+\sum_{v=\pm u} W(v,C)G(K(v,C)),\quad
 D=2+tv(C-v),\quad W=(C+v)D,\quad K=(C+v)/D ,
$$
counting both signs also at zero. Here $G$ is the increase in expected half magnitude from the last three observations. It is convex for nonnegative inputs, nonnegative and zero at and above one. Thus $G(k)/(1-k)$ is nonincreasing on $[0,1)$. Since $K$ increases in $C$ and, for $|v|\le1/2+3(10/17)/8<3/4$,
$$
 \partial_C[W(1-K)]=2(1-C-v+tCv)<0 ,
$$
each term decreases weakly in $C$. This argument holds after raising any of the four $Q$ entries to a common upper endpoint at most $10/17$.

## 3. Exact certificate

For $Q\in[q,r]$, $H\in[b,B]$, $t\in[s,T]$ set
$$
 c=\max(7/4,3/4+17q/8),\quad
 b\leftarrow\max(b,(1+7q)/8,5/8-3r/16),\qquad
 T\leftarrow\min(T,1/c^2).
$$
These follow from $H>i$ and the hypotheses. After discarding empty boxes compare

* the lower bound $F(q,b,T)$,
* the unrestricted value of $r,r,1,c,B,r,r$ at scale $s$.

The [scale comparison](../early_two/README.md) applies to both functionals. In the upper bound first raise abilities and lower scale at the original $C$, then lower $C$ by §2. In the lower bound the first three abilities alone matter. At each observation use both posterior children with their exact masses, copying at equality. For the unrestricted tail add $(w-k)_+^2/(4w)$ at each voter of ability $w$ facing magnitude $k$.

The [verifier](fourth_below.py) starts at $[0,10/17]\times[0,1]\times[0,16/49]$, bisects by largest width weighted by $(2,1,1)$, and demands strict separation. It accepts 413 nonempty boxes at maximum depth 15. This proves the exclusion. Taking opposite scale extremes globally would fail, as seen at $Q=5873/10000$, $H=9999/10000$, $C=3/4+17Q/8$ where the resulting lower minus upper bound is less than $-3/1000$.

## 4. Necessity

For $8C<6+17Q$, let $p\downarrow0$, $H\uparrow1$ and all three smaller normalized abilities approach $Q$ from below in strict order. The bias after $+++-$ under $3456$ tends to $(C-3/4-Q/8)/2<Q$. After a fifth-position confirmation by the weakest voter it still lies strictly below $Q$. The [strict last-pair comparison](../suffix/README.md) gives $\rho(3456021)>\rho(3456012)$ at nearby admissible profiles, precluding the claimed uniform tie. The [separate audit](fourth_scan.py) tests 40 full scans and 15 strict comparisons.
