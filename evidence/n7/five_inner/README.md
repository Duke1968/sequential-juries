# Moving an intermediate voter ahead of the strongest

**Theorem.** For the five-observation objective with stopping at four votes, normalize by the strongest physical ability $M$ and put $t=M^2$. If $0<x<w<y<1$ and $x<e<1$, then
$$
 (x,w,y,1,e)\quad\text{strictly improves on}\quad(x,y,1,w,e).
$$
In ranks $2,\ldots,6$ this removes $24635$, $25634$, $25643$, via $23465$, $23564$, $24563$ respectively.

## 1. The unstopped comparison

The [unanimity argument](../five_tail/README.md#1-removing-stopping) applies twice, moving $w$ left past $1$ and then past $y$. The probability of four unanimous votes and the conditional gain suppressed there both weakly decrease. It therefore suffices to compare observing all five ballots.

Use four times the advantage over $1/2$ divided by $M$. Write $T_b$ for expectation after observing $b$, acting on even functions of the normalized bias. At magnitude $v<b$ the two outcomes have magnitudes $K(\pm v,b)$ and probabilities $P(\pm v,b)$, where
$$
 D(v,b)=2+tv(b-v),\qquad
 K(v,b)=\frac{b+v}{D(v,b)},\qquad
 P(v,b)=\frac{(b+v)D(v,b)}{4b}.
$$
For $v\ge b$ the voter copies. At nonnegative inputs put
$$
 g_b(v)=(b-v)_+^2/b,\qquad f_b(v)=T_b(2|\cdot|)(v)=2v+g_b(v).
$$
The target at $v=x/2$ is
$$
 T_w T_y T_1 f_e(v) > T_y T_1 T_w f_e(v).                         \tag{1}
$$

If $w\le K(-K(v,y),1)$ the old $w$ always copies. This includes $w\le 2/9$, since the threshold is at least $1/4-w/8$. The new order inserts $w$ at $v<w$. This strictly increases the mean magnitude, so Jensen gives (1) by [convexity and strict increase](../opening/README.md#2-convexity-when-all-votes-are-observed) of $T_yT_1 f_e$.

## 2. Curvature bound for insertion

The [one-observation moment formula](../moment/README.md#1-one-observation) gives
$$
 M_b(v^2)=T_b(\cdot^2)(v)=v^2+H_b(v),\qquad
 H_b(v)=\frac{(b^2-v^2)_+(1-tv^2)^2}{(2-tv^2)^2-t^2v^2 b^2}.
$$
Here $M_b$ is convex with slopes between $\beta(tb^2)$ and $1$, where $\beta(T)=(12-4T+T^2)/16$.

Compare both orders to $(x,y,1,e)$. Let
$$
 V=K(K(v,w),y),\quad S=K(-V,1),\quad R=K(V,1),\quad F=T_1 f_e.
$$
The largest argument needed for $F$ on the new side is $V<1$. On $[-V,V]$, $F(u)-\alpha u^2$ is convex for the following choice of $\alpha$.

* Start with $\alpha=1$.
* If $e>S$, take the minimum also with $(1+S/\min(e,R))/2$.
* If $e>1/2$, take the minimum also with $\beta(t)/e$.

Indeed put $s=K(-u,1)$ and $r=K(u,1)$ at $0<u\le V$. Below $s$, $F=1+u^2$, and above $r$, $F=e+M_1(u^2)/e$, giving $F''/2\ge\beta(t)/e$ in the latter piece. In between, [direct differentiation](../five_inc/README.md#4-two-parameter-certificate) gives, for $D=D(-u,1)$ and $B=2-t(1+2u-u^2)$,
$$
 F''(u)/2=1-\frac{(e-s)(1-3tu(e+s)/2)}{2e}
 +\frac{(1-u)B^2}{4D^3e}
 \ \ge\ (1+s/e)/2.
$$
This identity from $F=1+u^2+P(-u,1)(e-s)^2/e$ holds throughout $u<1$. The pieces meet with matching first derivatives. Use $s\ge S$, $r\le R$ and $r>1/2$.

Extend the convex remainder linearly at both ends, preserving evenness. Applying $T_y$ preserves convexity. To allow flat segments, add $\varepsilon|u|$, apply the [observation lemma](../opening/README.md#2-convexity-when-all-votes-are-observed) and let $\varepsilon\downarrow0$. Jensen at the signed posterior after $w$ and then the moment slope bound give the new insertion gain
$$
 (T_w-I)T_y F(v)\ \ge\
 \alpha\{T_w[M_y(\cdot^2)](v)-M_y(v^2)\}
 \ \ge\ \alpha\beta(ty^2)H_w(v).                              \tag{2}
$$

For the old insertion let $G(u)=(T_w-I)f_e(u)$. It vanishes at $u\ge w$. At $u<w$ we have
$$
 G(u)\le H_w(u)/\max(e,u).
$$
Indeed $ef_e(u)=e^2+u^2-(u-e)_+^2$ gives the $e$ denominator by Jensen. The tangent of $f_e(\sqrt z)$ in $z$ gives both denominators since this concave function has derivative $1/\max(e,\sqrt z)$.

$G$ decreases weakly in $u$. Up to $e$ this follows from $eG=H_w-T_w[(|\cdot|-e)_+^2]$, since the second term is even convex. Above $e$, $T_w f_e$ is convex and eventually equals $2u$, so its slopes are at most $2$. Also $G$ increases weakly in $w$ since the two signed outcomes spread at fixed mean, by $\partial_b K(\pm u,b)=2(1-tu^2)/D(\pm u,b)^2>0$.

For a second upper bound take $s=K(-u,w)$, $r=K(u,w)$, $P=P(u,w)$, $Q=1-P$. Then
$$
 G(u)\le g_w(u)+
 \begin{cases}
 0,& s\ge u,\\
 2Q(u-s)^2/[(1+P)u-Qs],&s<u .
 \end{cases}                                                       \tag{3}
$$
If $s\ge u$ the correction $T_w g_e(u)-g_e(u)$ is nonpositive. Otherwise $G$ is nondecreasing in $e$ up to $u$ and equals $H_w(u)/e$ above $r$. For $u\le e\le r$ the correction is
$$
 2u-2Qs-Pe-(u^2-Qs^2)/e
 \le\frac{2Q(u-s)^2}{u-Qs+\sqrt{P(u^2-Qs^2)}}.
$$
The square root is at least $Pu$, proving (3).

The quick test uses (2) and subtracts an upper bound for $T_y T_1 G(v)$. For each of the four old paths use its lowest $u$, highest $w$ and the lesser of the two bounds. The test covers $e\in[x,1]$ in cells of length at most $1/16$, using the high end for $\alpha$ and the low end for the cost upper bound.

## 3. Paired secants

Let $\delta=1-w$, $q=(y-w)/\delta$. A dot denotes new minus old divided by $\delta$. Pair the eight paths according to confirmation or dissent at each of the next three ballots after $x$. The starting bias has zero dot and the three abilities have dots $-q,q-1,1$. On an active pair with signed priors $V,V'$ oriented along the action and abilities $h,h'$ use
$$
 \dot K=\frac{(1-KtV')\dot h+(1-Kt(h-V-V'))\dot V}{D(V',h')},
$$
$$
 4h\dot P=[2+t(h^2-V^2-VV'-V'^2)]\dot V+
 V'[th-(2-tV'^2)/h']\dot h.
$$
These follow by subtraction with $K=K(V,h)$. Multiply probabilities by $\dot{(AB)}=\dot A B+A'\dot B$. Only the old fourth vote may copy. On a copying path take mass one on confirmation at unchanged magnitude and mass zero on dissent at dummy magnitude zero. Then use direct quotients, safe since the old prior bounds $w$ from above and is at most $7/8$. Enclose both possibilities on mixed boxes.

Let $p,p'$ and $a,b$ be the old and new path masses and final magnitudes after these three ballots. Put
$$
 m_e(a,b)=2\int_0^1 (1-[(1-s)a+sb]/e)_+\,ds.
$$
This is the negative secant of $g_e$ with derivative convention at equality. With $c=1/2$ and $\sum\dot p=0$, the difference in (1) divided by $\delta$ is
$$
 \sum\{\dot p(a-c)[2-m_e(a,c)]+p'\dot a[2-m_e(a,b)]\}.               \tag{4}
$$
Alternatively the same difference has lower bound
$$
 \frac{\beta(ty^2)H_w(v)-T_y T_1 g_w(v)}{\delta}
 +\sum\{\dot p\,g_e(a)-p'\dot a\,m_e(a,b)\}.                         \tag{5}
$$
Indeed the summation accounts exactly for the extra gain of the fifth observation. For the preceding four, replace $F$ in (2) by $T_1(2|\cdot|)=1+u^2$ on $[-V,V]$, hence $\alpha=1$. The old insertion contributes $T_y T_1 g_w(v)$. The verifier uses (5) only when $\delta$ is bounded away from zero.

### Lower bounds uniform over a fifth-ability interval

All three factors $g_e$, $m_e$, $2-m_e$ are nonnegative. Take the lower coefficient in each term of (4) or (5) on the box. For a positive coefficient take the magnitude endpoints minimizing its factor, and for a negative coefficient take those maximizing it. The first two factors decrease in the magnitudes and increase in $e$, with reversed monotonicities for the third. At $a\le b$,
$$
 e m_e(a,b)=
 \begin{cases}
 0,&e\le a,\\
 (e-a)^2/(b-a),&a<e<b,\\
 2e-a-b,&e\ge b.
 \end{cases}
$$

Multiply the resulting lower envelope by $e$ and interpolate at the ends of a cell of length $L$. The constant part times $e$ is affine. Both $e g_e$ and $e m_e$ are convex, so only positive coefficients need chord errors, after expanding $2-m_e$. For $e g_e$ the error is at most $L^2/4$. For $e m_e$ use $L/2$ from the averaged hinges of slope two, also $L^2/(4|b-a|)$ when $a\ne b$ by the second derivative bound. Skip affine pieces. Accept if both endpoint values exceed the combined error. Otherwise bisect or bound each term using its monotonicity separately over the cell. A cell touching zero needs only the latter method at zero, taking $g_0=m_0=0$ as lower bounds.

The program may apply (5) below a trial multiple of $1/8$ and (4) above it, or (4) on the entire range. Only complete coverage gives acceptance.

## 4. Reproduction

Run `sh n7/five_inner/run.sh`. The [verifier](verify.cpp) visits **8,725,063 nodes** at maximum depth **35**. It uses the [fixed-point primitives](../five_positions/fifth.cpp) with denominator $2^{24}$, directed integer rounding and trapped signed overflow. The starting closed box has coordinates $(x/w,w,q,t)$ in $[0,1]\times[2/9,1]\times[0,1]^2$, rounded outward. Bisect a longest side weighted by $(2,4,2,1)$ with shared endpoints. Each node covers all $e$ from the lower endpoint for $x$ to $1$.

The proof depends on that interval traversal. Separately, `python3 -B n7/five_inner/check.py` tests 936 exact comparisons with and without stopping, including near-equalities and both ends of the scale range. These diagnostics do not establish coverage.
