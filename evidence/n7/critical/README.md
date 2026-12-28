# The sharp ratio guaranteeing ADO

**Theorem.** Let $C=a_7/a_6$. Define $C_*$ by the scalar root in [the limiting calculation](../sharp/README.md). Then
$$
 2.465197359983933846<C_*<2.465197359983933847 .
$$
For $C\ge C_*$, ADO $3456210$ is always optimal, including equality. For **each** $2.46\le C<C_*$ there is a strictly ordered profile with unique optimum $3456120$. Thus $C_*$ is the least universal sufficient lower bound on this ratio. Throughout $C\ge2.46$ at most two fixed orders need comparison for the maximum. Section 6 gives all ties.

We use the [opening proof](../lower_open/README.md), the [two-history formulas](../descending/README.md), and two finite rational coefficient checks. The checks in this proof use no subdivision. Ratios at least $5/2$ are covered by the [previous theorem](../descending/README.md). Henceforth $2.46\le C\le 2.5$. All finite decimals denote exact rationals.

## 1. The only potentially adverse swap

Normalize by $p=a_6$, put $t=p^2$, and let $X,Y,1,C$ be the compulsory opening. Use
$$
 D(v,b)=2+t v(b-v),\quad K(v,b)=(v+b)/D(v,b),\quad P(v,b)=(v+b)D(v,b)/(4b)
$$
for informative votes. At $|v|\ge b$ the vote copies the favorite. Let $c<X$ be the largest suffix ability. Write
$$
 U=K(X/2,Y),\quad M=K(-X/2,Y),\quad u=K(U,1),\quad s=K(M,1),
 \quad k=K(-u,C),\quad l=K(-s,C),
$$
$$
 R=\frac{P(-X/2,Y)P(M,1)P(-s,C)}{P(X/2,Y)P(U,1)P(-u,C)} .
$$
A confirmation by $C$ leaves magnitude at least $C/2>1$. After a third vote opposing the second the magnitude is at most $1/2$, so even dissent by $C$ leaves at least $.98$. If $c>.98$, then $U\ge M\ge Y/4>.245$, so the opposing third vote leaves at most $K(-.245,1)<.4$ using $t<1/C^2$, and dissent by $C$ leaves more than one. Thus up to reflection only $+++-$ and $+--+$ can matter, with biases $k$ toward the trailer and $l$ at a tie, and probability ratio $R$ (tie over trailer).

Sort the final pair using the [suffix theorem](../suffix/README.md). A rival beginning below $c$ then has form $bcw$, with $b,w<c$ in either relative order. If $b\le l$, descending order dominates on each history. Suppose $l<b$. Compare $cbw$ against $bcw$. We shall show strict improvement if $C\ge C_*$ **or** $w>b$.

**Bounds.** We have
$$
 l>.912+.93t,\quad t<.086,\quad k\ge.7925,\quad l-k>\max(.07,1-l),\quad R<.35. \tag{1}
$$
First $M\le1/2$, $s\le3/4$, so $X>l\ge.855$. Maximize $s$ at $Y=1$. There $1/4\le M<.31$ and $s>.60$ by $t<.166$. With $M_0=(1-X/2)/2$ and $s_0=3/4-X/8$,
$$
 M-M_0=t(X/2)(1+X/2)M/2,\qquad
 2(s-s_0)=M-M_0-tsM(1-M)\le0
$$
since $s(1-M)>.375$. Therefore $l\ge K(-s_0,2.46)$ gives $l\ge .855+X/16+.964tl$. As $X>l$, this proves the first two bounds. Also $k\ge(C-u)/2\ge.7925$.

Now $.67<U\le.75$, $.2275<M<.283$, $.82<u\le.875$, $.60<s<.64$. In the [secant formula](../descending/README.md) for $K$ the coefficients subtracted from $1/2$ after multiplication by $t$ lie in $[0,.25]$, $[0,.25]$, $[0,1.7]$ for $(X/2,-X/2,Y),(U,M,1),(-s,-u,C)$. For the first two use $(1-.455^2)/(2(2-.75\cdot.09))$ and $(1-.67^2+.01)/4$. For the third use
$$
 \frac{2.5^2-.82^2-.82\cdot.60-.60^2+.30}{(2-.09\cdot.875\cdot3.375)(2-.09\cdot.64\cdot3.14)} .
