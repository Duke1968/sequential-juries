# The optimal opening for $a_7\ge5a_6/2$

**Theorem.** Every optimum begins $3456$ in zero-based ranks. For the maximum compare only $3456210$, $3456120$ and $3456021$ by [last-pair sorting](../suffix/README.md). A suffix ties precisely when it attains this maximum, so at most six scores recover every tie. The [suffix refinement](../descending/README.md) gives the maximum and all ties without comparing scores. No numerical tests enter the opening proof.

Use the [position theorem](../late/early.md) to fix the strongest voter fourth. It suffices to treat $5/2\le C=a_7/a_6\le21/8$. Use the normalization and gain formulas of the [larger-gap proof](../late/quarter.md). Divide all abilities and biases by $a_6$, put $t=a_6^2$, and write $x,y,d$ for the opening triple and $b$ for the largest suffix ability. For $|v|<w$ set
$$
 D=2+t v(w-v),\quad P(v,w)=\frac{(w+v)D}{4w},\quad K(v,w)=\frac{w+v}{D},\quad
 g(w,v)=\frac{(w-v)_+^2}{4w}\quad (v\ge0).
$$
At copying keep the bias unchanged. The scaled objective is $F+R$, the mean squared bias after the triple plus $4C$ times the normalized expected gains after $C$. The [moment theorem](../moment/README.md) and [observation monotonicity](../opening/README.md) with $C$ appended uniquely maximize $F$ at $345$. Hence a competing optimal opening needs $R>0$.

Up to reflection only $+++-$ and $+--+$ can leave a gain, as explained [here](../late/quarter.md). The strongest must dissent from magnitude $u\le7/8$, leaving $k=K(-u,C)\ge13/16$. Positive gain requires $k<b\le1$, giving $u>1/2$ and
$$
 t<\frac{u-1/2}{u(5/2+u)}\le\frac{3/8}{(7/8)(27/8)}<.127.
$$
All following bounds assume $t<.127$. All decimals denote exact rationals. The factor multiplying conditional suffix gain is
$$
 W(u)=4C P(-u,C)=(C-u)[2-tu(C+u)]\le 4k.
$$

## 1. Moment slopes

Write $X=x^2,Y=y^2,Z=d^2$, $U=K(x/2,y)$, $m=K(-x/2,y)$, $P=P(x/2,y)$, $Q=1-P$. For either a sorted triple or $\ell=\min(x,y,d)>.77$, all opening votes are informative. Use $H_B(s)=h_{tB}(ts)/t$ as in the [larger-gap proof](../late/quarter.md), so
$$
 T=PU^2+Qm^2=H_Y(X/4),\qquad F=P H_Z(U^2)+Q H_Z(m^2).
$$
On $0\le s\le B\le1$, the [one-step bounds](../moment/README.md) give
$$
 (3-t)/4\le H'_B(s)\le(3+ts)/4,\qquad
 (1-ts)/4\le\partial_B H_B(s)\le1/4,\qquad
 0\le H''_B(s)\le\frac{2t(17+4t)}{(4-t)^3}\le.603t .
$$
Set $L=H'_Z(U^2),\ \delta=L-H'_Z(m^2)\le .34t$. By bounding the secant of $H_Z$ between its endpoint slopes,
$$
 F_X\ge (3-t)T_X/4\ge (3-t)^2/64>.1289 ,
$$
since the only negative contribution in $T_X$ is from $m_X$. Also
$$
 F_Y\ge(3-t)T_Y/4-\delta |P_Y|(U^2-m^2)>.1289,\qquad
 F_Z\ge(1-9t/16)/4,
$$
using $T_Y\ge(1-t/4)/4$, $|P_Y|\le x/(8y^3)$ and $U\le y$.

If $\ell>.77$, the same secant comparison gives
$$
 F_Y-F_X\ge L(T_Y-T_X)
  -\delta[2Qm(m_Y+|m_X|)+P_X(U^2-m^2)]>.027.
$$
Indeed $L>.718$, $T_Y-T_X\ge(1-t/4)/4-(3+t/4)/16>.0525$, $Q\le.3075$, $m\le.324$, $m_Y\le.36$, $|m_X|\le.165$, $P_X\le.225$. Here $0<K_v(-x/2,y)\le.506$ follows from
$$
 K_v(v,w)=\tfrac12+
 \frac{t(3v^2-w^2)-t^2v^2(w-v)^2/2}{D^2},
 \qquad K_w(v,w)=2(1-tv^2)/D^2 .
