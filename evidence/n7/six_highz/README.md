# A large third ability after the strongest voter

**Proposition.** Use six distinct abilities divided by their maximum $M$, quota four, $t=M^2$ and the [stopped score](../six_positions/bounds.md) $(\rho-1/2)/M$. Put $H>J>L$ for $w,c,d$ in decreasing order. Assume
$$
 z\ge 5/6,\qquad H\le 3/4.
$$
Then $(x,1,z,w,c,d)$ loses strictly to at least one of

* the increasing arrangement of $x,z,H$, followed by $1,J,L$,
* $345621$ in ranks $1$ through $6$.

The key comparison inserts $H$ into the opening triple. The tail inequalities use integer interval arithmetic.

## Through the strongest ballot in the new order

Write $r=\min(x,z)$, $b=\max(x,z)$, $a=\min(r,H)$, $q=\max(r,H)$ and $\lambda=(x-r)/(1-z)$. Thus the first alternative starts with $a,q,b,1$. Use
$$
 M_h(X)=X+\frac{(h^2-X)(1-tX)^2}{(2-tX)^2-t^2h^2X}
$$
for the posterior second moment after ability $h$ at squared input $X\le h^2$. The [moment lemma](../moment/README.md) gives convexity and monotonicity in $X$. Direct differentiation yields
$$
 m(h)=M_h'(0)=\frac34-\frac{th^2}4+\frac{t^2h^4}{16}.
$$
It decreases in $th^2$ on $[0,1]$.

All third ballots in the old order are active because their input magnitudes are at most $3/4$. Apply the [opening comparison](../six_front/active.md#through-three-observations), equation (1), in half-magnitude units. The score of $r,b,1$ through three exceeds the old score through three by at least
$$
 D=\frac{1-z}4\left[1-\frac{4+3x^2}{16z}-
  (1-\lambda)\frac{1+b}4-\lambda\frac{13}{32}\right].
$$
Indeed $M_1(x^2/4)\le(4+3x^2)/16$, the squared-ability divided difference is at most $1/4$ and $(x+z)M_b'(x^2/4)/4\le13/32$. Here $D>0$. For $x\le15/16$ the fraction involving $z$ is less than $1/2$, as it also is for $z\ge7/8$. Otherwise $\lambda\ge1/2$, so the two cost terms sum to at most $29/64$ and the fraction is at most $21/40$.

Let $Y$ denote the squared posterior magnitude after $a,q$. Then
$$
 \mathbb E Y=M_q(a^2/4)\ge(q^2+m(q)a^2)/4.
$$
Since $Y\le b^2$ and $q^2+a^2=r^2+H^2$, Jensen's inequality and the tangent lower bound for $M_b$ show that the additional score through $a,q,b,1$ over $r,b,1$ is
$$
 \frac{\mathbb E M_b(Y)-M_b(r^2/4)}4
 \ \ge\ \frac{m(b)}{16}\{H^2-(1-m(q))a^2\}=:I>0.
$$
In particular $I\ge m(b)m(q)H^2/16$.

If $H\le1/32$ the old tail always copies. Every magnitude after vote three is at least $(z-3/4)/2\ge1/24$. This settles that case analytically.

## Tail comparison

The [verifier](verify.cpp) imports the [stopped-score routines](../six_positions/bounds.cpp) and their monotone endpoints. Write $g_h(v)=(h-v)_+^2/(4h)$ at magnitude $v$, and after each vote let $m$ be the vote margin of the current posterior favorite. Confirmation adds one to $m$ and dissent sends $m$ to $1-m$.

* For the old score, `prev` permits all three remaining votes even after a tally stop. On each of the four confirmation or dissent paths after the first voter, multiply an upper path probability by an upper gain from the unstopped recursion. The latter uses lower incoming magnitude, lower $t$ and upper abilities. Take the maximum of the weighted sums over the six permutations of $H,J,L$. Permutations agreeing at an upper endpoint give the same bound. Denote this upper bound by $E$.
* For $a,q,b,1,J,L$, `tail` computes a lower bound $F$ on gains after four. At four equal votes the gain is zero. Otherwise if $p,v_+,v_-$ denote the confirmation probability and both possible posterior magnitudes at $J$, the gain is
$$
 g_J(v)+p\,{\bf1}_{m\ne2}g_L(v_+)
 +(1-p)\,{\bf1}_{m\ne-2}g_L(v_-).
$$
After a split in the first two, $m=2$ on fourth-vote confirmation and $0$ on dissent. After two agreements and a third-vote dissent, these margins are $0,2$. After three agreements the fourth ballot either stops or gives $m=-2$. On fourth-vote confirmations the verifier may discard nonnegative gains. Propagate each lower weighted average with the less favorable probability endpoint.
* Accept if $D+I+F>E$, including the shortcut $D+I>E$. In bounding $D$ from below, $\lambda\ge(x_{\min}-z_{\max})_+/(1-z_{\max})$, taking zero when $z_{\max}=1$. The cost at $\lambda=0$ is at least $13/32$, so using this lower endpoint for $\lambda$ is valid. Bound the bracket by zero from below if needed. For $I$ use the better of the two bounds above.
* On inconclusive boxes the verifier can instead bound $345621$ from below via the [full stopped-score procedure](../six_positions/bounds.md). The canonical fifth and sixth entries are $\min(J,\max(x,L))$ and $\min(x,L)$. For its first four entries replace $x$ by $\max(x,J)$ in the inserted arrangement. Compare this lower bound against all six **unstopped** upper scores for the old order, computed from upper abilities and lower $t$. Round the upper first ability's half upwards before evaluating both its contribution and the remaining gain, equivalent to increasing that first ability by at most one grid unit. Accept only strict dominance.

## Verification

Use outward rounding at denominator $2^{26}$ with signed overflow trapping. Start with $x,t\in[0,1]$, $z\in[5/6,1]$, $H$ in the two ranges below, $J,L$ between zero and the chart upper bound. Tighten by $H\ge J\ge L$. Inconclusive boxes split a longest side in coordinates $(x,z,t,H,J,L)$ with weights $(5,9,1,9,4,2)$ and a shared midpoint.

| Range of $H$ | Nonempty visits | Maximum depth | Accepted by direct comparison |
|---|---:|---:|---:|
| $[1/32,5/8]$ | 21,872,839 | 41 | 6,717 |
| $[5/8,3/4]$ | 35,771,915 | 42 | 95,657 |

Run `sh n7/six_highz/run.sh` from the project root. The two traversals are part of the proof. The [120 exact checks](check.py) use direct state likelihoods and separately evaluate the opening inequalities on rational profiles. They are diagnostics.
