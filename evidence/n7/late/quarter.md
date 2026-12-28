# The optimal opening for $a_7\ge21a_6/8$

**Theorem.** If $a_7\ge21a_6/8$, ADO $3456210$ is optimal, and every optimum begins $3456$. A given suffix ties ADO exactly when each inversion removed during descending sorting is an equality in the conditional test below. If $8a_7\ge23a_6$ all six suffixes tie.

**Reduction.** By the [position theorem](early.md) the strongest voter is fourth. Normalize abilities and posterior bias by $p=a_6$, write $C=a_7/p$, $\theta=p^2$ and let $x,y,d$ be the first three normalized abilities in voting order. All weak abilities are at most one. The normalized probability and magnitude for a vote in favor of the side of signed bias $v$ are
$$
 P(v,b)=\frac{(b+v)[2+\theta v(b-v)]}{4b},\qquad
 K(v,b)=\frac{b+v}{2+\theta v(b-v)}
$$
when $|v|<b$. At $|v|\ge b$ use copying.

Let $F$ be the expected normalized squared bias after the first three votes. Our objective, in normalized units, is
$$
 4C\left[(\rho-1/2)/p-C/4\right]=F+R
$$
where $R\ge0$ is the scaled gain after voter $C$. By [moment sorting](../moment/README.md) and strict [observation monotonicity](../opening/README.md) with $C$ appended, the only opening maximizing $F$ is $345$. It suffices to treat an arbitrary rival with $R>0$.

The first three votes leave magnitude $u\le7/8$ by iterating $v\mapsto(1+v)/2$. Confirmation by $C$ leaves magnitude at least $C/2>1$, so the suffix can matter only on dissent. The resulting magnitude is
$$
 k=K(-u,C)\ge(C-u)/2\ge7/8.
$$
For $R>0$ some such $k$ must be below the largest suffix ability $b\le1$. On that history $u>5/8$, $C<23/8$ and
$$
 \theta<\frac{u+2-C}{u(C+u)}
 \le\frac{u-5/8}{u(21/8+u)}<.082 ,
$$
where the middle bound increases up to $u=7/8$. We now show that every optimal opening with positive suffix gain has all three abilities above $.77$.

### Slopes of the opening moment

Use $X=x^2,\ Y=y^2,\ Z=d^2$. For $\theta<.082$, assume either $x\le y\le d$ or $\min(x,y,d)>.77$. In both cases $x/2<y$ and $U=K(x/2,y)<d$. Write $m=K(-x/2,y)$. We claim
$$
 .133\le F_X\le.151,\qquad .1607\le F_Y\le.1995,\qquad F_Z\ge.2295. \tag{1}
$$
Let $H_B(t)=h_{\theta B}(\theta t)/\theta$ be the [one-step second moment](../moment/README.md) in these units. On $0\le t\le B\le1$ its derivatives (from the informative side at equality) satisfy
$$
 .7295\le H'_B\le.7705,\quad
 0\le H''_B\le.048,\quad .2295\le\partial_B H_B\le1/4.
$$
For the first two bounds use §1 of the moment lemma with physical squared ability at most $.082$. In particular $H'_B(0)\ge(3-.082)/4$, $H'_B(B-)=1-(1-\theta B)/4$ and $H''_B\le(.164)(17+.328)/(4-.082)^3$. For the last bound use the explicit derivative $4(1-s)^3/[(2-s)^2-\theta Bs]^2$ with $s=\theta t$, between $(1-s)/4$ and $1/4$.

Put $P=P(x/2,y)$, $Q=1-P$. Then
$$
 T=PU^2+Qm^2=H_Y(X/4),\qquad F=P H_Z(U^2)+Q H_Z(m^2).
$$
In particular $T_X\in[.7295/4,.7705/4]$ and $T_Y\in[.2295,.25]$. For the $X$ derivative, $P$ and $U$ increase while $m$ decreases. Bounding the secant slope between the two endpoint derivatives by convexity gives
$$
 H'_Z(m^2)T_X\le F_X\le H'_Z(U^2)T_X+
 [H'_Z(U^2)-H'_Z(m^2)]Q\,2m|m_X|.
