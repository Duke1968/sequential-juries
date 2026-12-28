# ADO is optimal when $a_7/a_6\ge 5/2$

**Theorem.** Every optimum opens $3456$ and $3456210$ always wins, possibly jointly. The proof uses a finite rational coefficient bound on one history, with no subdivisions. At $C=a_7/a_6\ge21/8$ use the [analytical proof](../late/quarter.md). In the remaining range $5/2\le C\le21/8$ apply the [opening theorem](../between/README.md). We prove that the benefit of sorting on a 3–1 history outweighs the possible cost on a 2–2 history. A [limiting family](../sharp/README.md) shows why a substantially smaller constant cannot work.

## 1. Two histories

Normalize abilities and biases by $p=a_6$ and put $t=p^2$. Write $X,Y,1,C$ for the opening and $c$ for the largest remaining ability. For an informative vote in favor of a side with signed incoming bias $v$, use
$$
 D(v,b)=2+t v(b-v),\quad K(v,b)=\frac{v+b}{D(v,b)},\quad P(v,b)=\frac{(v+b)D(v,b)}{4b}
$$
for the denominator, resulting bias, and probability. If $|v|\ge b$ the voter copies. Finite decimals are rational constants.

Put
$$
 U=K(X/2,Y),\quad M=K(-X/2,Y),\quad u=K(U,1),\quad s=K(M,1),
 \qquad k=K(-u,C),\quad l=K(-s,C).
$$
Confirmation by $C$ gives magnitude at least $C/2>1$. Dissent can leave magnitude below one only if the previous magnitude exceeds $1/2$, so the third vote must confirm. Up to reflection the only relevant histories are $+++-$ and $+--+$. The first favors the trailer by $k$, the second is tied with bias $l>k$. Their probability ratio (second to first) is
$$
 R=\frac{P(-X/2,Y)P(M,1)P(-s,C)}{P(X/2,Y)P(U,1)P(-u,C)} .
$$

By the [suffix theorem](../suffix/README.md) sort the last pair first. A remaining rival has form $bcw$ with $b,w<c$. If $l\ge b$, full descending order already dominates on each history. Assume henceforth $l<b$. We prove that $cbw$ strictly beats $bcw$, after which one more last-pair sort suffices.

## 2. Three bounds on the opening

We will use
$$
 0<t<.064,\qquad l\ge L=\frac{14/15}{1-25t/24},\qquad
 l-k\ge X(.125-.435t),\qquad R\le .28+.49(1-c). \tag{1}
$$
By §2 of the [opening theorem](../between/README.md), $t<.127$ and $X>l\ge7/8+X/16$, so $X>14/15$. Maximize $s$ by setting $Y=1$. There $M_0=(1-X/2)/2\le4/15$, $1/4\le M\le.28$, $s>.61$, and
$$
 M-M_0=t(X/2)(1+X/2)M/2\le .106t,\qquad
 s=s_0+(M-M_0)/2-tsM(1-M)/2\le s_0=3/4-X/8 .
$$
Since $K$ increases in each argument in the active range, $l\ge K(-s_0,5/2)$, so $l\ge 7/8+X/16+125tl/128$ using $s_0\ge5/8$. This proves $l\ge L$ and $t<.064$.

Direct substitution gives
$$
 .694\le U\le.75,\quad .233\le M\le.28,\quad .84\le u\le.875,\quad .61\le s\le.634 .
$$
For the lower bounds use $U\ge.7/1.008$, $M\ge Y/4$ and $D(v,1)\le2.016$ for $0\le v\le1$. Since $2-ts(C+s)>0$ and $.61\cdot3.11>1.89$, first replacing $l$ by $X$ gives
$$
 C=2l+s-tls(C+s)\le .75+1.875X-1.89tX\le2.625-1.89t .
$$
The secant slope of $K(\cdot,b)$ between $v,w$ equals
$$
 \frac12-t\frac{b^2-v^2-vw-w^2+(t/2)vw(b-v)(b-w)}{D(v,b)D(w,b)} .