$$
Thus $u-s\le1/4$ and $l-k\ge .91(.5-.25t)^2(.5-1.7t)\ge .11375-.501t$, proving the two gap bounds. As in the previous proof, maximize the first two ratios in $R$ at $Y=1$, where $U>.72$. Consequently
$$
 R\le \frac{1.09}{2.91}\frac{1.283}{1.72}(1.012)
 (1+.25/1.585)\left(1+\frac{.09\cdot.25(2.5+.875+.64)}{2-.09\cdot.875\cdot3.375}\right)<.35 .
$$

## 2. Dividing out the ability gap

Use units of $c$ from now through §4. Put $r=l/c,\ h=k/c,\ x=b/c,\ \theta=tc^2$, and reuse $w$ for the rescaled last voter. In $D,K,P$ replace $t$ by $\theta$. Then $.91<r<x<1$, $h\ge.7925$, $r-h>.07$ and $r-h>1-r$, so $K(h,1)\le(1+h)/2<r$. The 3–1 confirmation path is informative at both first suffix positions in either order. Let
$$
 z=K(K(h,x),1),\qquad .91<z\le(2+x+h)/4.
$$
The lower bound follows from $D\le2.016$ for the two confirmations. Denote the conditional 3–1 benefit of sorting the first pair divided by $1-x$ by $\Delta G$, and its corresponding 2–2 cost by $\Delta N$. The desired sign is that of $\Delta G-R\Delta N$.

Write $\Pi,H$ for the differences in probability and bias mass of the two confirmations (descending minus ascending divided by $1-x$). The [two-vote identities](../suffix/README.md) give
$$
 H=\frac{(1-\theta h^2)^2 B}{16D(h,1)D(h,x)},\qquad
 B=(x+1/x)(2-\theta h^2)+2(1-\theta h^2)
 -(1+1/x)h(2-\theta h^2-\theta x)-2h^2/x .
$$
Useful estimates are
$$
 \Pi\ge\frac{4(.91)^2(16-16\cdot.09)}{16(2.016)^4}>.18,\quad
 .006<H<.035,\quad H_x>.02 .
$$
For the lower bound on $H$ use the [smaller-ability normalization](../descending/README.md), $h/x\le.93$, giving $.91^2(.07)(6+2\cdot.93)/(16\cdot2.016^2)$. For the upper bound use $xB\le6-1.91\cdot.7925\cdot1.82-2(.7925)^2$. Also
$$
 B_x=(1-1/x^2)(2-\theta h^2)+h(2-\theta h^2)/x^2+\theta h+2h^2/x^2>2.34 .
$$
In differentiating $H$, subtract at most $.045B$ from $B_x$, proving the derivative estimate.

By the convex tangent argument in [§3 of the previous proof](../descending/README.md),
$$
 \Delta G\ge H+(w-z)_+\big[(1+z/w)\Pi/4-H/(2w)\big]\ge H+.066(w-z)_+ . \tag{2}
$$

## 3. Cost of sorting at a tie

Use the seven rational differences of [§4 of the previous proof](../descending/README.md), with ascending minus descending as the sign convention. Denote
$$
 A=\sum\Delta P_\pm,\qquad B=\sum\Delta Z_\pm,\qquad
 N(w)=\Delta N_0-\tfrac12\sum\Delta Q_\pm+(Aw+B/w)/4 .
$$
Here $B$ now denotes the sum of the squared-bias mass differences. For $w\ge1/2$, $\Delta N\le N(w)$. Indeed the opposite branches leave magnitude at most $1/2$, and the extrapolation on a copied second vote in the descending order only reduces its gain. The same proof applies since $K(r,1)-x\le(1-x)/2<.045<D(-K(r,1),x)w/4$.

