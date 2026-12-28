# Strongest third, high sixth, weak fifth and seventh

**Scope.** Write $(x,y,1,w,a,c,e)$ in units of $M=a_7$, $t=M^2$. In [the 96-word partition](../positions/two_weak.md#L46) the four high ranks $2,\dots,5$ permute $x,y,w,c$ and ranks $0,1$ permute $a,e$, giving 48 words. [Low](../q2sixlow/README.md#L3) excludes an optimum with informative fifth for $w\le7/8$. [High](../q2sixhigh/README.md#L3) excludes a fully informative optimum for $w\ge7/8$. Both include equality. An optimal word with a copier has an optimal [six-list representative](../six_positions/seven.md#L7) followed by rank 0. This preserves the possibility of ties outside the list.

## Necessary cuts

Use $D(s,h)=2+ts(h-s)$, $K=(h+s)/D$, $P=(h+s)D/(4h)$ on active signs. Reflect vote one to plus. On a split put $m=K(-x/2,y)$, $s=K(m,1)$, $d=K(-m,1)$. Then $0<d<1/2<s\le3/4$. On opening agreement a tie requires third dissent then fourth confirmation, hence leaves at least $w/2$. Split ties require fourth dissent on either branch. Since $K(-v,w)$ decreases in $v$, the least positive-mass tied magnitude is

$$
r_*=\begin{cases}K(-s,w)&s<w,\\ K(-d,w)&s\ge w.\end{cases}
$$

Equality $s=w$ removes the first dissent. At $a=r_*$ the fifth copies on every tie. If $e<a$, [sorting](../suffix/README.md#L24) then weakly wins on every history and strictly on any informative 3–1 path. If $a<e$, [suffix necessity](../suffix_all/README.md#L11) requires both $a>r_*$ and $15e<7a+8c$. Thus $a>r_*$ is necessary under either hypothesis.

* [Low lines 7–24](../q2sixlow/verify.cpp#L7) require $\max(x,y,w,c)>2/3$ by [third-halves](../third_halves/README.md). They propagate the two weak-rank orders, round the spacing upper bound up and positive inverse lower bounds down. Negative inverse bounds are redundant. Use $K(-d,w)$ when $s_L\ge w_U$, the weaker $K(-s,w)$ when $s_U\le w_L$, and no tie cut across the seam.
* [High lines 61–69](../q2sixhigh/verify.cpp#L61) use [seven_thirdinc](../seven_thirdinc/README.md#L3) for $x\ge2/3$, raising $y_L$ only above $\lfloor2S/3\rfloor$. Here $s<w$ and $r_*\ge(w-3/4)/2\ge1/16$. Any third confirmation, even after agreement, has magnitude strictly below $7/8$ on the physical domain. This justifies active formulas for all four votes.

## Direct and centered tests

[Low lines 38–66](../q2sixlow/verify.cpp#L38) raise only the incumbent's terminal ability to $e_U$ by monotonicity of the final gain. This is valid even when the endpoint exceeds $c$. The [stopped bounds](third_pair.md) use the original rank endpoints for $3456,345621,245631,235641,346521$. No derivative test is used below $a=1/16$.

At scale $4(\rho-1/2)/M$ the first contribution is $x$, later live gains are $g_h(v)=(h-v)_+^2/h$. With signed lead $m$ toward the favorite, the updated lead is $1+im$ on sign $i$. Stop at $k+|m|\ge8$ after $k$ votes. This is the low midpoint recursion. Derivative trees and the high midpoint omit the same constant one on both sides. Writing $Z$ for the magnitude before ballot four, their baseline is

$$W-1+\mathbb E[Z^2]/W-\mathbb E[(Z-W)_+^2]/W.$$

Here $W=1$ for strongest fourth. For active ballots two and three, moment increments are $J=(h^2-v^2)(1-tv^2)/(4-tv^2R)$ with $R=t(h^2-v^2)/(1-tv^2)\in[0,1]$. The checker derives $J$ and all its derivatives from $\sum PK^2$. A copied third contributes zero increment in the [strongest-fourth tree](../u7xy/verify.cpp#L7). The [low strongest-third tree](../q2open/old.hpp#L10) propagates the copied fourth magnitude, increments the lead and adds the correction with derivatives $-2p,p(2+p)$ in $Z,W$, $p=(Z-W)/W$. For the incumbent such a copy follows third confirmation and either stops or induces a decisive fifth copy. [High Old](../v3third/acb.cpp#L7) may omit the continuation at a fourth copy since $W\ge7/8$ makes the fourth active throughout, with possible equality only on closure. The active side encloses all physical derivatives there.

[Engine](../u3weak/verify.cpp#L18) differentiates probability weights against the difference of child values and passes $K$ derivatives to both children. At a switch the dissent mass vanishes and confirmation agrees with copying. The hull includes both one-sided slopes. For terminal input slopes use $-2r,r(2-r)$ with $r=(1-v/h)_+$, bounded as $h$ approaches zero.

[Nine low choices](../q2sixlow/verify.cpp#L68) and [three high choices](../q2sixhigh/verify.cpp#L146) are permutations chosen at the rounded midpoint, fixed over each tested box. In the high code reversing $a,e$ needs $e_L\ge1/16$ so only the last voter may approach zero. Third-maximum rivals require $W_L\ge7/8$. Pull derivatives back by skipping the maximum slot, assigning the final derivative separately, and retaining the scale derivative. Integrating along the midpoint segment bounds the gap below by the midpoint gap plus the sum of lower endpoints of derivative times displacement. Rank changes do not change the chosen permutation.

## High-range suffix certificates

Compare $E=(c,\max(a,e),\min(a,e))$ to $A=(a,c,e)$, dividing the reliability difference by $M(c-a)/4$. Put $b=a/c$, $\theta=tc^2$ and use $c$ units for suffix magnitudes. [Three tests](../q2sixhigh/verify.cpp#L4) cover $b\in[1/16,1]$, $\theta\in[0,3/4]$, $z\in[0,1]$. The tied lower bound is $(z^2-4)/16-1/64$ and the 3–1 bounds are the positive parts of

$$
(6-4iz-2z^2)/16-\theta z/d_i-1/64,\qquad (d_+,d_-)=(3,2).
$$

* [Ties](../v3b0/suffix.hpp#L40). For $e\le a$, $z=r/a$ with $r$ in maximum units. The through-six difference is the reversed exchange moment with fifth ability 1 versus $b$. Subtract the clipping term $P(s,1)(K(s,1)-b)_+^2/[b(1-b)]$ for each sign. The cap follows from $K(s,1)-s=(1-s)(1-\theta s^2)/D(s,1)$ and $s\le b$. At clipping, $4b(P(k,b)-1)=(k-b)(2-\theta k(k+b))\ge0$ preserves the upper lost-mass bound. For terminal ability $A'$ and old and new posterior $u\ge u'$ the gain difference is at least $2(u-u')(1-(u+u')/(2A'))_+$. A negative mass-loss coefficient permits a positive tangent lower bound at $b$, clipped at zero. Between the two mean and two tangent knots the [total lower bound](../v3late/README.md#L79) is concave. Thus zero, $b$ and all knots capped at $b$ suffice. The last argument of the tie routine is the range endpoint. For $e>a$ and $r<a$ insert the strictly better $(e,c,a)$ by suffix necessity, then use $b=e/c,\ z=r/e$. The negative estimate remains valid after dropping $(c-e)/(c-a)\le1$. For $r\ge a$ descending dominance gives zero.
* **3–1.** Take signed input $s=izb$, $i=+1$ when the favorite trails. Last-pair sorting gives $E\ge(c,a,e)$. Two successive votes for the trailer have probability and bias mass weakly increased by sorting. With $k=K(s,1),v=K(s,b)$ the checker expands the bias-mass difference and the correction at $k>b$. At $k\ge b$ the sorted two-vote magnitude $k$ is at most $K(v,1)$, since $k\le1/2$ for negative input and $v\ge s$ otherwise. Hence even an $e>a$ cannot reduce the final gain. At $k<b$ use the old gain's supporting slope. Replacing its magnitude by $2(1-K(v,1))$ is conservative because $e/c\le1$. Beyond the threshold, a trailer-favored input uses zero. If the favorite leads, only the sorted path can reverse, and [leader](../v3b0/suffix.hpp#L13) drops the final gain, using monotonicity in $b$.
* [History sum](../q2sixhigh/verify.cpp#L102) restores each branch probability. The concave 3–1 polynomial is minimized at an endpoint before positive truncation. A straddling box uses zero or the lesser of active and leader bounds. Skipped terms have nonnegative gain, including $r\ge c$. Only use sorting when $c_U\le13/16,\ a_L\ge1/16,\ \theta_U\le3/4$. Nonnegative conditional certificates support a strictly positive weighted sum.

## High-range exchange and coverage

[swap34](../q2sixhigh/verify.cpp#L78) is tried only when $w_U>31/32,\ c_U\le3/4$. For squared second magnitude $X$, the independent moment calculation gives the through-four gain divided by $1-w$ as $1-(X+J_1)/w-4(1+w)U/(D_1^*D_w^*)$, where $U=1-tX,\ D_h^*=4-t^2X(h^2-X)/U$. Along $(1-s,w+s)$ the third probability speed is $v[2-t(X+h^2)]/(4h^2)$ for signed input $v$ and magnitude speed is $-2U/D(v,h)^2$. Both ballots remain active. Calling Engine at index three adds only later gains. Thus each path adds the probability derivative times that continuation plus its probability times the fourth derivative and input chain term. Integration over $0\le s\le1-w$ and opening averaging give one fixed exchange.

The [low driver](../q2sixlow/verify.cpp#L102) uses three closed $w$ eighths, both weak orders and both $a$ intervals cut at $1/16$. The [high driver](../q2sixhigh/verify.cpp#L178) uses four $w$ thirty-seconds times eight $x$ sixteenths. Both use $2^{26}$, signed outward arithmetic, overlapping midpoints and fatal unresolved limits. Long products rely on overflow-trapped builds. [q1fifth](../q1fifth/run.sh#L17) replays all three suffix certificates for its extension to $a<e<c$ with $e$ high. This works since only $e/c\le1$ enters the 3–1 term and the tied tests cover $e/c$ up to one. Use of the full low tree elsewhere does not require importing the low theorem's rank restrictions.

    .venv/bin/python3 -B n7/audit/q2_six.py
    .venv/bin/python3 -B n7/audit/q2_six.py --replay tmp/n7/independent_audit/full01

The first check passed 30 identities, four exact tie cases, 324 conditional comparisons, 48 ranks and the 44 panel domains. The second requires all 47 central interval records, including the three suffix tests. The algebra and endpoint checks alone do not certify interval positivity.
