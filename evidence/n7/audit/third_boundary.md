# Strict third-place boundary

[positions/boundary](../positions/boundary.md) is correct, including its explicit six-way tie. The following proof uses the model and [observation convexity](observation7.md) only. In particular, the local gradient comparison below replaces fourRotation and the strict branch of [the deletion argument](../four_rotation/tails.md) avoids any appeal to the full small-tail or position theorem. The direct diagnostic is positions/boundary.

### Scale and sign

Put $p=a_6,t=p^2,C=a_7/p$. With normalized abilities and bias let $H_B(s)$ denote the expected squared posterior from squared input $s\le B$ at squared ability $B$. Multiplying and summing the two signed branch probabilities and squared outputs gives
$$
 H_B(s)=s+\frac{(B-s)(1-ts)^2}{4(1-ts)-t^2s(B-s)} .
$$
The first two units give magnitudes $u=6/(8+t)$ and $m=2/(8-3t)$ with masses $P=3(8+t)/32$ and $1-P$. Confirmation on the third vote at $C$ gives the largest magnitude. It reaches one exactly at $c(t)=(2-u-tu^2)/(1-tu)$. At equality the fourth unit has zero gain on that path. Hence, in units of $4/p$ times the advantage, the third-minus-fourth comparison for $C\le c(t)$ is
$$
 \Delta=1+M(C)-C-M(1)/C,\qquad M(b)=P H_{b^2}(u^2)+(1-P)H_{b^2}(m^2).
$$
At scale zero $\Delta=(C-1)[16(C-3/2)^2+1]/(64C)>0$ for $1<C\le5/4$.

On $[0,.07]$ the rational $c$ increases from $5/4$ to below $1.29$ with $0<c'<.6$. The hand sign calculation holds. Substitution gives $H_B=B/4+3s/4-tL$ as stated. For $s=u^2,m^2,1/4$, direct differentiation gives $s\le.57, |s'|\le.15, |s'|/s\le1, |P_i'|/P_i<.4$. Thus $w=B-s<1.67$, $|w'|\le2(1.29)(.6)+.15<1.7$. The product rule yields $Z>3.98$, $|Z'|<.3$, hence $w^2/Z<.71$ and absolute derivative below 1.6. The two subtractions increase strictly by the manuscript's inequalities, and $\partial_C\Delta(0,C)$ starts negative and decreases since $1/2-37/(32C^3)<0$.

As an independent algebra check, write the reduced $\Delta(t,c(t))=N/D$ with $D(0)>0$ and $E=ND'-N'D$. For $R(f)=\sum_{j>0}|f_j|(.07)^j$, direct exact expansion gives
$$
 (\deg D,\deg N,\deg E)=(22,23,44),\qquad
 2R(D)<D(0),\qquad 10R(E)<7E(0).
$$
Thus $\Delta$ along the curve has derivative $-E/D^2<0$. Both this expansion and independent likelihood integration bracket its unique zero $t_*$ between $69105354870512716007925/10^{24}$ and the next such rational. Mapping both endpoints gives
$$
 1.2842033101993801824374<C_0=c(t_*)<1.2842033101993801824375 .
$$
For $1<C<5/4$ choose $t>0$ small, otherwise for $5/4\le C<C_0$ choose $t$ just above $c^{-1}(C)$. This includes the inverse endpoint zero. In either case $C<c(t)$, $\Delta>0$, $tC^2<.07(1.29)^2<1$. No assertion is needed at $C_0$ itself.

### Excluding first and second without rotation

At $(1,1,1,C)$ all four ballots are active in every order at the chosen scale. If $C$ is first or second, the second posterior is at most $(1+C/2)/2$ or $(C+1/2)/2$, both below one. All later unit observations remain active. For third the strict $C<c(t)$ suffices. Hold $t$ fixed and vary $B=C^2$ from one up to its chosen value. For first, second and third placement the through-four values are $1+$ the expected squared posterior after three and agree at $B=1$.

For $s\in[0,1]$ and $1\le B\le1.29^2$, differentiation gives
$$
 .93/4\le\partial_B H_B(s)=\frac{4(1-ts)^3}{[4(1-ts)-t^2s(B-s)]^2}<.26,\qquad
 .7<H_1'(s)<.8 .
$$
For the last bound set $A=ts,k=t(1-s)/(1-A)$, both at most .07. The slope equals $1-(1-A)(1+k)/(4-kA)+k(1-A)(k-A)/(4-kA)^2$.

* Third has derivative at least $.93/4$. For second placement condition on the opening posterior $v=1/2$. Let $U,m$ denote confirmation and dissent magnitudes at $y=\sqrt B$, and $\pi$ the confirmation probability. Both outputs increase with $B$. The only negative coefficient in differentiating the mean square is $\pi_B(U^2-m^2)$, of magnitude at most $v(yv)/(4y^3)\le1/16$. Replacing the square by $H_1$ of that square therefore gives upper derivative $.8(.26)+.1/16<.93/4$.
* For first placement $v=\sqrt B/2$ before a unit ballot. Now $\pi,U$ increase and $m$ decreases, with $|m_v|\le1$ by the posterior formula. Since $m\le1/2$ and $v_B\le1/4$, the only negative coefficient has magnitude at most $1/4$. The upper derivative is $.8^2/4+.1/4<.93/4$.

Both estimates use the secant slope of $H_1$ for the probability term. Integration proves strict preference for third over either, and $\Delta>0$ excludes fourth. By continuity all 24 orders retain strict separation across these position groups after a sufficiently small strict perturbation of the first two units downward. The fourth ability of every maximizing tuple still strictly exceeds every preceding posterior magnitude. This also allows the correlated perturbation $(2h-1,h,1,C)$ as $h\uparrow1$.

### Transfer and explicit family

Delete the three weak votes in the unrestricted experiment. Each deletion costs at most $a_i/4$ by the half-Lipschitz continuation and posterior martingale, so set $\eta=\sum_{i=1}^3 a_i/4$. Choose $\eta$ below the gap to all nonmaximizing quadruples. For **each** maximizing tuple $T$ let $b$ be its fourth physical ability, $U$ the unanimous magnitude before $b$, and $m$ the minimum magnitude after $T$. All satisfy $b>U,m>0$. Require $e=a_3<m$ and $\eta<(b-U-e)^2/(32b)$ with $b-U>e$ for all such $T$. If a weak voter precedes $b$, unanimity through four, of probability at least $1/8$, suppresses $b$. In the unrestricted continuation the prior before $b$ is at most $U+e$. Indeed a weak ballot raises magnitude at most to $\max(v,e)$ and each confirming strong update is nondecreasing and 1-Lipschitz on nonnegative inputs, including copying. Dissent gives no larger magnitude. Thus the omitted gain alone beats $\eta$. The remaining maximizers start with a maximizing tuple and have all six copying suffixes. This rules out every off-position tie.

[PASS] `.venv/bin/python3 -B n7/audit/third_boundary.py tmp/n7/independent_audit` verified six source matches and the pyextra01 receipt. For the displayed decimal family independent two-state integration checks all 24 strong tuples, the claimed gap, unanimous slack and minimum terminal magnitude, and the strict transfer inequalities for every $e\le10^{-52}$. On the example weak triple the [state enclosure](state_enclosure.py) at 768 bits separated 5,034 losing orders, and six independent exact evaluations matched the 4563 prefix value.