$$
For the last two coordinates,
$$
 F_Z-F_Y\ge(1-9t/16)/4-(3+9t/16)/16-.34t/(8\cdot.77)
 > .0625-.232t .
$$

## 2. Excluding weak openings

Denote the two contributions by $R_U$ and $R_S$, from unanimity and a split respectively. At unanimity, use the descending suffix by the [suffix lemma](../suffix/README.md). The next bias along confirmations rises from $v$ to at least $v+.42(w-v)$ at any informative ability $w$. Thus the conditional gain from three votes is at most
$$
 (1+.58^2+.58^4)(b-k)^2/(4b)\quad(k<b).
$$
Induct on the length using that the full gain bound is maximized at an endpoint $w=v,b$. The current gain $g(w,v)$ is convex in $w$, and the remaining bound with next gap at most $b-v-.42(w-v)$ is also convex. The endpoints prove the assertion, ignoring path probabilities. Since $u\le 3/4+\ell/8$ on unanimity, even with copies, $k\ge L_0=13/16+(1-\ell)/16$. Consequently
$$
 R_U\le1.45 L_0(b-L_0)_+^2/b
$$
by decreasing $k$ to $L_0$.

On the split path $x/2<y$ and $m\le K(-x/2,1)\le q+.2t$, with $q=1/2-\ell/4$. Since positive gain requires $u>1/2$, the third vote must be informative and $u\le(d+m)/2$. Thus
$$
 k\ge(C-u)/2+t u(C^2-u^2)/4\ge L_1+(1-d)/4,\qquad L_1=7/8+\ell/16 .
$$
By the [three-vote bound](../late/early.md) with remaining abilities raised to $b$, the conditional contribution is at most $.875 b(b-k)_+$. The first two split with probability at most $q$. Using $m\le 2q/(2-.75t)\le1.051q$, we have $P(m,d)\le.508(1+1.051q/d)$. The product $(b-L_1-(1-d)/4)_+(1+1.051q/d)$ increases in $d$ since $b-L_1<1/4$. Thus
$$
 R_S\le.875q\cdot.508(1+1.051q)b(b-L_1)_+ .
$$

Suppose $\ell\le.77$. Sort and then replace $\ell$ by $b>13/16$, continuously sorting. By §1 this raises $F$ by at least $.1289(b^2-\ell^2)$. The two upper bounds divided by $b^2-\ell^2$ increase with $b$ through one. For the second use $L_1>\ell$, and for the first use $2/(b-L_0)-1/b\ge2/(b-\ell)$ since $L_0-\ell\ge(b-L_0)(b-\ell)/(2b)$ here. At $b=1$ the bounds sum to less than $.1289(1-\ell^2)$ by checking the endpoints $\ell=0,.77$ since the upper bounds are convex in $\ell$. This excludes these rivals.

## 3. Suffix calculus

Now $\ell>.77$. Write
$$
 u=K(U,d),\quad s=K(m,d),\quad k=K(-u,C),\quad l=K(-s,C),
 \quad A=P P(U,d),\quad B=Q P(m,d).
$$
For a fixed suffix, let $G(k)$ denote the conditional gain on the 3–1 path and $N(l)$ that on the tied path. Then
$$
 R=A J(u)+B I(s),\quad J(u)=W(u)G(k),\quad I(s)=W(s)N(l).
$$
By §2, $J\le 1.45(13/16)(3/16)^2<.042$ and $I\le .875(1-l)_+$. Also, by applying the preceding $k$ bounds to these histories,
$$
 k\ge 13/16+(1-d)/4+(1-y)/8+(1-x)/16+.97t,\qquad
 l\ge 7/8+x/16+.7t>.923+.7t . \tag{3}
$$
For the first, use $u\le u_0=d/2+y/4+x/8$ and $u_0((5/2)^2-u_0^2)/4>.97$. The second follows from $m\le (1-x/2)/2+.1t$ and $s>1/2$ when active, using $x/2\ge.385$. When $s\le1/2$, $l\ge K(-1/2,5/2)\ge1+.75t$.

**Monotonicity of $J$.** As in the [larger-gap proof](../late/quarter.md), every term of $G$ is a gain on a path of confirmations. Even for an unsorted suffix, a copy preserves magnitude and probability with derivatives one and zero respectively. At $13/16\le v<w\le1$, $.5\le K_v\le.565$ and $P_v/P\le.69$ by differentiation. The logarithmic derivative of each positive term in $k$ is at most
$$
 .69(1+.565)-.5/(1-k).