**Coefficient bounds.** The following enclosures apply on the entire cube $0\le i=1-r,j=1-x,\theta\le.09$, extending rationally to $x=1$.

| Function | Value | $\partial_i$ | $\partial_j$ | $\partial_\theta$ |
|---|---|---|---|---|
| $A$ | $(.429,.538)$ | $(-.015,.120)$ | $(.217,.310)$ | $(-.792,-.584)$ |
| $B$ | $(-.082,-.020)$ | $(.308,.407)$ | $(-.176,-.128)$ | $(.031,.076)$ |
| $N(1)$ | $(.035,.058)$ | $(.023,.051)$ | $(.042,.068)$ | $(-.122,-.079)$ |

Also $\Delta P_+>.606$ and $\Delta N_0+\Delta P_+/8<.001$. The [coefficient verifier](tied.py) takes each exact difference $p/q$ after cancellation of $1-x$. Divide through total degree four to obtain $T+e/q$. Bound a polynomial by its constant plus the negative or positive coefficients times $.09^{\text{degree}}$, respectively. Write $M$ for the resulting upper bound on absolute value, $m$ for the lower bound on value. Each $m(q)>0$. Bound the remainder by $E=M(e)/m(q)$ and its partial derivative by $(M(e')+E M(q'))/m(q)$. Combine the weighted polynomials $T$ before applying the same coefficient bounds. The errors add with absolute weights.

For $w<1/2$, the [small last-voter estimate](../descending/README.md) applies because $\Delta P_-=A-\Delta P_+<0$. Thus
$$
 \Delta N\le\Delta N_0+\Delta P_+/8+(1-x)/(16x)<.008 .
$$
Then $R\Delta N<H$ and the swap strictly improves. For $w\ge1/2$, $N(w)$ increases and for $w\ge z$ its slope is at most $(.538+.082/.91^2)/4<.16$. Thus by (2)
$$
 \Delta G-R\Delta N\ge F+.010(w-z)_+,\qquad F=H-RN(z). \tag{3}
$$

## 4. The worst suffix comparison occurs at $b=c=l$

First decrease $b$ to $l$, keeping $c$ fixed. On $.91\le z\le1$ use
$$
 N(z)=N(1)+[(z-1)A+(1/z-1)B]/4.
$$
The table gives, holding $z$ fixed,
$$
 N_x<-.042+(.09\cdot.310+.10\cdot.176)/4<-.030,\qquad
 N_\theta<-.079+(.09\cdot.792+.10\cdot.076)/4<0,
$$
$$
 -N_r-N_x<.051+.068+.10(.407-.128)/4=.125975 .
$$
For the last bound use $A_i+A_j>0$. On the confirmation path $0<K_v\le.545$ and $0<K_b\le.5$ by differentiation, whence $z_x<.28$. Thus $F_x>.02-.35(-.030+.16\cdot.28)>0$.

Next hold $b=l$ and decrease $c$ to $l$. Now $r=x=l/c$. Put $\lambda=c/l$, $q=k/l$, $\tau=tl^2$. With units of $l$ the bias mass difference quotient $H$ is unchanged and reads
$$
 H=\frac{(1-\tau q^2)^2 B_0}{16 D_\tau(q,1)D_\tau(q,\lambda)},\quad
 B_0=(\lambda+1/\lambda)(2-\tau q^2)+2(1-\tau q^2)
 -(1+1/\lambda)q(2-\tau q^2-\tau\lambda)-2q^2/\lambda .
$$
Here $B_0$ equals the bracket $B$ of §2 and is below $2.3$ by its upper bound there. Write a dot for $\lambda\,d/d\lambda$. Then
$$
 \dot B_0=(\lambda-1/\lambda)(2-\tau q^2)+
 [q(2-\tau q^2)+2q^2]/\lambda+\tau q\lambda
 \ \ge\ .7925\cdot1.91+2(.7925)^2.