$$
For $(v,w,b)=(X/2,-X/2,Y),(U,M,1),(-s,-u,C)$ the fractions multiplying $t$ are nonnegative and at most $.201,.08,1.45$ respectively. For the first two use
$$
 \frac{1-(7/15)^2}{2(2-.75\cdot.064)},\qquad
 \frac{1-.694^2-.694\cdot.233-.233^2+.002}{4}.
$$
For the third use
$$
 \frac{(2.625-1.89t)^2-(.84^2+.84\cdot.61+.61^2)+3.17t}
 {(2-3.0625t)(2-2.067t)}\le1.45
$$
by clearing denominators. Thus $X(.25-.141t)\le u-s\le X/4$ and $l-k\ge X(.125-.435t)$.

The first two factors in $R$ increase in $Y$. For the second use $M_Y\ge U_Y$ and the positive decreasing logarithmic derivative of $P(v,1)$ on $[0,.75]$. At $Y=1$ they are at most
$$
 \frac{2-X}{2+X}(1-.46t),\qquad
 \frac{6-X}{6+X}(1+.14t)(1+.01t).
$$
For the first, $X/D(X/2,1)>.46$. For the second, $M\le M_0+.103t\le.274$, $U\ge(1+X/2)/2-.095t$ and $M(1-M)-U(1-U)\le.02$. For the last factor of $R$ use
$$
 \frac{C-s}{C-u}\le1+2X/13,\qquad
 \frac{D(-s,C)}{D(-u,C)}=1+\frac{t(u-s)(C+u+s)}{D(-u,C)}\le1+.58t .
$$
The four correction factors multiply to at most $1+.27t$ by expansion. Hence
$$
 R\le\frac{(2-X)(6-X)(13+2X)}{13(2+X)(6+X)}(1+.27\cdot.064)\le .28+.49(1-X).
$$
The cleared difference is concave with positive endpoint values. This proves (1).

## 3. Lower bound on the 3–1 benefit

Divide normalized suffix quantities by $c$, writing $x=b/c$, $r=l/c$, $h=k/c$, and reusing $w$ for the rescaled final ability. In $D,P,K$ the new parameter is $\theta=tc^2$. By (1)
$$
 14/15\le r<x<1,\qquad 13/16\le h\le r-(.125-.435t),\qquad
 h/x\le J=.875+.435t\le.90284 .
$$
Since $1-r\le1/15<.125-.435t\le r-h$, $K(h,1)\le(1+h)/2<r$, so both pairs $1x,x1$ can confirm twice without copying.

Write $\Pi,Q$ for the differences (descending minus ascending), divided by $1-x$, of the probability of two confirmations and of this probability times the resulting bias. Use the [two-vote identities](../suffix/README.md) with physical abilities $pc,pcx$ and physical bias $pch$, dividing the second difference also by $pc$. Then
$$
 \Pi\ge\frac{(1-t)^2\,4(16-16t)}{16(2+.153t)^4}>.19,\qquad
 Q\le\frac{6-(1+14/15)(13/16)(2-.128)-2(13/16)^2}{64\cdot14/15}<.04 .
$$
Indeed $2\le D(h,b)\le 2+.153t$ for $b=x,1$ and the probability bracket $B$ is at least $16-16t$.

For a lower bound on $Q$ use units of the smaller ability. Put $A=1/x,H=h/x,\tau=\theta x^2$. The bias bracket after division by the product of the two abilities is
$$
 (A+1/A)(2-\tau H^2)+2(1-\tau H^2)
 -(1+1/A)H(2-\tau H^2-\tau A)-2H^2/A.
$$
Each term is bounded below by its value at $A=1$, giving $(1-H)(6+2H+2\tau H(1-H))$. Hence
$$
 Q\ge Q_*(t)=\frac{(1-J)(6+2J)(1-tJ^2)^2}{16(2+.153t)^2}.
$$