$$
Here $Q\le1/2$, $m\le1/2$, $U\le3/4$, $|m_x|\le.275$ and $U-m\le.55x$. Indeed $K_v\le(2+.041)/(2-.0615)^2<.55$ for $|v|\le x/2$. The error term is at most $.048\cdot.55x\cdot1.25\cdot.5\cdot.275/(2x)<.0023$.
For the $Y$ derivative both endpoints increase and $P$ decreases, giving
$$
 .7295T_Y-.041|P_Y|(U^2-m^2)\le F_Y\le .7705T_Y+.041|P_Y|(U^2-m^2).
$$
Since $|P_Y|\le x/(8y^3)$, $U\le y$ and $x/y\le1/.77$, the error is at most $.041/(8\cdot.77)$. Finally $F_Z$ is a weighted average of the ability derivatives. These estimates imply (1).

### Separating the two types of suffix gain

Write $R\le R_U+R_S$, where $R_U$ bounds the gain from a unanimous triple by playing the descending suffix, and $R_S$ bounds the gain from a split triple. Each includes the probability of reaching its histories and the scaling factor $4C$. These separate upper bounds allow comparison without assuming a history-dependent order.

For each opening history use $u$ for its magnitude and $k=K(-u,C)$. If $k\ge b$ the suffix adds nothing. Suppose $k<b$. Then
$$
 4C P(-u,C)=k[2-\theta u(C+u)]^2\le4k .
$$
If the triple was unanimous the tally after dissent is 3–1 with the trailer favored. Use the descending suffix by [conditional dominance](../suffix/README.md) to bound the conditional gain. Write $G(k)$ for its normalized gain beyond $k/2$. Its terms are indexed by votes on the path of unanimous support for the trailer. Each term is the product of preceding confirmation probabilities times $(w-v)_+^2/(4w)$ at the current ability $w$ and bias $v\ge k$. A dissent decides the verdict. On copying the remaining gains vanish.

At an informative vote $K(v,w)-v=(w-v)(1-\theta v^2)/[2+\theta v(w-v)]\ge.45(w-v)$. With $j$ votes left the gain is thus at most
$$
 \frac{(1-v)^2}{4k}\sum_{i=0}^{j-1}.55^{2i}.
$$
Indeed write $s=(w-v)/(1-v)$, bound the current term by $s^2(1-v)^2/(4k)$ and the next squared gap by $(1-v)^2(1-.45s)^2$. In the induction the resulting convex quadratic in $s$ attains its maximum at an endpoint, giving the claim. Consequently
$$
 J(u)=4C P(-u,C)G(k)\le (1+.55^2+.55^4)(1/8)^2<.0218 .
$$

In particular $R_U\le.0218$. Set $J=0$ when $k\ge b$.

If the first two agreed but the third dissented then $u\le1/2$ and there is no gain. Suppose the first two votes split and some suffix voter can add value after dissent by $C$. Put $\ell=\min(x,y,d)$ and $s=x/2$. The magnitude after two votes satisfies
$$
 m=K(-s,y)\le K(-s,1)=\frac{1-s}{2-\theta s(1+s)}
 \le\frac{1-s}{2}+.2\theta .
$$
The last inequality follows from $s\le1/2$. Thus $u\le(1+m)/2\le3/4-\ell/8+.1\theta$. Since $u>5/8$,
$$
 b>k\ge\frac{C-u}{2}+\frac{\theta u(C+u)(C-u)}4
 \ge\frac{15+\ell}{16} .
$$
By the [three-vote bound](early.md), raising all remaining abilities to one and ignoring stopping, the conditional contribution to $R$ is at most
$$
 R_3(k)=k(1-k)[2-(3/4)^2(1+k)]\le.91(1-k)
$$
because $k[2-(3/4)^2(1+k)]$ increases to $7/8$ on $[0,1]$. The first two split with probability at most $1/2$. Hence whenever split histories can add value, $b>(15+\ell)/16$ and we may use
$$
 R_S=.91(1-\ell)/32<.031(b-\ell). \tag{2}
$$
Otherwise set $R_S=0$.

### Excluding a weak opening

Suppose $\ell\le.77$. First sort the triple to increase $F$ weakly by the moment theorem. Replace $\ell$ by $b>7/8$, continuously sorting. At every stage the moving ability's squared-coordinate derivative is at least $.133$ by (1). Thus the global maximum $F_*$ satisfies
$$
 F_*-F\ge.133(b^2-\ell^2).