$$
Indeed the expression increases for $\lambda\ge1$, since $q\le.93$ gives $q(2-\tau q^2)+2q^2<2(2-\tau q^2)$. The logarithmic derivative of the varying denominator factor is at most $.045$. Hence
$$
 \dot H>\frac{.91^2}{16(2.016)^2}(.7925\cdot1.91+2(.7925)^2-.045\cdot2.3)>.0339 .
$$

In these units $z=K_\tau(K_\tau(q,1),\lambda)/\lambda$, so $\dot z\le .5-z<-.41$. As $N_z=(A-B/z^2)/4>.112$, the total derivative in the original units satisfies
$$
 \dot N=-r(N_r+N_x)+2\theta N_\theta+N_z\dot z
 <.125975-.112\cdot .41<.081 .
$$
It follows that $\dot F>.0339-.35\cdot.081>.005$. Write $f(C,Y,X,t)$ for $F$ at $b=c=l$ by continuous extension. The two comparisons give
$$
 F\ge f+.005(1-r), \tag{4}
$$
using $\log(c/l)\ge1-r$. The bounds concern rational continuations to equal abilities. They impose no tie-breaking convention on impossible votes.

## 5. Reduction to one scalar

At $b=c=l$ set
$$
 h=k/l,\quad T=tl^2,\quad z=K_T(K_T(h,1),1),\quad \alpha=(1-T)/2 .
$$
The formulas of [the limiting calculation](../sharp/README.md) give
$$
 f=\frac{(1-h)(3+h+Th(1-h))(1-Th^2)^2}{8(2+Th(1-h))^2}
 -R\alpha\left[\frac{(1+\alpha)z}4-\frac14-\frac{(z-1/2)^2}{8z}\right].
$$
On the **single rectangle**
$$
 2.459\le C\le2.5,\qquad .91\le X,Y\le1,\qquad 0\le t\le .09
$$
we use the following uniform derivative bounds. Write $D_1=\partial_X$ and $D_2=\partial_X+\partial_Y$.
$$
 l_t>.83,\quad -f_t>.04,\qquad
 -l_t D_i f-f_t(1-D_i l)>
 \begin{cases}.007&i=1,\\ .027&i=2,\end{cases}
 \qquad l_t f_C-f_t l_C>.014 . \tag{5}
$$

**Verification of (5).** The [rational verifier](slopes.py) expands around the midpoint with each variable scaled by its half width. It computes values and first derivatives together by the ordinary sum, product and quotient rules. To reduce cancellation use
$$
 1-h=\frac{(u-s)[2-t(C^2+C(u+s)-us)]}{[2-tu(C+u)](C-s)} .
$$
For each arithmetic result keep its polynomial through total degree two and an absolute remainder $a_3$. Write $a_0,a_1,a_2$ for sums of absolute coefficients at the three degrees. Inputs have zero remainder. Addition adds errors. For multiplication use $\sum_{i+j>2}a_i b_j$ as error. For division $a/b$, compute the quadratic quotient $q$ by formal division and bound the error by
$$
 \frac{a_3+\sum_{i\le2,\ i+j>2}q_i b_j}
 {b(0)-b_1-b_2-b_3}.
$$
This bounds $(a-bq)/b$ since all terms up to degree two cancel exactly. Each denominator lower bound is checked positive. Only error bounds are rounded, always upward to multiples of $10^{-14}$. Subtracting $a_1+a_2+a_3$ from the signed constant term proves each stated bound.

**Path.** Increase $t$ at fixed $C,X,Y$ until $l=X$. The solution exists because $l$ is increasing and $l(.09)>X$ by the bounds of §1. Then increase $X$ up to $Y$, and finally raise both to one, maintaining $l=X$. These roots stay in $(0,.09)$ because $l(0)-X=(C-.5-Y/4+X/8)/2-X$ decreases on both segments. At $.09$ the inequality follows directly from $l\ge .855+X/16+.964tl$, also valid there by its derivation. Even $C\ge2.459$ suffices if $.855$ is replaced by $.8545$ and $.964$ by $.963$.

