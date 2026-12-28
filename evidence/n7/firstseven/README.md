# Increasing first pair with seven informative positions allowed

**Theorem.** Suppose $p=a_6$ and $C=a_7/p\ge2$. Every maximizing seven-voter order has a strictly increasing first pair. The proof of this exchange is analytical once the strongest voter is fourth. The [position theorem](../third/README.md) uses an integer certificate for $2\le C<12/5$ outside the [hand](../weakfive/wedge.md) [regions](../weakfive/fourth.md).

More precisely take any order $Y,XY,z,C,c,d,e$ in units of $p$ with $0<X<1$, $d>e$. An order with the first pair reversed strictly improves it, possibly after also sorting the suffix in descending order. This conditional alternative is essential to the argument. Convexity after two agreeing votes can [fail](../agreeseven/README.md) for $c<d$ at a copying threshold. The proof locates that threshold outside the comparison interval whenever the suffix needs to be retained.

## 1. Two continuation values

Put $t=p^2<1/C^2\le1/4$. All abilities other than $C$ are at most one. At signed prior $v$ toward a possible vote of ability $w>|v|$, let
$$
 D(v,w)=2+tv(w-v),\qquad K(v,w)=(w+v)/D(v,w),\qquad
 P(v,w)=(w+v)D(v,w)/(4w).
$$
At $v\ge w$ put $K(v,w)=v$, $P(v,w)=1$. Omit all zero-mass terms. Use $T_z$ for posterior averaging and $g(w,v)=(w-v)_+^2/(4w)$ for normalized gain at magnitude $v$. Scale the value by $4C[(\rho-1/2)/p-C/4]$ using the [gain identity](../opening/README.md).

Let $A(v),E(v)$ be the scaled expected values after two ballots at magnitude $v$, for agreement and split. Agreement favors the leader. The remaining list is $z,C,c,d,e$. At magnitude $u$ after $z$, confirmation by $C$ leaves magnitude at least one. On dissent the new magnitude and scaled weight are
$$
 k(u)=(C-u)/D(-u,C),\qquad W(u)=(C-u)D(-u,C).
$$
After $C$ the tally on dissent is 3–1 favoring the trailer after unanimity, 3–1 favoring the leader after agreement then third-vote dissent, and 2–2 after a split. In these descriptions “favoring” refers to the posterior.

Set $H=K(k,c)$, $I=WP(k,c)$, $L=K(-k,c)$, $B=WP(-k,c)$, taking $B=L=0$ when $k\ge c$. Write
$$
 M_\pm(v)=g(d,v)+P(\pm v,d)g(e,K(\pm v,d)),\qquad
 G=Wg(c,k),\qquad J=G+I M_+(H),\qquad N=B M_+(L).
$$
$M_+$ counts the last gain on confirmation, $M_-$ on dissent. Both vanish at $v\ge d$. We have $M_-\ge M_+$. Indeed if the confirmation gain is positive, the ratio of the added terms is largest for $M_+$ relative to $M_-$ when $e$ increases to $d$. There this ratio is
$$
 \frac{d-v}{d+v}\frac{D(-v,d)}{D(v,d)}
 \left(\frac{1+tdv}{1-tdv}\right)^2\le1
$$
since $tdv\le (v/d)/4$ and $(1-s)(1+s/4)^2\le(1+s)(1-s/4)^2$ for $0\le s\le1$.

Accordingly, the three continuations before $C$ are
$$
 u^2+J(u),\qquad u^2+G(u)+N(u),\qquad
 u^2+G(u)+I M_-(H)+B M_-(L)\ge u^2+J(u)+N(u)
$$
respectively. For $p_v=P(v,z)$, $q_v=1-p_v$, $r_v=K(v,z)$ and $s_v=K(-v,z)$, average over vote three to obtain
$$
 A(v)\le T_z(u^2+J)(v)+q_vN(s_v),\qquad
 E(v)\ge T_z(u^2+J)(v)+p_vN(r_v)+q_vN(s_v). \tag{1}
$$
In particular $A\le E$. The [split lemma](../splitseven/README.md) shows that $E$ is strictly increasing and
$$
 E(b)-E(f)\ge .554(b^2-f^2)\qquad(0\le f<b\le .4). \tag{2}
$$
All finite decimals denote exact rationals.

## 2. Curvature of the unanimous continuation

We show that $(21/64)u^2-J(u)$ is convex and nondecreasing for $0\le u\le .7$. This allows $c$ in any rank among the final three.

Write $J=W S(k)$, where $S$ is the gain along successive confirmations of $c,d,e$. In particular $S$ is built recursively from zero by the operation
$$
 S(v)=g(w,v)+P(v,w)S_{\rm next}(K(v,w)).