$$
With two previous votes this holds when both are active. With a copy there are fewer probability factors and the loss derivative is larger in magnitude. On the active range, $2-tu(C+u)>C-u\ge13/8$, so
$$
 -k'(u)=\frac{1-tk(C+2u)}{2-tu(C+u)}\ge .5-2.19t,
 \qquad -W'(u)/W(u)\le .616+2.70t .
$$
Since $k\ge K(-7/8,5/2)\ge13/16+1.19t$, the product
$$
 (.5-2.19t)[.5-1.08(3/16-1.19t)]>(.616+2.70t)(3/16-1.19t)
$$
by expansion (the difference has positive constant and linear coefficients, and is positive at $.127$). Thus $J$ is nondecreasing, including at copying thresholds by continuity.

**Bounds for $I$.** Take suffix $w,h,j$. It suffices that $h\ge j$ or $h\ge.77$, as will hold below. Put
$$
 H(v)=g(h,v)+P(-v,h)g(j,K(-v,h))\quad(v<h),\qquad H(v)=0\quad(v\ge h).
$$
This is the two-vote gain when the leader is favored. For $v<h$,
$$
 -.68\le H'(v)\le-.7(h-v)/(2h).
$$
Indeed $0<K_v(-v,h)\le.60$ by the derivative formula, $P(-v,h)\le(h-v)/(2h)$, and $|g_v|\le1/2$. For the lower bound use $P_v(-v,h)j/4\le(2+.127)/(16\cdot.77)$. In particular $H\le9/32$ by raising both abilities to one at zero or maximizing $h/4+g(j,h/2)/2$. For $v\ge.923$ we have
$$
 -.175\le H'(v)\le -10H(v)
$$
since $P_v(-v,h)/P(-v,h)\ge1/(h-v)$, and the gain slope left after the positive derivative term is at least $.7(h-v)/(2h)$. The lower bound follows from $(1-v)/2+1/(8v)<.175$.

If $l\ge w$, $N(l)=H(l)$. Otherwise write $r=K(l,w), z=K(-l,w), p=P(l,w)$ and $q=1-p$. Then
$$
 N(l)=g(w,l)+p H(r)+q H(z).
$$
Here $p'/p\le .6$, $-q'/q\ge1/(w-l)$, $r'\in[.5,.565]$, $|z'|\le.60$. Therefore $N'\le-4N$. Indeed the confirmation term has logarithmic slope at most $.6-5$ and the adverse derivative from $H(z)$ is at most $.68\cdot .60q$, covered by the slope of $g(w,l)$. Since $l<1$ forces $t<.11$, the displayed bounds for $-k'$ and $-W'/W$ with $u$ replaced by $s$ show $I'\ge0$. Also $-l'(s)\le.5$ and
$$
 I'\le 2l[-N'(l)]\le .077+2\cdot.565\cdot.175+9/32<.56 .
$$
The last estimate uses $p'\le1/(2w)$ and omits positive derivatives in $N$.

**Varying the suffix.** At fixed $s$ the derivative of $I$ in either of the first two suffix abilities is at most $.60$ if the varying ability is at least $.77$, with $h\ge j$ for a varying first ability. For the first voter $w>l$, put $a=l/w$. The derivative is at most
$$
 l(1-a^2)+2a^2 H(z)+4lq H'(z)K_w(-l,w)
$$
by the opposite monotonicities of confirmation probability and magnitude. If $h\le.95$, use $H(0)\le9h/32$ to bound this by $l(1-a^2)+.535a^2\le .60$ (maximize at $w=1,l=.923$). Otherwise $z<.045$ and $H'(z)\le-.3$. Compared with $l(1-a^2)+(9/16)a^2$, the saving is at least
$$
 .3a^2(w-l)+.3\cdot .923\cdot1.74\cdot.43(w-l)>.46(w-l)
$$
using $z\ge(w-l)/2$ and $K_w\ge.43$ on dissent. Thus the derivative is at most $9/16+(.875-.46)(w-l)<.60$.

For a varying $h$ on confirmation, $4l\,\partial_h H(r)\le r(1-r^2/h^2)+r^2/(2h^2)\le .5+(h-r)\le .577$ when $r<h$, zero otherwise. This also covers a copied first vote. On dissent $4l\,\partial_h H(z)\le1+z/(2h^2)\le1.04$. The weighted result is below $.60$ since $q\le.077/2$.