$$
If $R_S=0$, this exceeds $.133[(7/8)^2-.77^2]>.0218$. Otherwise $b>15/16$ and
$$
 .133[(15/16)^2-\ell^2]>.0218+.031(1-\ell)
$$
by concavity and evaluation at $\ell=0,.77$. Either way $F_* > F+R$.

### Controlling the unanimous contribution

Now $\min(x,y,d)>.77$. On the unanimous path
$$
 U=K(x/2,y),\qquad u=K(U,d),\qquad R_U=P(x/2,y)P(U,d)\,J(u).
$$
We need two monotonicity estimates.

* $J$ is nondecreasing in $u$ in the range just described. Indeed for any active weak vote on this path, $7/8\le v<w\le1$, and
$$
 .5\le K_v(v,w)\le.55,\qquad 0\le P_v(v,w)/P(v,w)\le.64 .
$$
For the lower derivative bound use $3v^2-w^2\ge\theta v^2(w-v)^2/2$. The others follow by differentiation and $P\ge(1+7/8)/2$. Each positive term of $G$ thus has logarithmic derivative in $k$ at most $.64(1+.55)-2(.5)^2/(1/8)<-3$. Indeed there are at most two preceding confirmation factors and the derivative of the incoming magnitude is at least $.5^2$. Also on the active range
$$
 -k'(u)=\frac{1-\theta k(C+2u)}{2-\theta u(C+u)}>.31,
 \qquad
 -\frac{d}{du}\log P(-u,C)=\frac1{C-u}+\frac{\theta(C+2u)}{2-\theta u(C+u)}<.80 .
$$
These inequalities give the claim. Where $k\ge b$, use $J=0$ and continuity at the threshold.

* When increasing a suffix ability $w$ at fixed opening, the partial derivative of $R_U$ is at most $.84\cdot.206$. Indeed $P(x/2,y)\le(1+.5/.77)(1+.082/8)/2<.84$. The contribution from the voter's own gain has derivative at most $(1-v^2/w^2)/4\le(1-k^2)/4$ before scaling by at most $4k$ in $J$, and $k(1-k^2)\le(7/8)(1-(7/8)^2)<.206$. Its confirmation probability decreases and its confirmation magnitude increases. The remaining conditional gain decreases in that magnitude by the same logarithmic derivative argument. At a copying threshold use continuity. The bound also applies piecewise when sorting after a change of ability.

### Improving the opening

We improve $F+R_U$, reserving a strict margin to cover $R_S$ when necessary. All changes below keep $p$ as the original fixed unit. On the positive range $0\le v\le3/4$, $v<b\le1$, differentiation gives $.45\le K_b\le.5$ and $0<K_v\le.55$. Hold the suffix fixed for the first two exchanges.

* If $x>y$, exchange them along a line of fixed sum. As $x$ decreases and $y$ increases, $U$ increases since $.45>.55/2$. Thus $u$, $P(U,d)$ and $J(u)$ cannot decrease. The possible loss in $R_U$ is at most $.0218(P_{\rm old}-P_{\rm new})$, with
$$
 P_{\rm old}-P_{\rm new}=(x^2-y^2)\frac{8-\theta(x^2+y^2)}{32xy}\le .422(x^2-y^2) .
$$
By (1) the increase in $F$ is at least $(.1607-.151)(x^2-y^2)$, which is larger.

* If $y>d$, exchange those two along a line of fixed sum. As $y$ decreases at unit speed, $U$ decreases at speed at most $.5$. Thus $u$ increases since $.45>.55/2$ and $P(x/2,y)$ increases. The only potential loss comes from $P(U,d)$, whose speed is bounded by
$$
 \frac{2+.082}{4\cdot.75}\cdot.5+\frac{.75}{2\cdot.75^2}<1.1 .
$$
The loss in $R_U$ is at most $1.1\cdot.0218(y-d)$, smaller than the increase $(.2295-.1995)(y^2-d^2)$ in $F$.

Both paths keep $\min(x,y,d)>.77$, so $x/2<y$ and $U<d$. The monotonicity estimate also covers changes from zero to positive $J$. Thus the estimates apply throughout. Repeating these strict improvements sorts the opening.

