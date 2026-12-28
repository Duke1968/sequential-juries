# Lower bound for the second voting ability

Normalize by $p=a_6$. Put $t=p^2$, $C=a_7/p\ge2$, $H=a_5/p$, $Q=a_4/p$, $Y=12/17$.

**Theorem.** Every optimum begins $x,y,1,C$ with $x<y$ and either $y=H$ or $y>Y$. In physical units, if the second ability is at most $12a_6/17$, that voter must be $a_5$.

The [ordered-opening theorem](../ordered/README.md) forces the prefix form. The [three-ability](../weakfive/wedge.md) and [fourth-ability](../weakfive/fourth.md) theorems force $Q,H,1,C$ if $H\le Y$ or $Q\le10/17$. We show strict loss to ADO when
$$
 0<x<y\le Y<H,\qquad Q\ge\max(y,10/17). \tag{1}
$$
A hand comparison handles the corner where the moment gap vanishes. The rest uses a directed integer certificate.

## 1. Moment and tail

Use the [normalized notation](../weakfive/wedge.md)
$$
 D(v,b)=2+tv(b-v),\quad K(v,b)=\frac{b+v}{D(v,b)},\quad
 P(v,b)=\frac{(b+v)D(v,b)}{4b},\quad g(b,v)=\frac{(b-v)_+^2}{4b}.