The terminal value for probability $m$ and bias mass $q$ above choosing the leader is $q+(wm-q)_+^2/(4wm)$. This convex function is bounded below by its tangent at the ascending pair. Its bias there is $z=K(K(h,x),1)\le(3+h)/4<.976$. Thus the conditional gain from the swap divided by $1-x$ satisfies
$$
 \Delta G\ge Q+(w-z)_+\left[\frac{1+z/w}{4}\Pi-\frac{Q}{2w}\right]
 \ge Q_*(t)+.06(w-.976)_+ . \tag{2}
$$
For the last step use $w>z\ge13/16$ whenever the correction is nonzero.

## 4. Upper bound on the 2–2 cost

Here $\Delta$ means ascending minus descending divided by $1-x$, so positive $\Delta N$ is a cost. Let $(a,b)$ be $(x,1)$ or $(1,x)$. Temporarily extend the informative formulas beyond copying at vote two. The gain from the first two votes over immediate choice of the posterior favorite is
$$
 N_0=\frac{(b-r)^2}{4b}+
 \frac{(a^2-r^2)(1-\theta r^2)^2}{4b[(2-\theta r^2)^2-\theta^2r^2a^2]} .
$$
This follows by taking the mean squared bias after $a$ in the one-vote value after $b$. For each $v=\pm r$ put
$$
 D=2+\theta v(a-v),\qquad U=a+v,\qquad E=bD-U,\qquad F=2D^2-\theta U(bD+U).
$$
An opposite pair, starting with the indicated sign relative to the original favorite, has probability, bias mass and squared-bias mass
$$
 P_\pm=\frac{UEF}{16xD^2},\quad Q_\pm=\frac{UE^2}{16xD},\quad Z_\pm=\frac{UE^3}{16xF}.
$$
Indeed the second bias toward the second vote is $ED/F$. With sums over the signs define
$$
 A=\tfrac14\sum\Delta P_\pm,\quad B=\tfrac14\sum\Delta Z_\pm,\qquad
 N_*(w)=\Delta N_0+wA-\tfrac12\sum\Delta Q_\pm+B/w .
$$

**Coefficient lemma.** On $14/15\le r<x<1$, $0\le\theta\le1/15$,
$$
 \Delta N_0<-.089,\quad .64<\Delta P_+<.78,\quad 0<A<.14,\quad -.02<B<0,
 \qquad N_*(.976)<.0435+.116(1-r)-.1\theta . \tag{3}
$$
The [exact computation](coefficients.py) uses only polynomial arithmetic and rational comparisons. Here are the details to reproduce the bound.

* Substitute $i=1-r,j=1-x$. Form each of the seven differences over a common denominator, cancelling $j$ exactly. For a resulting $p/q$, lower-bound $q$ by its constant term plus the sum of each negative nonconstant coefficient divided by $15^{\text{degree}}$. All seven bounds are positive.
* By degree-by-degree division through total degree two write $p/q=T+e/q$, where $e$ starts in degree three. For each requested upper bound combine the weighted polynomials $T$ before bounding. Use negative weights for lower bounds.
* In the combined polynomial retain the constant and terms linear in $i,\theta$. In this polynomial and each separately weighted residual discard remaining negative terms. Bound any remaining positive monomial of degree $d$ by $i/15^{d-1}$ if it contains $i$ or $j$, and $\theta/15^{d-1}$ otherwise. This uses $0\le j\le i\le1/15$. Divide each nonnegative residual majorant by its denominator lower bound. Summing gives an affine upper bound, so only the endpoints of the two variables matter. This verifies (3).

If $w\ge1/2$, each live opposite pair leaves magnitude at most $1/2$. Thus the final vote adds $(wP-2Q+Z/w)/4$ on that branch. The descending order may have $d=K(r,1)\ge x$, in which case its second vote copies after confirmation. Extrapolation then adds a spurious amount conditional on confirmation,
$$
 (x-d)^2/(4x)+P(-d,x)(w-K(-d,x))^2/(4w)\le0.
