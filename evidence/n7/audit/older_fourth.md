# Ordered openings and the two older thresholds

The [ordered prefix](../ordered/README.md) uses the earlier strongest-position exclusions independently of [wedge](../weakfive/wedge.md) and [fourth](../weakfive/fourth.md). This gives shorter checks of both hypotheses used in [smallpair](../smallpair/README.md) and [three](../three/README.md). The [uniform-tie criterion](weak_ties.md) implies the fourth-ability test, but projects to $8C\ge4+19H$ on eliminating $Q$, too strong for the opening test.

## Replacing an omission

Use $p=a_6,t=p^2,C=a_7/p\ge2,H=a_5/p,Q=a_4/p$, with $C\ge1/2+17H/8$, and $h=\max(H,12/17)$. Write $x<y,1,C$ for a maximizing prefix and $b$ for the largest omitted ability, all of $x,y,b$ at most $h$. Use the [normalized kernel](observation7.md) $D=2+tv(w-v), K=(w+v)/D, P=(w+v)D/(4w)$ on active votes. The rescaled score is $F+R$, with $F$ the second moment just before $C$, $R$ the later gains weighted by $4C$. Confirmation by $C$ leaves at least one. Dissent at magnitude $u$ leaves $k=K(-u,C)$, weight $W=kD(-u,C)^2\le4k$.

**Moment.** Along ordered triples the first two squared-coordinate slopes exceed $.118$. Indeed for $X=x^2,Y=y^2$, one-step squared moment $H_B(s)$ and $U,m=K(\pm x/2,y)$, the [moment inequalities](moment.md) give
$$
 F_X\ge(3-t)^2/64,\qquad F_Y\ge (3-t)(1-t/4)/16-t(1+9/16)/32.
$$
For $X$, use $H'_1(m^2)$ on the positive secant and positive $U$ terms, retaining the negative $m$ term exactly. For $Y$, bound both positive magnitude slopes below by $(3-t)/4$ and charge the slope range $t(1+9/16)/4$ on $|P_Y|(U^2-m^2)\le1/8$. This uses $|P_Y|\le x/(8y^3),U\le y$. The same estimates apply for a general sorted triple, as does $F_Z\ge(1-tU^2)/4$ for the largest squared coordinate. Equalities follow by continuity.

**Splits.** All histories have $u\le d=1/2+3h/8$, $k\ge7h/8$. Third dissent gives $u\le1/2$, hence no gain. After a split $m\le(y-x/2)/2+.2t$ by subtraction ($D\ge2-.75t$), so confirmation leaves $u\le1/2+h/4-x/8+.1t$. At $u>1/2$ the correction $tu(C^2-u^2)/4$ to $(C-u)/2$ exceeds $.05t$. Thus $k\ge(15h+x)/16$ on this history. With split probability at most $1/2$,
$$
 R_S\le(7/16)b[b-(15h+x)/16]_+\le (7/256)h(b-x)_+.
$$
Indeed even without stopping the normalized gain at $k<b$ is at most $b(1-s)[2-9(1+s)/16]/4$ for $s=k/b$, by the three-observation bound in [early](../late/early.md). Multiplication by $4k$ gives the claim since $s(23-9s)\le14$.

**Unanimity.** If any suffix gain is possible, $K(-d,C)<h$ implies $t<1/[4d(C+d)]<.12$. On unanimity only confirmations after dissent by $C$ keep the election live. Descending suffix order maximizes this contribution by [trailer sorting](suffix_all.md). Its value is $P(x/2,y)P(U,1)J(u)$, where $J=WG(k)$ and $G$ sums the three gains weighted by preceding confirmation probabilities. Each active confirmation raises the magnitude by at least $.42$ of the gap since $(1-tv^2)/D\ge .88/2.03$. Copies preclude further gains. Thus
$$
 J\le1.58(b-7h/8)_+^2,
$$
by $4k g(w,v)\le(w-v)^2$ and $1+.58^2+.58^4<1.58$.

On active descending branches $7h/8\le v<w\le h$, one has $1/2\le K_v\le1$ and $0<P_v/P\le1$. Subtracting $D^2/2$ from the numerator of $K_v$ gives $t(3v^2-w^2)-t^2v^2(w-v)^2/2\ge0$. The probability bound follows from $1/(w+v)+t(w-2v)/D$. A positive summand of $G$ after $j\le2$ confirmations has logarithmic derivative in $k$ at most
$$
 2-(16/h)(.5/.58)^j<-9.
$$
For $k<h$ we have $C<2+u\le23/8$, giving $-k'=(1-t(C+2u)k)/D(-u,C)>.22$ and $-W'/W=1/(C-u)+t(C+2u)/D(-u,C)<1.3$. Consequently $J$ is nondecreasing in $u$. Also $J_{w^2}\le W(1-v^2/w^2)/(8w)\le15/128$ for each suffix ability. Raising it increases the next magnitude and decreases the confirmation probability, so later terms contribute at most zero. These piecewise comparisons extend continuously at copying and reordering boundaries.

**Sorted substitution.** A missing stronger voter means $b>x$. Replace $x$ by $b$ and put $x$ in the descending suffix. The moment gain exceeds $.118(b^2-x^2)$. If there was no positive gain after $C$ we are done. For $x\le.75h$, divide the old unanimous and split bounds by $b^2-x^2$. They are at most $1.58/[64(1-.75^2)]$ and $(7/256)/(15/16)$ respectively, together below $.087$. The first quotient increases with $b$ where positive, and the second requires $b>15h/16$.