## 4. Sorting

Keep the suffix fixed with its last pair decreasing, which suffices by [last-pair sorting](../suffix/README.md). Exchange inverted adjacent abilities along a line of fixed sum. For all positive opening bias arguments $.44\le K_w\le.5$ and $0<K_v\le.565$, using $v\le.75$. For negative $v=-x/2$, $K_w\le.552$.

If $x>y$, decreasing $x$ and increasing $y$ strictly raises $U,m$ and hence $u,s$. The split probability increases. By §3 the only possible loss is at most
$$
 .042[P_{\rm old}-P_{\rm new}]
 =.042(x^2-y^2)\frac{8-t(x^2+y^2)}{32xy}<.018(x^2-y^2)
$$
which §1 covers.

If $y>d$, decreasing $y$ at unit speed and increasing $d$ raises both $u,s$ because $.44>.565\cdot.552$. Let a dot denote the derivative on this path. Then
$$
 -\dot A\le .84\left[\frac{.75}{2\cdot.77^2}+\frac{2.127}{4\cdot.77}\cdot.5\right]<.83,\qquad
 -\dot B\le .3075\left[\frac{.324}{2\cdot.77^2}+\frac{2.127}{4\cdot.77}\cdot.552\right]+.422\cdot.722<.51.
$$
Use $P\le.84$, $P(m,d)\le.722$, $0<\dot P\le.422$. Hence the loss per unit is at most
$$
 .83\cdot .042+.51\cdot .875(.077-.7t)_+<1.54(.0625-.232t),
$$
checking the two endpoints by convexity of the left side. Section 1 covers it. Repeating gives strict improvement until sorted.

## 5. Replacing an omitted ability

Suppose the sorted opening omits a stronger weak voter, so $b>x$. We may put $b$ first in the suffix or second after $w>l$, with the last pair decreasing. Indeed $w\le l$ permits descending replacement by [conditional dominance](../suffix/README.md) on both histories. Increase $x$ at unit speed, decreasing this original $b$ at unit speed until exchanged. Keep all other voters fixed, even when ranks cross. We prove along this path
$$
 \frac{d}{d\tau}(F+R)>.44(x-b). \tag{4}
$$
The right side integrates to zero. This avoids requiring improvement at every intermediate point.

Let $A=P P(U,d)$, and use $B$ as above. A subscript $x$ holds the suffix fixed. From §3 and $|s_x|\le .506/4$, the cost per unit in $BI(s)$ is bounded above by
$$
 E=.675 B+.055(2-x)|B_x|,
$$
using $K_v(m,d)\le.5$, $1-l\le(2-x)/16$ on the active range. Here $h\ge j$ if $b$ is first, and $h=b\ge.77$ otherwise.

### Unanimity cost

When $b\le k$ the cost in $AJ$ is nonpositive by §3. For $b>k$ the following upper bounds apply.

* If $b$ acts first, its own term is $AWg(b,k)$. Put $z=1-k/b$. Along the exchange,
$$
 -k_x\ge .0625-.33t,\qquad
 \frac{(AW)_x}{AW}\ge .39-.65t .
$$
Indeed $U_x\ge.25-.08t$, $K_v(U,d)\ge.5-.13t$, $u_x\le.125+.11t$ by differentiation. For the second estimate use
$$
 \frac{P_x}{P}\ge1/3-.058t,\quad
 \frac{P_v(U,d)}{P(U,d)}\ge 4/7-.365t,
 \qquad -W'/W\le.616+2.70t .
$$
The gain after the first confirmation can only increase. Its probability $P(k,b)$ increases since $-P_b\ge k(2-2t)/4$ and $P_v|k_x|\le .69\cdot.08$, while the confirmation magnitude decreases. The remaining gain decreases in this magnitude by the same logarithmic argument as in §3. Differentiating the own term thus bounds the cost by
$$
 A k [(1.875+.66t)z-(1+(.39-.65t)b)z^2]. \tag{5}
$$

* If $b$ acts second, the first voter $w$ still exceeds $k$. Indeed $k$ decreases and originally $w>l\ge k$. Thus its confirmation gives magnitude at least $r_0=k+.42(.923-k)_+$. Holding $b$ fixed, increasing $x$ improves $AJ$ by §3. Holding $x$ fixed, varying $b$ affects its own gain and the subsequent opportunity, the latter only reducing the derivative. Hence the cost is at most
$$
 A k (1-r_0^2/b^2)_+. \tag{6}