$$
At magnitude $v\ge b$ the vote copies, including equality. The scaled value $4C[(\rho-1/2)/p-C/4]$ equals the expected squared magnitude $F$ before $C$ plus remaining gains $R$. Use a star for ADO. Raising $y$ to $H$ then $x$ to $Q$ keeps the triple sorted. The [moment derivatives](../sixend/README.md#1-value-through-five-observations) give
$$
 F_*-F\ge L=\frac{(3-t)^2}{64}(Q^2-x^2)+(.1875-.16t)(H^2-y^2), \tag{2}
$$
since $(3-t)(1-t/4)/16-t(1+9/16)/32\ge.1875-.16t$. Decimals are exact.

Reflect vote one to $+$. Label unanimity after three votes by $A$, agreement then dissent by $D_0$ and either path after a split by $T$. Confirmation by $C$ leaves no more gain. On dissent from magnitude $u$, put
$$
 k=K(-u,C),\quad W=(C-u)D(-u,C)\le4k .
$$
The conditional contribution to $R$ given the first three votes is $W$ times subsequent normalized gain. At $A$ the favorite trails 1–3, at $D_0$ the favorite leads 3–1, and at $T$ the tally is tied. Since $u\le1/2+3Y/8$, all $k\ge k_0=21/34$.

## 2. Hand comparison near equality

Suppose
$$
 x\ge.61,\quad y\ge.675,\quad H\le.75. \tag{3}
$$
Write $a=H-y>0$, $b=Q-x>0$. A dissent by voter three leaves $u\le1/2$, hence $k\ge.75$ and no tail gain.

### Split followed by confirmation

The split magnitude satisfies
$$
 m=\frac{y-x/2}{2-t(x/2)(y+x/2)}
 \le\frac{Y-.305}{2-3Y^2/16}<.211.
$$
Its excess over $(y-x/2)/2$ is $tx(y+x/2)m/4<.04t$. Thus $1/2\le s=K(m,1)\le1/2+y/4-x/8+.02t$. Decreasing $C$ to two and using the reciprocal inequality gives
$$
 k\ge1-s/2+ts(4-s^2)/4\ge.75-y/8+x/16+.4t\ge y-b/16+.4t .
$$
Indeed $.75-y/16\ge y$ and $Q\ge y$. The path probability is at most $(.5-.61/(4Y))(1+.211)(1+1/32)/2<.178$. By the [three-vote bound](../weakfive/wedge.md) its conditional contribution is at most $(7/8)H(H-k)_+$. Hence the weighted contribution is at most
$$
 .117(a+b/16-.4t)_+. \tag{4}
$$

### Unanimity with the replacement's tail retained

The probability $P_A$ is at most $.75(1+Y^2/32)(1+3Y/4)(1+1/32)/2<.601$. At the old input $k$ sort the suffix decreasingly by [trailer dominance](../suffix/README.md). Lowering ability $d$ to $e$ at a position followed by decreasing abilities costs at most $g(d,k)-g(e,k)$. Indeed along the sole continuing path all earlier suffix votes confirmed the favorite. At their resulting magnitude $v\ge k$ the immediate cost $g(d,v)-g(e,v)$ is at most the claimed bound. Lowering the ability increases the confirmation probability weakly and decreases the confirmation magnitude weakly. The remaining confirmation gain is nonincreasing in magnitude by the [convex continuation](../agreeseven/README.md) after subtracting its linear baseline, or directly by $g$ for one remaining voter.

If $y<Q$, replace $H$ by $y$ first, then $Q$ by $x$. If $y=Q$, replace $H$ by $x$. Re-sort to obtain the ADO suffix. Either way the loss in normalized gain at $k$ is at most
$$
 g(H,k)-g(y,k)+g(Q,k)-g(x,k).
$$
For each pair $d>e$ in this expression the quotient $4k[g(d,k)-g(e,k)]/(d-e)$ is bounded by its value at $d=.75,e=Y,k=k_0$. Indeed $g$ is convex in ability. At the enlarged endpoints the quotient decreases above $k_0$, by differentiating $k(1-k^2/(de))$ for $k\le e$, then $k(d-k)^2/[d(d-e)]$ for $e\le k\le d$. Its bound is $k_0(1-k_0^2/(.75Y))<.173$. Thus the weighted loss here is at most $.601\cdot.173(a+b)$.

Now use the new input. For the descending ADO suffix let $G(k)$ be the normalized gain after dissent by $C$. By the [agreement lemma](../agreeseven/README.md), $G$ is convex, nonnegative and zero above $H$. Increasing $u$ can only increase $WG(k)$. Indeed $G'\le-G/(H-k)$ for $k<H$, and the [split derivative calculation](../splitseven/README.md) gives a derivative in $u$ at least
$$
 [2(C-u)-H(2+t(C^2-3u^2))]G/(H-k)\ge0,
$$
using $u\le7/8$, $H\le.75$ and $tC^2<1$. The new unanimous magnitude increases by monotonicity of $K$.

The probability loss $(P_A-P_{A,*})_+$ is at most $a/(4y)$ since vote-three confirmation becomes more likely, and increasing the second ability at fixed $x$ costs at most $x/(4y^2)$ per unit in agreement probability. At the old input the new conditional contribution is at most $1.58(.75-k_0)^2$. Indeed successive active confirmation gaps in the descending tail contract by the factor $.64$ or less since $K(v,d)-v\ge.36(d-v)$, and $1+.64^2+.64^4<1.58$. Combining gives loss on $A$ below
$$
 .601\cdot.173(a+b)+\frac{1.58(.75-k_0)^2}{4\cdot.675}a<.115a+.105b .
$$
Adding (4) gives $R-R_*<.232a+.113b$ for $t\le.1$. For $t>.1$, $a\le.075$ implies $(a-.04)_+\le7a/15$, giving $R-R_*<.170a+.113b$. Both are strictly below (2) using $H+y>Y+.675$ and $Q+x\ge.675+.61$.

## 3. Upper bounds for the remaining profiles

We bound $R$ alone. For $k\ge H$ take zero. Otherwise write $g_0=H-k$ and $r=(Q-k)_+$. Use the following respective conditional bounds for $A,D_0,T$.
$$
 \begin{aligned}
 A_0&=\frac{k}{H}g_0^2+
 \left(1+\frac{(1+t)^2}{4}\right)\frac{k}{Q}
 [Q-k-(1-t)g_0/2]_+^2,\\
 D_1&=\frac{k}{H}g_0[g_0+\tfrac9{16}(Q-g_0/2)_+],\\
 T_1&=\min\{k(23-9k/H)g_0/16,\ D_1+r(r+45H/64)\}.
 \end{aligned} \tag{5}
$$

For a last pair $d>e$ and prior $v<d$, put
$$
 U_\pm(v)=g(d,v)+P(\pm v,d)g(e,K(\pm v,d)).
$$
Extend by zero for $v\ge d$. By the [agreement](../agreeseven/README.md) and [split](../splitseven/README.md) lemmas these gains are convex and nonincreasing, hence at most $9(d-v)_+/32$ by the chord from zero to $d$. Also $U_+(v)\le(1+(1+t)^2/4)g(d,v)$ since $d-K(v,d)\le(1+t)(d-v)/2$.

* At both 3–1 tallies sort the suffix decreasingly. The first voter has ability $H$, the others at most $Q$. At $A$ the first confirmation leaves magnitude at least $k+(1-t)g_0/2$ since $(1-tk^2)/D(k,H)\ge(1-t)/2$. Apply the quadratic $U_+$ bound there. At $D_0$ only dissent allows further gains. Its probability is at most $g_0/(2H)$ and its magnitude at least $g_0/2$, so the chord bound gives $D_1$.
* At a tie the first term inside the minimum is the [unstopped three-vote bound](../late/early.md#bounds-after-dissent). For the second term it suffices to bound both suffixes from the [two-suffix theorem](../thirdlast/README.md) for the fixed prefix. When $H$ acts first, its gain and the gain after dissent are again bounded by $D_1$ using $U_-$. On confirmation the added gain is at most $(9/8)kP(k,H)[Q-K(k,H)]_+$. This is at most $45Hr/64$ since $P(k,H)(H-K(k,H))/g_0=(H+k)(1+tHk)/(4H)\le5/8$ and $[Q-K(k,H)]_+\le r(H-K(k,H))/g_0$.
* If ability $d\le Q$ precedes $H$, its first gain contributes at most $r^2$. On dissent, of probability at most $(d-k)_+/(2d)$, the next pair adds at most $9H/32$ before weighting, hence at most $9Hr/16$ afterward. On confirmation the remaining pair $H,e$ contributes at most $4k U_-(k)$ by monotonicity, with $U_-$ now formed from $H,e$. Since $e\le Q$ and $g(e,s)\le(Q-s)_+/4$, this is bounded by $D_1$. This includes the case where the first voter copies.

## 4. Integer certificate and diagnostics

Run `sh n7/smallpair/run.sh`. The [verifier](verify.cpp) proves that (2) exceeds the weighted sum of (5) outside (3). The 1,712 accepted leaves include boxes covered by (3). Maximum depth is 36.

The starting coordinates are $r_0=x/y\in[0,1]$, $y\in[0,Y]$, $Q\in[10/17,1]$, $H\in[Y,1]$, $t\in[0,1/4]$, clipped to $y\le Q\le H$. With $s=\pm r_0/2$, vote two gives magnitude $y(1+s)/(2+ty^2s(1-s))$ with probability $(1+s)(2+ty^2s(1-s))/4$. Use the ordinary vote-three update at ability one. The function **mix** maximizes a probability-weighted average of the upper endpoints over the probability interval.

For (5) use the lower endpoint of $(2-u)/(2-tu(2+u))$ for $k$, valid by monotonicity in $C$. All bounds decrease with $k$ above $.60$, below the smallest interval endpoint used. For $A_0$ each positive gap is affine decreasing with magnitude at most its absolute slope times $H-k$, and $k\ge H/2$. For $D_1$ both $k(H-k)$ and the bracket decrease. For $T_1$ the remaining derivative sign follows from $23-64k/H+27(k/H)^2<0$. Use the upper endpoints of $Q,H$ at fixed $k$. In $A_0$ use the lower endpoint of $H$ only for the subtractive gap correction. This is valid because $[Q-v]_+^2/Q$ increases with $Q$. In $D_1$ use that $(H-k)/H$ and $g_0+9(Q-g_0/2)_+/16$ increase with $H$.

All interval operations round outward in units of $2^{-24}$ with signed overflow trapping. Initial lower endpoints round down and upper endpoints up. A box is set aside analytically only when entirely inside (3). Otherwise unresolved boxes split into two closed halves on a widest coordinate weighted by $(2,4,3,4,3)$.

Run `python3 n7/smallpair/check.py` for [separate exact tests](check.py) of the strict ADO comparison, including all six completions of each rival prefix.
