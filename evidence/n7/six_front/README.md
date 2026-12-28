# The strongest voter cannot open the stopped six-voter optimum

**Theorem.** Every order starting with the strongest voter is strictly suboptimal in the [six-observation objective](../single/README.md) $V_4$ with quota four and distinct physical abilities in $(0,1)$. No ratio restriction is needed.

Write the order in units of the strongest ability $M$ as $(1,x,z,w,c,d)$. For $x\ge1/2$ use three tests.

* Let $p,q$ be the two largest of $x,z,w,c,d$ in decreasing order. Append a [sufficiently weak voter](../single/README.md). Every optimal six-list would extend to an optimal seven-list. Now $p\le8/9$ contradicts the [first-position theorem](../early_lower/first.md). Otherwise $1<C=1/p<9/8$. For $q\le2/7$, the [small third ability theorem](../early_close/README.md) applies because $q\le\min\{p/2,2/5,2p/7+(1-p)/2\}$. Its scale term can only enlarge this range.
* Compare with $345621,346521,245631,235641$ in increasing ranks $1,\ldots,6$. Apply [stopped-score bounds](../six_positions/bounds.md), first trying four ballots of $345621$. The [implementation](direct.hpp) sorts both endpoint lists separately to enclose order statistics.
* Compare with $(x,1,z,w,c,d)$, allowing $(x,1,z,w,d,c)$ as well if $c<d$. Sections 1–3 give this test.

Exchanging just the first pair loses more than $8\cdot10^{-5}$ in reliability at $(100,10,92,4,68,66)/1000$ and $(100,98,10,28,30,96)/1000$. The first example has a copying second voter.

If $x<1/2$ and some remaining ability exceeds $1/2$, defer intervening copies to the end. Deleting them leaves the likelihood process unchanged through the original stopping time and can only delay stopping at quota four. Extra observations weakly raise expected posterior magnitude by Jensen. Now apply the preceding tests. If all other abilities are at most $1/2$, every later ballot originally copies. Putting any one before the strongest strictly improves through two votes since expected normalized magnitude becomes $1/2+x^2/8$ for that voter's ability $x$.

## 1. Opening secants

Use $t=M^2$ and score $2(V_4-1/2)/M$, the expected normalized magnitude at stopping. At input $u<h$ the outcomes for signs $i=+1,-1$ (confirmation, dissent) have magnitudes $K(iu,h)$ and probabilities $P(iu,h)$ where
$$
 D(v,h)=2+tv(h-v),\quad
 K(v,h)=\frac{h+v}{D(v,h)},\quad
 P(v,h)=\frac{(h+v)D(v,h)}{4h}.
$$
For $u\ge h$ confirm surely at unchanged magnitude, assigning zero dummy magnitude to dissent. The expected gain is $g_h(u)=(h-u)_+^2/(2h)$.

Let $Q,V,f$ be the agreement probability, agreement magnitude and split magnitude for $(1,x)$, with $P,U,b$ the analogous values for $(x,1)$. For $\delta=1-x>0$ a dot denotes new minus old divided by $\delta$. Subtraction gives
$$
\begin{aligned}
 L=(Q-P)/\delta &= (1+1/x)[8-t(1+x^2)]/32,\\
 \dot V=(U-V)/\delta &=
 \frac{2[8-t(2x^2+x+2)]}{[8+tx(2-x)][8+t(2x-1)]},\\
 \dot f=(b-f)/\delta &=
 \frac{2[24-t(2x^2+7x+2)]}{[8-tx(2+x)][8-t(2x+1)]}.
\end{aligned}
$$
The expected magnitudes after the pair are $x/2+1/(8x)$ and $1/2+x^2/8$, so their divided difference is $(3-x-1/x)/8$, increasing on $[1/2,1]$.

Let $A(u)$ and $E(u)$ be the expected additional gains on observing $z,w,c,d$ with quota four after agreement or split respectively. The entire divided difference is
$$
 B=\frac{3-x-1/x}{8}+P\dot A+(1-Q)\dot E+L\{E(b)-A(V)\}.              \tag{1}
$$
The two weighted secants compare $V$ to $U$ and $f$ to $b$. At $x=1/2$ the old split has zero weight.

## 2. Propagating weighted secants

Use the same path of confirmations and dissents after either opening. Let $m$ be the signed vote margin toward the current posterior favorite. The initial agreement and split margins are $2$ and $0$. Confirmation sends $m$ to $m+1$, dissent to $1-m$. At $k$ further observations the stop test is $2+k+|m|\ge8$.