$$

At fixed $x,y,d,t,C$, the positive expressions (5) and (6) increase in $b$ at rate exceeding $.44$. Indeed $U\ge.5775/(1+.127/8)>.568$, $A\ge .6925\cdot.784$, and the derivative of (5) divided by $A$ is at least
$$
 (13/16)[(1.875-2\cdot1.39\cdot3/16)13/16-.39(3/16)^2]>.88,
$$
while that of (6) is at least $2(13/16)^3$. To establish (4) from $F_x\ge x(3-t)^2/32$ and the cost bounds, it suffices therefore to check zero unanimity cost at $b=.77$ and the bounds at $b=1$.

The zero-cost case holds since $B\le(.5-x/4)\cdot.722$, $|B_x|\le.36$, and
$$
 .2578x-.44(x-.77)>.675(.5-x/4)\cdot.722+.055(2-x)\cdot.36
$$
by checking $x=.77,1$.

### Four scalar endpoints

At $b=1$ each bound (5),(6) is at most
$$
 A(H-.62t),\qquad H=.249-.775[(1-d)/4+(1-y)/8+(1-x)/16].
$$
To check this, divide by $A$. In (5) the coefficient of $t$ at fixed $k$ is at most $.12$. Both constant parts are bounded by $.249-.775(k-13/16)$ on $[13/16,1]$. For (5) use the tangent at $13/16$ to the concave cubic $k(1-k)[1.875-1.39(1-k)]$, whose value is less than $.246$ and slope below $-.79$. For (6) replacing $r_0$ by $.58k+.42\cdot.923$ gives a concave cubic below the same line, by its tangent at $.9$ (slope between $-.778$ and $-.777$, height below $.156$). Apply (3).

It remains to check
$$
 x(3-t)^2/32+.44(1-x)> A(H-.62t)+E . \tag{7}
$$
Use the following upper bounds, with $Q_0=(1-x/(2y))/2$,
$$
 \bar A=\frac{(1+x/(2y))(1+(y+x/2)/(2d))}{4}(1+t/8)^2,\qquad
 S=\tfrac12\left(1+\frac{y-x/2}{(2-.75t)d}\right)(1+t/8),
$$
$$
 B\le Q_0 S,\qquad |B_x|\le D_0=\frac{.25+t/8}{y}S+Q_0(\tfrac1{2d}+t/4)\cdot.253 .
$$
We have $\bar A\ge.546$, $Q_0S\le .223$, $D_0\le .36$. Their relative derivatives in $t$ are at most $.25,.25,.75$ respectively. In the middle estimate use $(y-x/2)/[(2-.75t)d]\le .42$. Consequently the derivative of the majorized right side in (7) is at most
$$
 -.546(.62-.25\cdot.249)+.675\cdot.223\cdot.25+.055\cdot1.23\cdot.36\cdot.75<-.188 ,
$$
so it suffices to set $t=0$.

At zero write $P_0=1-Q_0$, $V=(1+(y+x/2)/(2d))/2$, so $\bar A=P_0V$. The majorant
$$
 P_0 V H+.675Q_0S+.055(2-x)\left[\frac{S}{4y}+\frac{.253Q_0}{2d}\right]
$$
increases in $y$. The transfer of mass from $P_0$ to $Q_0$ helps since $.675S>VH$, the term $P_0V H_y$ exceeds $.052$, and the loss in differentiating $1/(4y)$ is at most $.055\cdot1.23\cdot.722/(4\cdot.77^2)<.021$. Set $y=1$. At fixed $x$, this expression has form $a+bd+c/d$ with $c>0$, hence is convex. At fixed $d$ it is convex in $x$ by the products of nonnegative affine factors with like-signed slopes in each term. Thus it suffices to test four endpoints. The margins in (7) exceed the following lower bounds.

| $x$ | $d=.77$ | $d=1$ |
|---|---:|---:|
| $.77$ | $.029$ | $.028$ |
| $1$ | $.006$ | $.001$ |

This proves (4). All arguments integrate across vote thresholds by continuity and piecewise rationality. The substitution strictly improves the original order. Re-sort the last pair and the opening after each substitution. The sum of the three opening ranks increases at each substitution, so the procedure terminates with $3456$. This proves the theorem.

The [diagnostic script](check.py) tests the corrected directional slope numerically when the largest suffix voter acts first, and checks the prefix condition at six exact inputs.