$$
Indeed $K(-d,x)\le0$ in the extrapolation and $d-x\le1/15<D(-d,x)w/4$. The true descending gain is therefore at least the extrapolated one. Hence $\Delta N\le N_*(w)$. By (3) this upper bound increases in $w$ with derivative at most $.17$ for $w\ge.976$.


If $w<1/2$, copying changes $\Delta N_0$ by at most $(1-x)/(16x)$ since $d-x\le (1-x)/2$. On either opposite branch the ascending order has the higher final magnitude when both branches are live, because $K(\pm r,x)<K(\pm r,1)$ and the second ability is larger. Now $\Delta P_-=4A-\Delta P_+<0$, so the minus branch cannot add a cost. For the plus branch the gain per unit probability is decreasing in the bias and bounded by $w/4$. Its cost is at most $w\Delta P_+/4$, still valid if a negative extrapolated descending probability must be replaced by zero. Thus
$$
 \Delta N<-.089+.78/8+(1-x)/(16x)<.014.
$$
In either range,
$$
 \Delta N\le .0435+.116(1-r)-.1\theta+.17(w-.976)_+ . \tag{4}
$$

## 5. Comparison and equalities

With $a=1-c$ we have $r\ge L+(14/15)a$ and $\theta\ge t(1-2a)$. The product of $.28+.49a$ and the resulting affine majorant for the first three terms of (4) decreases in $a$, since
$$
 .49(.0435+.116/15)<.28(.116\cdot14/15-.2\cdot.064).
$$
Also $R\le .313$, so $.17R<.06$. Finally
$$
 Q_*(t)>.28\bigl(.0435+.116(1-L)-.1t\bigr).
$$
Multiply the difference by $(1-25t/24)(2+.153t)^2$ and expand in $.064-t$. The first three coefficients exceed $.00058,.010,.46$ respectively, and the negative higher coefficients have absolute sum below $.47$. This and the concavity test in §2 are also checked in [the script](coefficients.py). By (2) and (4), $\Delta G>R\Delta N$, proving the theorem.

## 6. Complete tie rule, without evaluating any reliabilities

Return to §1 units and let $a<b<c$ be the three remaining abilities. For $l\ge c$ use the [3–1 rule](../late/quarter.md), which gives one, two, three or six optimal suffixes. If $l<c$, set $v=K(-l,c)$. Then $0<v<c/2<k$.

| Condition for $l<c$ | All optimal suffixes |
|---|---|
| $v\ge b$ | $cba,cab,bca,acb$ |
| $v<b$, $a\le k$, $b\le K(l,c)$ and $a\le K(-v,b)$ | $cba,acb$ |
| Otherwise | $cba$ |

**Proof.** On the 3–1 history the [suffix lemma](../suffix/README.md) makes $bca$ and $acb$ equal to descending exactly when the first voter copies, respectively $b\le k$ and $a\le k$. If that voter exceeds $l$, §§2–5 give strict total loss. Otherwise both histories weakly favor descending, so equality is required on both.

On the tied history with a copying first voter, the same lemma requires no further gain after either vote of $c$ in descending order. After confirmation this is $K(l,c)\ge b$. After dissent it requires $v\ge b$ for $bca$, and for $acb$ either $v\ge b$ or $K(-v,b)\ge a$. Since $K(l,c)>v$, these give the stated conditions.

Sorting the last pair of $cab$ is strict on the tied history exactly when $v<b$, since after either vote of $c$ the trailer is disfavored and the smaller magnitude is $v$. For $v\ge b$ sorting is also an equality on 3–1 since $k>v$. Neither $abc$ nor $bac$ can tie. Their sorted-last-pair versions could tie only with a copying first voter on the tied history, in which case the trailer bias before sorting is $-l\in(-c,0)$ and sorting is strict.

The [diagnostics](check.py) exercise each branch, including the four-way tie at $b=v$, and compare with all 5,040 orders on rational examples.