For paired inputs $u,u'$ let $R$ be the initial weight ($P$ or $1-Q$) times the old conditional path mass. Return the two future gains $F,F'$ and $R\dot F$. All vanish at a stop. The next ballot $h$ contributes $g_h(u),g_h(u')$ and
$$
 -R\dot u\int_0^1(1-[(1-s)u+su']/h)_+\,ds.
$$
The integral decreases in either input and increases in $h$. For $l=\min(u,u')$, $r=\max(u,u')$ it is zero below $l$, $(h-l)^2/[2h(r-l)]$ between, and $(2h-l-r)/(2h)$ above.

For child gains $F_\pm,F'_\pm$ and confirmation probabilities $p,p'$ add the respective averages to the endpoints. Add to the weighted secant
$$
 Rp\dot F_+ + R(1-p)\dot F_- + R\dot p(F'_+-F'_-).                    \tag{2}
$$
Thus the child weights are $Rp$ and $R(1-p)$. Intersect with direct divided differences when $\delta$ has positive lower bound.

For fixed sign $i$ the active magnitude secant with respect to the incoming magnitude is
$$
 i\frac{1-t\bar K[h-i(u+u')]}{\bar D},
$$
where bars average the two endpoint values for sign $i$. This follows by differencing $KD=h+iu$. The sign-adjusted slope is nonnegative by monotonicity. Clip inputs at $h$, taking the interval hull with slope $1$ on confirmation and $0$ on dissent if copying is possible. The active confirmation probability secant is
$$
 \frac{2+t(h^2-u^2-uu'-u'^2)}{4h}.
$$
Again use clipped inputs and include zero slope if copying is possible.

### Small abilities

A bound $R\le Ju$ propagates unchanged to both children. On confirmation use $pu\le K(u,h)$. On active dissent the child ratio is $R D(-u,h)^2/(4h)\le R/h\le J$. Copies preserve the ratio on the positive-mass branch and dummy zeros satisfy the bound. Start at $J=P/V$ or $J=D(-1/2,x)^2/(4x)$ for the split.

The probability secant is at most $3/(4h)$ on active inputs. For $u\ge h>u'$ its upper bound improves to
$$
 \frac{3(h-u')}{4h(u-u')}\le\frac3{4u}.
$$
Hence the probability secant multiplied by $R$ always lies in $[0,3J/4]$, even when the box touches $h=0$. Multiply by $\dot u$ for $R\dot p$ in (2).

## 3. Optional exchange of the final pair

If $c<d$ and (1) alone is inconclusive, use the new opening $(x,1)$ and add the effect of reversing the last pair. At magnitude $u$ and margin $m$ after four votes, let $r,s,p$ denote the confirmation magnitude, dissent magnitude and confirmation probability for $c$. The remaining gain is zero at $|m|=4$ and otherwise
$$
 H_{cd}=g_c(u)+p\,\mathbf1_{m\ne2}g_d(r)+(1-p)\,\mathbf1_{m\ne-2}g_d(s).
$$
Evaluate $H_{dc}-H_{cd}$ directly and additionally use zero as a lower bound in two cases.

* At $|m|=2$ the trailing side must gain both votes to win. The score is the signed bias toward the leader plus twice the probability-weighted posterior bias toward the trailer on this event. Apply the [consecutive-vote comparison](../suffix/README.md#two-consecutive-votes-against-the-leader).
* At $m=0$ with $u\ge c$, the weaker voter copies if first. Observing $d$ first and then $c$ gives weakly more by nonnegative additional gain.

Other ties use only direct subtraction. Average the lower bounds over $z,w$ and then over agreement and split in $(x,1)$, obtaining a lower bound $G$. Accept if $\delta B+G>0$.

## 4. Verification

With the corrected factor $1/8$ the descending traversal passed 133,738,077 nodes at depth at most 39 and the ascending traversal passed 81,597,177 at depth at most 41. The earlier counts used an incorrect factor of $1/4$ and are superseded. The [independent audit](../six_third_inc/audit.md) verifies the score normalization and the two domain contractions.

Run `sh n7/six_front/run.sh`. The [descending comparison](verify.cpp) and [ascending comparison](ascending.cpp) use [fixed-point primitives](../five_positions/fifth.cpp) with denominator $2^{24}$, directed integer rounding and trapped signed overflow. Probability mixtures use the extremal weight appropriate to the two endpoint bounds.

The initial box $(x,t,z,w,c,d)$ is $[1/2,1]\times[0,1]^5$. Intersect with the prescribed order of $c,d$, discarding empty intersections. When a single coordinate can attain $8/9$ among the five remaining abilities, raise its lower bound to $8/9$ rounded down. Bisect a longest side weighted by $(2,1,3,3,2,1)$ with shared endpoints. Strict acceptance covers the required open domain by enclosures on the closure, including the limiting divided differences as $x$ tends to one.

Separately, `python3 -B n7/six_front/check.py` checks the two-ballot normalization on 12 inputs, 572 exact improvements and both local obstructions from joint likelihoods. The diagnostics include exact copying thresholds and do not establish coverage.