$$
Throughout a live suffix
$$
 1>v\ge k\ge \frac{.65}{1-.945t}.
$$
Indeed $k$ is smallest at $u=.7,C=2$. On a confirmation with $.65\le v<w\le1$,
$$
 \tfrac12\le K_v\le(1+t)/2,\qquad 0<P_v/P\le1/(2v),
$$
using $K_v=1/2+[t(3v^2-w^2)-t^2v^2(w-v)^2/2]/D^2$. Each positive summand of $S$ consists of at most two previous probabilities and one gain. The derivative of the final incoming magnitude is at least $1/4$, while the log derivatives of the preceding probabilities sum to at most $(1+.625)/(2v)$, also if there are copies. Thus
$$
 -S'(v)\ge \left[\frac{1}{2(1-v)}-\frac{13}{16v}\right]S(v)
 \ge \frac{4.2t}{2-4.2t}S(v). \tag{3}
$$
For the last step insert $.65/(1-.945t)$ for $v$. Equivalently after multiplication by $v(1-v)$ it suffices that
$$
 (21v-13)/16\ge .2275\cdot 4.2t/(2-4.2t).
$$
Clearing the two denominators reduces this to $13/160+.4095t-2.321865t^2\ge0$, true by concavity and the endpoints. The same estimates apply to shorter lists.