* If the sorted triple omits one of the three largest weak abilities, exchange $x$ with the largest suffix ability $b>x$. Increase $x$ at unit speed and lower $b$ at unit speed, reordering the suffix as needed. At fixed suffix both opening probabilities, $u$ and $J(u)$ are nondecreasing. The cost in $R_U$ of lowering the suffix ability is at most $.84\cdot.206$ per unit. By (1) the net increase in $F+R_U$ per unit is at least
$$
 .266x-.84\cdot.206\ >\ .031
$$
using $x>.77$. The estimates hold piecewise across order and copying thresholds by continuity.

Sort the opening again after each replacement. Its rank sum increases on replacement, so the process terminates at $345$. If $R_S>0$, then $b>\ell$ and the first replacement already gains more than $.031(b-\ell)$ since the initially sorted first ability is $\ell$. This covers (2). For the target opening the actual descending suffix attains the unanimous contribution and $b<\ell$ excludes any split contribution. Thus every competing opening is strictly worse.

### Ties

For opening $3456$ compute $k$ on the unanimous path followed by dissent. If $k$ is at least the strongest suffix ability, every suffix ties. Otherwise sort any proposed suffix by swapping adjacent inversions. At each swap follow the earlier suffix voters in the current order along the path of unanimous support for the trailer, starting at bias $k$. Update by $K$ on confirmation and retain the bias on copying. This path has positive probability. The [suffix theorem](../suffix/README.md) gives a strict gain precisely when the incoming bias is less than the weaker ability of the swapped pair. The original suffix is optimal exactly when no step gains strictly. The bound $C\ge23/8$ forces $k\ge1$, proving the last assertion.

Equivalently, let $a<b<c$ be the normalized abilities of ranks $0,1,2$. On this path **each informative suffix voter must be the strongest remaining**. A voter who copies can be moved to the right past a stronger voter at equality, because the bias never decreases on a confirmation. Conversely, at a violation bring the strongest remaining voter left to the violation. Every swap improves weakly, and the final swap improves strictly because it crosses an informative voter. Thus the entire classification is

| Condition | Optimal suffixes |
|---|---|
| $k\ge b$ | all six |
| $a\le k<b$ | $021,201,210$ |
| $k<a\le K(k,c)$ | $201,210$ |
| $K(k,c)<a$ with $k<a$ | $210$ |

Only evaluate $K(k,c)$ if $k<a$. Equality always takes the copying branch.

**Sharp threshold for all six ties.** Every row is realized at every $21/8\le C<23/8$. Take $d=1$, $x<y<1$ close to one and $p$ small. Then $k$ approaches $(C-7/8)/2<1$, so arrange $k<x$. Choose $k<c<x$. Since $k<K(k,c)<c$, there is room for $0<a<b<c$ in each row. Thus $23/8$ is the least ratio that guarantees exactly these six optimal orders for every profile above the threshold. This argument does not assert sharpness of $21/8$ for the opening. At ratio $123/50$, [an exact witness](../adversarial/README.md) makes ADO strictly suboptimal.

### Why $21/8$ appears

For $C\ge5/2$ the strongest voter acts fourth in every optimum. For any opening with that voter fourth, the only histories that can leave a suffix gain are, up to reflection,
$$
 +++-\quad\text{and}\quad +--+ .
$$
Indeed confirmation by $C$ precludes all further gains. Dissent leaves magnitude at least one unless $u>1/2$. After a third vote opposing the second the magnitude is at most $1/2$, so only the two displayed histories remain. The first leaves a 3–1 tally and the second a tie.

For the particular prefix $3456$, $21/8$ is the **sharp ratio guaranteeing no gain on the tied history**. Above and at this ratio the bound $k\ge(15+\ell)/16$ would force the largest suffix ability to exceed $\ell$, which is impossible. Conversely fix $5/2\le C<21/8$, and let the six weak abilities tend to one in normalized units as $p\to0$. On $+--+$ the successive normalized magnitudes tend to $1/2,1/4,5/8,(C-5/8)/2$. The final limit is less than one. Nearby strictly ordered abilities therefore have a positive-probability tied history with an informative next voter. This establishes sharpness for the disappearance of this history's gain, independently of the ADO optimality threshold.

The [opening checks](quarter_check.py), [tie checks](ties.py) and [split-history tests](split.py) are diagnostic only.
