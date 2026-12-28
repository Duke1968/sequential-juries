# Decreasing high pair after a weak opener

**Scope.** [Openings, lines 34–35](../positions/openings_seven.md#L34), normalized by $M=a_7$, $t=M^2$. At $q=3$, $x,W,e$ permute 012 with $e<W$, while $y,z,H$ permute 345. Maximum 6 votes fourth. With $H$ fifth or sixth this gives $3\cdot6\cdot2=36$ words. The argument below removes the 18 with $y>z$. For $H$ sixth the increasing nine use [v3late](v3positions.md#L9). For $H$ fifth the increasing nine split as follows.

|Condition|Words|Next step|
|---|---|---|
|$x<W,H<z$|0356421,0456321,1356420,1456320|[v3six and q3down](q3_down.md), shared $W=1/4$|
|$x<W,H>z$|0346521,1346520|[Mode 1](../v3quarter/README.md) and [q3up](../q3up/README.md)|
|$x>W,H>z$|2346510|[v3promote](../v3promote/README.md)|
|$x>W,H<z$|2356410,2456310|retained|

## High sixth

[Cover](../v3reverse/README.md#L14). Use this argument at $C<13/8$, hence $\max(y,H)>8/13$. [Four-close](../four_close/README.md#L3) excludes these prefixes for larger ratios including equality. With $K(s,a)=(a+s)/[2+ts(a-s)]$, opening dissent gives $m=K(-x/2,y)\le y/2<z$. Third confirmation yields $s=K(m,z)\le3/4$. The smallest four-vote tied magnitude is $r_0=K(-s,1)\ge1/8$ since $K(-m,z)\le s$ and $++--$ leaves at least $1/2$ even allowing third-vote copying (then that history disappears). If $W\le r_0$, [conditional sorting](../suffix/README.md#L95) suffices. On a 3–1 path with $W$ observing, sorted two-vote bias mass increases strictly and correctness increases strictly in this mass at fixed positive probability. Thus a fifth voter informative anywhere gives strict improvement in this case. For an everywhere-copying fifth voter only weak improvement is needed for representatives. Take $W>r_0$ below.

Write $D=y-z,b=W/H$. [Center](../v3reverse/center.cpp#L72) uses these challengers through six, with $e$ appended.

* $D\ge1/8$ or $1/16\le D\le1/8,x\ge1/4,b\le7/8$ uses $x,z,y,1,H,W$ (0,4).
* $D\le1/8,x\le1/4$ sorts $H,z,y$ then $1,W,x$ (1–3).
* [Sort](../v3reverse/sort.cpp#L6) handles $x\ge1/4,D\le1/16$ and $x\ge1/4,D\le1/8,b\ge7/8$. Endpoints overlap.

**Sorting.** Here $v=K(x/2,y)\le(z+3/8)/2<z$ and $v\le5/8$. Thus [the four paths](../v3late/README.md#L18) remain active in the reversed order. Monotonicity gives $K(v,z)>s\ge K(-m,z)\ge K(-v,z)$ and $K(v,z)\le13/16$. Hence $3/32\le h<r=r_0/H\le R\le j\le1$. [Mass ordering](../suffix_half/paths.md#L28) only needs $x/2\le1/4,m\le1/2$ and activity. Consequently nonpositive tie contributions may use masses inflated up to the preceding history's upper mass. The $+++- $ gain is strict since $h<r<b$ and $p_h>0$.

[Kernel](../v3late/verify.cpp#L5) and [prior audit](v3positions.md#L9). In $H$ units set $\theta=tH^2$. For the 3–1 trailer the only path requiring two reversals gains $4Q_*+P_*g(e/H,Q_*/P_*)$ over the leader, $g(a,u)=(a-u)_+^2/a$. The active mass formula needs subtraction $P(w,1)(K(w,1)-b)_+^2/[b(1-b)]$ on clipping. Use this once in the lead calculation and once per sign in the tied calculation. The loss bound on terminal probability remains valid since $4b(P(k,b)-1)=(k-b)(2-\theta k(k+b))\ge0$ for $k>b$. A negative coefficient of $g$ preserves concavity. For a positive contribution a supporting tangent at $b$ clipped below by zero is conservative. The lower envelope is piecewise concave between the two mean-magnitude and two tangent knots, so testing the endpoints and all clipped knots suffices. Inclusive table minima cap lead bounds at one and tie bounds at zero. Magnitudes lie in $[1/16,1]$.

[Panel loops](../v3reverse/sort.cpp#L24) cover $b$ sixteenths 2–15 and $\theta$ sixteenths 0–15, discarding only $b^2\theta>1/4$. Children retain shared endpoints. A failed panel budget leads to four subpanels or hard failure. History propagation uses $H\le1/(2b),t=\theta/H^2$ and the larger $D$ cap from $b_L=7/8$ onward. The $r_L\ge b_U$ exit lies outside $W>r_0$.

**Fixed rivals.** [Lines 78–104](../v3reverse/center.cpp#L78) first raise $e$ to $W$. [Sorted-pair monotonicity](../sorted_three/pair.md) permits replacing the final $H,W$ jointly by upper endpoints for the [unstopped upper minus lost gain](first_seven.md) test. Keep the fifth voter variable. Rival lower scores through four or six omit only nonnegative gains. The centered test uses the actual variable $W$ twice.

[Engine](../v3reverse/center.cpp#L18). Through four the score $4(\rho-1/2)/M$ is $1+E[v_3^2]$ because voter four always observes. Drop one. Children have signed tallies $1\pm m$, stopping at $k+|m|\ge8$ after $k$ votes. Later local derivatives of $g$ are $-2r,r(2-r)$ for $r=(1-v/a)_+$. The terminal small $x$ needs only these bounds, including one-sided limits. For denominator $D_0=2+ts(a-s)$, derivatives of $K$ numerically multiply by $D_0^{-1}$ with numerators $1-Kt(a-2s),1-Kts,-Ks(a-s)$. Include probability derivatives times the child difference. The first derivative carries factor $1/2$, index three carries $t$, inverse permutation restores coordinates and the old terminal derivative is subtracted again at index four. Copy/active derivative hulls cover the entire center segment by continuity and piecewise integration. No rank order is required there. [Lines 106–147](../v3reverse/center.cpp#L106) retain all $H$ sixteenths 8–15, both $D$ boundaries, and use outward $7H_U/8,8W_L/7$ for mode 4.

## High fifth

[Active](../v3high/active.cpp#L6). Exchange $y,z$. Let $j=x/(2y),r=z/y,T=ty^2$. Since $0<j<1/2<r<1$, $r\ge K_T(j,1)$ ensures activity through three in both orders. Zero-probability dissent at equality contributes zero. [Margin](../v3front/active.cpp#L5) needs no former rank restrictions. Write $J(a,b)$ for the second moment after observing $a,b$ from $j$ in $y$ units. The independent polynomial check proves

$$
64[J(r,1)-J(1,r)]/(1-r^2)\ge 4-T[2-T+(10-4T)j^2].
$$

All active denominators are positive. The checker cancels the exchange factor, divides out the positive odd factor $r$ of the cleared residual and tests native Bernstein coefficients on $j^2\in[0,1/4],r^2\in[1/4,1],T\in[0,1]$. The right side decreases to $3/2$. Hence the through-four lower margin in $2(\rho-1/2)/[M(1-r)]$ units is $y^2(1+r)F/32$, with $4F$ that right side. Weighted [suffix recursion](../seven_first/high.cpp#L35) uses the two product secants and divides third path masses by their output magnitudes by cancellation, giving $A D(iV,r)^2/(4ry)$ and its exchanged counterpart. These formulas allow arbitrary suffix abilities at most one. The four closed $y$ eighths propagate $jy\le1/4,ry\ge1/2,e\le W$ and activity. Positive $1-r$ is required only for the optional direct quotient.

[Copy](../v3high/copy.cpp#L7). For $z\le K_t(x/2,y)$ raise old $e$ to $W$ and compare the exchanged prefix through six. [Tree](../u7xy/verify.cpp#L5) adds second-moment increments through three, clips third activity across the center segment and continues with the same gain calculus. The second inputs are at most $1/4$ and third inputs at most $5/8$. At $W_L<1/32$ fix the old pair to $\max(W_U,1/32)$ by sorted-pair monotonicity. Otherwise sum both old derivatives. The rival needs only a terminal gain at small $W$. The initial chart includes $z=y$, the activity seam and $W=0$ as closure. Centered tests begin at depth five.

## Evidence

Outward signed fixed point uses $2^{24}$ for active exchange, $2^{26}$ elsewhere. Floors and ceilings retain both ends, midpoint cuts share endpoints and unresolved limits fail. Signed overflow safety for long expressions depends on the trapped builds. No full traversal was duplicated. From the project root run

    .venv/bin/python3 -B n7/audit/v3_high.py --replay tmp/n7/independent_audit/full01

Passed 20 identities, 36 ranks, 2,250 positive controls and four fresh receipts including the [v3six and q3down](q3_down.md) interface. Sorting used 859 panels, 17,549,408 cells and 3,871,430 history visits. Modes 0–4 visited 963,004 / 255,219 / 41,317 / 37,597 / 1,395,771 boxes. Active and copying visited 10,548,264 and 40,963. These counts identify the central replays. Their interval certificates and the linked antecedents remain proof dependencies.