Along the first segment $f$ decreases by (5). On either constrained segment its derivative is $D_i f+f_t(1-D_i l)/l_t<0$. Write $\phi(C)$ for the resulting value at $X=Y=l=1$. The last inequality in (5) gives $\phi'(C)=f_C-f_t l_C/l_t>0$ throughout $[2.459,2.5]$. On the curve $C=C(t)$ of the [scalar construction](../sharp/README.md), $\phi(C(t))=\Psi(t)$. Thus
$$
 f>\phi(C),\qquad \phi(C_*)=0,\qquad
 \phi(2.46)>\Psi(.0855)>-.00013 ,
$$
where direct rational substitution gives $2.459<C(.0855)<2.46$. The first inequality is strict since the original $l<X$.

**Conclusion of the exchange.** For $C\ge C_*$ combine (3) and (4) to obtain strict improvement. For $w>x$ we have $w>.91$ and
$$
 w-z\ge(x-h)/4-(1-x)/2\ge.0175-(1-r)/2.
$$
Thus the right side of (3) exceeds $-.00013+.010\cdot.0175>0$ by (4), even at $C=2.46$. This rules out a strict win by the order starting with the weakest suffix voter throughout the range.

## 6. All ties and sharpness

Use the units of §1 again and write $a<b<c$ for the suffix abilities. If $l\ge c$ apply the [unanimous-path rule](../late/quarter.md). If $l<c$ and either $l\ge b$ or $C\ge C_*$, use the [complete tie rule](../descending/README.md) unchanged. Its proof needs only $k>c/2$, the two relevant histories, and strict loss whenever a rival begins above $l$ but below $c$. The last property is vacuous for $l\ge b$.

Suppose $l<b$ and $C<C_*$. Compare $cba$ with $bca$ by summing the two conditional histories with weights $1,R$ (or by comparing the full scores). Include both at equality. Since $v=K(-l,c)<c/2<b$, the [suffix lemma](../suffix/README.md) excludes $cab$ strictly. Also $abc,bac$ lose strictly to their final-pair sorts. After the fifth voter on the tied history the posterior favors the new leader by less than $c$, so moving $c$ forward from last gives a strict gain. Finally $acb$ loses strictly when $a>l$ by the $w>x$ result. For $a\le l$ it ties descending exactly under the previous rule. Explicitly include $acb$ iff descending wins and
$$
 a\le k,\qquad b\le K(l,c),\qquad a\le K(-v,b).
$$
In particular a single maximum always comes from $3456210$ or $3456120$.

**Sharpness at every ratio below the threshold down to 2.46.** Fix $2.46\le C<C_*$. Let $t_0$ solve $l(C,1,1,t_0)=1$. At this point write $z_0=K_{t_0}(K_{t_0}(k,1),1)$, so $0<z_0<1$. Choose small $\varepsilon>0$, set $p=\sqrt{t_0-\varepsilon}$, and take abilities
$$
 p\left(z_0,1-4\varepsilon^2,1-3\varepsilon^2,
        1-2\varepsilon^2,1-\varepsilon^2,1,C\right).
$$
They are strictly ordered, with $pC<1$. By (5), $1-l$ is positive of order $\varepsilon$. Both orders therefore have informative first two suffix votes on the tied history, even after confirmation, since $K(l,c)\le(l+c)/2<b$. The final vote there is informative on opposite pairs. On the 3–1 path the final gain is a squared positive part with zero first derivative at the limit. As in the [limiting proof](../sharp/README.md), integrate the pair exchange derivative along the segment joining the two orders. After dividing by their ability gap, the conditional difference $\Delta G-R\Delta N$ tends to $\phi(C)<0$. Hence $3456120$ wins strictly, and the tie classification makes it unique. This proves sharpness. The [diagnostics](check.py) test both rational endpoints of the root bracket against all 5,040 orders and exercise copying thresholds. They are separate from the two coefficient checks.