At an active step, $P''\le0$ and $2P'K'+PK''=(PK)''-P''K>0$, using $PK=(w+v)^2/(4w)$. Thus $S''(v)\le1/(2w)+P(K')^2 S_{\rm next}''(K)$. A copy just skips the step. Multiplying by $v\le K$ and iterating gives
$$
 v S''(v)\le(1+l+l^2)/2,\qquad l=(1+t)^2/4.
$$
The only possible nonzero derivative jump of $S$ is at $v=c$ with $c<d$. There the right derivative minus left derivative is
$$
 \frac{1-tc^2}{2}\left[M_+'(c)-M_+(c)/c\right]\le0.
$$
This uses $P_v(c,c)=(1-tc^2)/(2c)$ from the active side. At $d$ the remaining voter is weaker, so the gain meets zero with zero slope.

Since $W''=6tu$, $Wk=(C-u)^2$ and $W(k')^2=k[1-t(C+2u)k]^2$, on every smooth active piece
$$
 J''=6tuS+(2-6tuk)S'+W(k')^2 S''
 \le(1-1.3t)^2(1+l+l^2)/2\le21/32.
$$
Use (3) to drop the first two terms. The final bound follows by differentiation since $l'(1+2l)<1.12$. Derivative jumps of $J$ are nonpositive even under the decreasing change of variable $k(u)$. As $J(0)=J'_+(0)=0$, the claimed convexity and monotonicity follow.

For $0\le v\le.4$ the magnitudes after $z$ are at most $.7$. Extend the convex difference linearly beyond this interval of magnitudes and evenly to signed biases. [Observation preserves convexity](../opening/README.md). Consequently for $0<b<a\le .4$,
$$
 T_z(u^2+J)(a)-T_z(u^2+J)(b)
 \le(85/64)\,[T_z(u^2)(a)-T_z(u^2)(b)] . \tag{4}
$$
The [one-step moment](../moment/README.md) in brackets is at most $a^2-b^2$, and at most $.76(a^2-b^2)$ when $z>a$.

## 3. The extra dissent term

For $0<b<a\le .4$, we claim
$$
 A(a)-E(b)\le(85/64)(a^2-b^2). \tag{5}
$$
When $z\le a$ this follows at once from (1) and (4) since $q_a=0$. Suppose $z>a$. We bound the residual
$$
 q_a N(s_a)-q_b N(s_b)-p_b N(r_b).
$$
It suffices to do so when $N(s_a)>0$. Then $c>k(s_a)$ and the $c$ vote stays active up to $r_b\le .7$. We use two estimates.

* The [six-observation weight bounds](../sixlead/all.md) give $B(s_a)\le \min(B(s_b),B(r_b))$, $0\le L'\le3/8$ and $B(s_a)\le4L(s_a)<4d$. These estimates require only $k<c$ on the interval, regardless of $d$. Indeed $4cB=W(c-k)[2-tk(c+k)]$. With $D_0=2-tk(c+k)$,
$$
 4cB'\ge D_0(1-2u+3u^2/4),
$$
as in the split estimate. This proves increase to $2/3$. Since $s_a\le s_b\le.5$, even a decrease after $2/3$ is covered by integrating from $.5$ to $.6$ using $D_0\ge1.5$ and the bracket at least $.07$, then to $.7$ using $D_0\le2$ and the bracket at least $-.0325$. The remaining bounds follow from $W\le4k$, $L=(c-k)/D_0$ and $0\le -k'\le1/2$, $K_v(-k,c)\le3/4$.
* $F(v)=\sqrt{M_+(v)}$ is nonincreasing and Lipschitz with constant $1.2/(2\sqrt d)$. For $v<d$ write $h=K(v,d)$. The positive term $P_v(v,d)g(e,h)$ in $M_+'$ is at most $(2+t)(d-v)^2/(16d^2)$, less than the loss $(d-v)/(2d)$ from the first gain. For the negative derivative of $F$, drop the derivative of the probability and apply Cauchy–Schwarz to the two square roots. The resulting bound is
$$
 -F'\le\frac{1}{2\sqrt d}
 \sqrt{1+\mathbf1_{e>h}P(v,d)K_v(v,d)^2d/e}.
$$
Indeed on $e>h$ we have $P(v,d)d/e\le D(v,d)^2/4\le (2+1/16)^2/4$ and $K_v\le.625$. This gives the claimed bound, including the join to zero at $d$.

Write $w=F(L(s_b))$, $l=F(L(s_a))-w$ and $j=w-F(L(r_b))$, all nonnegative. As $p_b\ge q_b\ge q_a$ and $q_a\le1/2$, the residual is at most
$$
 q_a B(s_a)[(w+l)^2-w^2-(w-j)^2]
 \le4d\,l(l+j),
$$
by completing the square. For $v\le.4$ and $v<z$, both $|s'_v|,r'_v$ are at most $.55$ by the derivative formula in §2, and $r_0=s_0$. Therefore
$$
 l\le\frac{1.2}{2\sqrt d}\frac38\cdot.55(a-b),\qquad
 l+j\le\frac{1.2}{2\sqrt d}\frac38\cdot.55(a+b).
$$
Now $.76(85/64)+(1.2\cdot3\cdot.55/8)^2<85/64$. Combining the residual bound with (4) proves (5).

## 4. Sorting the first two votes

For the ascending pair $XY,Y$ let $P$ denote the agreement probability, $U,b$ the magnitudes on agreement and split. For the original descending pair write $Q,V,f$. If $X\le1/2$, use $Q=1,V=Y/2$ and omit $f$. Define
$$
 \delta=Q-P,\qquad a=(QV-PU)/\delta,\qquad R=(1-Q)/\delta.
$$
The [opening identities](../moment/README.md) give $\delta>0$, $a<V<U\le3Y/4\le3/4$. For $X>1/2$ they give
$$
 \frac{f}{Y}=\frac{2(2X-1)}{8-tY^2(2X+1)}\le\frac8{29}<\frac7{24}\le
 \frac aY=\frac{2(X^2+X+1)}{(1+X)[8-tY^2(1+X^2)]}\le.4 ,
 \quad b>f.
$$
If $X\le1/2$ then $0<a<b$ by $PU=Y(1+X/2)^2/4<Y/2$ and $PU+(1-P)b=Y/2+YX^2/8$.

We require only that $A$ be convex on $[a,U]$. The [agreement lemma](../agreeseven/README.md) gives this if $c>d$, or if $X>1/2$ and $c<d$ with $c>k(r_f)$, since $k(r_v)$ decreases in $v$ and $a>f$. In all remaining cases with $c<d$, first sort the suffix in descending order. Indeed on ties after four votes, $c$ always copies. When the first two voted together, reaching a tie requires confirmation by $C$, and after a split the magnitude before $C$ is at most $r_f$. Thus [conditional suffix dominance](../suffix/README.md) guarantees no loss, including at equality. Use this same sorted suffix with both first-pair orders.

By $QV=PU+\delta a$, Jensen bounds the scaled improvement from reversing the opening pair divided by $\delta$ below by
$$
 E(b)-A(a)+R[E(b)-E(f)] .
$$
For $b\ge a$ this is strictly positive by $A\le E$ and strict increase of $E$, since $R=0$ requires $b>a$. Otherwise the [opening inequalities](../moment/README.md) give $a/b\le3/2$ and
$$
 R(b^2-f^2)\ge6b(a-b)\ge(12/5)(a^2-b^2).
$$
By (2) and (5) the improvement is strict since $.554(12/5)>85/64$. Finally any order ending with an increasing last pair admits its [reversal without loss](../suffix/README.md). Hence all maximizing orders with $C$ fourth open with an increasing pair, including every tie.

The [exact checks](check.py) compare the proposed fixed alternatives and test the secants. They are independent of the analytical comparison.