For $x>.75h$ first lower $b$ to $x$ in the suffix, maintaining descending order. The probability of the first agreement is at most $.75(1+t/8)<.78$. Now increase the smaller opening ability until reaching $b$ or $y$. If $b>y$, continue by increasing the larger from $y$ to $b$, maintaining sorted order throughout. The unanimous magnitudes and second confirmation probability increase. Only the first agreement probability can cost, at rate at most $1/(8y^2)$ per squared increment in the larger coordinate. Including the original split, total cost divided by $b^2-x^2$ is at most
$$
 .78(15/128)+1.58/[64\cdot8(.75)^2]+(7/256)/1.5 <.116<.118 .
$$
The new split contribution may be discarded. Thus $x=Q,y=H$. Here $b<x$, so there is no split gain. Adjacent trailer sorting is strict precisely when the smaller member learns. Moving rank 2 first then sorting the last pair yields all six suffixes at $k\ge a_2/p$, the three $021,201,210$ at $a_1/p\le k<a_2/p$, and otherwise $201,210$ or just $210$ according as $K(k,a_3/p)\ge a_1/p$ or not. At the lower boundary of the wedge, equality still excludes split gains. Strictly below it, the history $+--+$ with the weaker abilities tending to $H$ and $p\downarrow0$ gives $k\to(C-1/2-H/8)/2<H$.

## Fourth-ability threshold

Project $8C\ge4+2H+17Q$ over $Q<H<1$. The supremum gives $8C\ge6+17Q$. If this fails choose $H$ sufficiently near one and use the [strict limiting witness](weak_ties.md). Thus the $Q\le10/17$ clause holds throughout $C\ge2$. The separate wedge proof above handles $H\le12/17$.

### Independent check of the older direct route

[Exact reconstruction](older_fourth.py) addresses [fourth](../weakfive/fourth.md) separately. Here $q=\max(Q,10/17)$. For $C\ge5/2$ use [the large opening](opening_ratio.md), and for $H\le q+2/17$ use the wedge just proved. The suffix then copies because $u\le3/4+q/8$. Otherwise $q\le14/17$, $C\ge3/4+17q/8$, $q/C\le28/85$.

* For one missing member $b$ of $\{1,H\}$ all preceding weaker voters copy at $k\ge i>q$. After confirmation no later gain is possible. For dissent with $m=3,2,0$ weaker voters left, the unrestricted bound at zero gives $\lambda=23/32,5/8,0$ in units $q/2$. Bound the residual by $i(1-i/b)_+(b-i+\lambda q)_+$ using $W\le4k$ and $i>1/2$. Divide by $(b^2-q^2)/(1-q^2)$ and increase $b$ to one. For $\lambda>0$ the factors $(b-i)/(b^2-q^2)$ and $1-(i-\lambda q)/b$ increase since $2i\ge1+q^2$. For $\lambda=0$ the checked derivative numerator after canceling $b-i$ equals $(b-i)(2ib-b^2+i^2)+(i^2-q^2)(b+i)>0$. Adding $(i-c)^2$ to $i(1-i)$ and taking the positive part gives the specified tangent.
* Third place with one missing uses insertion before the retained member after sorting the pair. Convex propagation multiplies the inserted moment increment by at least $(3-t)/4$. With both missing, append the unit and raise the second sorted voter, using the same moment bounds. Lower the unrestricted tail scale to zero by Jensen on the two posterior magnitudes of fixed mean. Its convex remaining gain $G$ vanishes above one, so $kG(k)$ decreases above $1/2$ by the chord to one. If $H$ learns first the residual margin is concave in $H$ on $[i,1]$. Otherwise use one first and split at $(1+i)/2$, including $H=i$ in the copying case.
* Fourth place with both missing raises the largest sorted coordinate first. The input to that step is at most $3q/4$. The unanimous bound contracts active gaps by at least $.36$, and nonunanimity uses the unrestricted estimate above with $b=1$. Unanimity has mass at least $1/4$, even with copying. The larger bound is the nonunanimous one by concavity of their difference. With one missing, replacing the smallest $\ell$ by $b$ increases the first squared coordinate by $w^2-\ell^2$ and the last two together by $b^2-w^2$, for the other weak voter $w$. For $\ell\le .8q$ the extra increment over the basic bound is at least $.118(q^2-\ell^2)$ before normalization. For the split followed by confirmation, use $u\le1/2+q/4-\ell/8+.1t$ by maximizing the linear average over placements of the one strong voter. The split probability is at most $1/2-\ell/4$. Unanimity permits no gain after dissent by $b$, since it supplies the original leader’s fourth ballot whenever still live.
* All lower envelopes used at corners are separately concave. Each tangent product is separately convex because both clipped factors are nonnegative, decreasing and convex in each coordinate. Allocate $1/4$ to unanimity, up to the split cap to any of the three histories, and the rest to either nonsplit type. The checker enumerates all six allocations at each corner and both choices of the $\ell$ bound. Including the two-missing and third-place comparisons gives 62 strict rational margins, smallest $16929/18496000$. These supplement the replay of [fourth_bounds.py](../weakfive/fourth_bounds.py).
