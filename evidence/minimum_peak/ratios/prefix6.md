# Position six up to seven tenths

**Theorem.** For nine voters with $M=a_9$, $B=a_8$ and $\beta=B/M\le 7/10$, every order putting $M$ sixth loses strictly to some fixed order putting it by position five.

This proof sharpens the [earlier sixth-position comparison](sixth.md). It retains the actual five opening abilities and the maximum of the three remaining ones after $M$. The principal extra information comes from what a fifth strong voter can still contribute after the early vote of $M$.

## Scores and units

Write $s=B^2$. Measure posterior magnitudes and abilities in units of $B$, so $M$ has strength $1/\beta$. Measure score in units of $M$, namely $(2\rho-1)/M$ for majority accuracy $\rho$. This equals the expected magnitude at the decisive vote multiplied by $\beta$, since the winner then agrees with the posterior favorite.

At magnitude $x<a$, confirmation has probability and output
\[
 P(x,a)=\frac{(a+x)(2+sx(a-x))}{4a},\qquad
 K(x,a)=\frac{a+x}{2+sx(a-x)}.
\]
Dissent uses $-x$ instead. Otherwise the voter copies, even at equality. The mean increment in magnitude is $g_a(x)=(a-x)_+^2/(2a)$. Unstopped values are even convex in the signed input, nondecreasing in ability and 1-Lipschitz in matching units by the [ballot lemma](../../peak_bound/first_dissent.md) and the fact that the value equals absolute input beyond all the strengths. Optional sampling of absolute bias permits delaying any decision for upper bounds.

Sort the final pair by [the consecutive-vote lemma](../../n7/suffix/README.md#two-consecutive-votes-against-the-leader). Write the proposed order
\[
 A_0,A_1,A_2,A_3,A_4,M,D,E,F,\qquad E>F,\quad U=\max(D,E).
\]
All eight nonmaximum strengths are at most one and at least one equals one. Orient the first sign positively. Let $p_i$ be the conditional probability that $A_i$ confirms on the unanimous path, $1\le i\le4$. Write $p=\prod_i p_i>0$, $q_j=(1-p_j)\prod_{i<j}p_i$ and $y$ for the magnitude after all five confirm. Let $G$ be the largest early score.

## A lower bound with an additional voter

Sort the six distinct voters of strengths $A_0,\ldots,A_4,U$ in decreasing order as $1=h_1>h_2>\cdots>h_6$. Use the early prefix
\[
 h_4,h_3,h_2,h_1,M,h_5 .
\]
The first four are active on every history. Start with $m=0$ and for each of these four strengths $h$ update
\[
 m\longleftarrow m+(h^2-m)(1-sm)/4.
\]
The result lower-bounds the mean square before $M$. Indeed, at input square $X\le h^2$ the exact increase is
\[
 \frac{(h^2-X)(1-sX)^2}{4(1-sX)-s^2X(h^2-X)}.
\]
Dropping the subtraction gives the update at $X$. It is increasing and convex in $X$, increasing in $h$, and decreasing in $s$. Apply Jensen at each step.

Write $x$ for the magnitude before $M$ in this early prefix. The mean after $M$ in score units is $(1+\beta^2 x^2)/2$. If $M$ dissents no quota can have been reached, including on a unanimous opening. Hence
\[
 G\ge G_0+J,\quad G_0=(1+\beta^2m)/2,\quad
 J=\mathbb E\left[(1-P(x,1/\beta))\beta\,g_{h_5}(K(-x,1/\beta))\right].
\]
Compute $J$ on the eight histories after fixing the first sign. An option to take $J=0$ avoids weak denominator bounds. On a box with upper endpoints $b$ for $\beta$ and $Y$ for $y$, a lower bound for $G-\beta y$ is
\[
 \Delta=\tfrac12+b^2m/2-b\max(Y,bm)+\underline J .
\]
Here $m$ uses the lower order statistics and upper squared scale. After enlarging $Y$ to at least $bm$, the quadratic decreases up to $b$. A separate lower bound $\underline G_0$ uses the lower endpoint for $\beta$.

## Charging the first dissent

Let $H_j$ be the unstopped score from zero of $A_j,\ldots,A_4,M,D,E,F$ with $1\le j\le4$. These are nonincreasing in $j$. By the [first-dissent argument](../../peak_bound/first_dissent.md) the old score is at most
\[
 p\beta y+\sum_{j=1}^4q_j H_j .
\]
At a first dissent the output is at most $A_j/2$, the magnitude of a fresh first ballot. Continue the old vote to the end after any dissent, and use monotonicity in input magnitude. On unanimity the original majority stands.

Let $R_j$ upper-bound the score lost by stopping each fresh list at quota five instead of observing all of it. Completing a fresh list arbitrarily gives an early order whose score is at least $H_j-R_j$. Thus $H_j-G\le C_j=\min_{i\le j}R_i$. Here $R_4=0$.

There is a further saving. The fourth fresh list begins with $A_4$ and $M$. Raise its input immediately before $M$ to the upper endpoint $x$ of $A_4/2$ by unstopped monotonicity. Put
\[
 L_r(z)=
 \begin{cases}
 u-z-\frac12(3/4)^{r-1}(u^2-z^2)/u,&z<u,\\
 0,&z\ge u,
 \end{cases}
\]
with $u$ the upper endpoint of $U$. This bounds the gain in $B$ units of any $r$ remaining tail ballots by the [homogeneous moment argument](regret.md#grid-bounds-for-the-tail), scaling all of them up to $u$. If $b_0$ is the lower endpoint of $\beta$ and $z_\pm$ lower bounds on $K(\pm x,1/\beta)$, then
\[
 H_4\le H^*=\tfrac12+(bx)^2/2+
 b\big[L_3(z_+)+(1-b_0x)L_3(z_-)/2\big].
\]
The weight of the confirmation term was raised to one. For any lower bound $e$ on $1-p_4$, $q_4\ge pe$. The old score minus $G$ is therefore at most
\[
 \sum_{j=1}^3 q_j C_j-p\left[\Delta+e(\underline G_0-H^*)_+\right]. \tag{1}
\]
Both verifiers accept this test only if an upper bound is strictly negative. For the first term the primary program uses the lower endpoints of the $p_i$ and nested mixtures, valid because $C_1\ge C_2\ge C_3\ge0$. The independent program divides by $p$ and bounds $q_j/p=(1-p_j)/\prod_{i=j}^4p_i$ separately.

## Two comparisons for small openings

For $j=3,4$ let $w$ bound all magnitudes after $A_0,\ldots,A_{j-1}$. The all-confirmations path suffices since its update is increasing and dominates dissent. Deleting the opening costs at most $\beta c_j$ in unstopped score, with $c_j=w$ by Lipschitz continuity. If $0<w\le a$ where $a$ is the lower endpoint of $A_j$, one can take
\[
 c_j=\frac{w(w+a)}{4a}.
\]
To see this, raise the input to $w$ before a ballot of actual strength $h\ge a$. Dissent leaves at most $h/2$. The excess on confirmation costs at most $P(w,h)(K(w,h)-h/2)\le w(w+h)/(4h)$, using the continuation's Lipschitz property. Equality $w=h$ is included.

On original unanimity, the unstopped process gains at least $(1-\beta y)^2/2$ in score units just from $M$. Other stopping losses are nonnegative. Since $G\ge H_j-R_j$, the following is a second sufficient strict test for each $j$.
\[
 p(1-bY)^2/2>b c_j+R_j. \tag{2}
\]
It uses the loss of that specific fresh list before taking any minimum. No assumption about the informativeness of its first ballot enters.

## Tail computation

Tally coordinates $i,k$ count votes for the current posterior favorite and the opposite sign. Confirmation sends them to $(i+1,k)$ and dissent to $(k+1,i)$. In a fresh list the maximum is always observed. Let $T_r(i,k,z)$ bound the loss from stopping in place of observing all ballots, in $B$ units, with $r=2,3$ remaining and magnitude at least $z$.

* At quota use $L_r(z)$. If $\max(i,k)+r\le5$ or $z\ge u$, take zero.
* With two ballots remaining the only other possible maximum count is four. Write $f$ for the actual input. For $i=4$ use $P(f,u)g_u(K(f,u))$. For $k=4$ use $(u-f)(u+f)^2/(16u^2)$. These are the [sorted-pair bounds](sixth.md#ordered-final-pair-and-tail-bounds) before setting the cap to one. Both require $E\ge F$. Use the upper squared scale in the first expression. Take the larger probability and smaller magnitude on each cell, and the larger values of the two numerator factors in the second expression.
* With three ballots left, the first may copy. For an active vote divide both input and ability into cells. Use the [regret recurrence](regret.md#grid-bounds-for-the-tail) with the actual interval for $s$, bounding child magnitudes from below by their monotone corners. Maximize the mixture over probability endpoints. In all rows take maxima from the right to include larger inputs. Beyond one every remaining tail ballot copies.

For any fresh word before $M$, take a magnitude cell $[a,c]$, squared-scale bounds $\sigma\le s\le\tau$, and write
\[
 z_+=\frac{1+ba}{2b+\tau a(1-ba)},\qquad
 z_-=\frac{1-bc}{2b-\sigma c(1+bc)},\qquad
 P_*=\min\left(1,\frac{(1+bc)(2+\tau c(1-bc)/b)}4\right).
\]
These are lower bounds on both magnitudes and an upper bound on confirmation probability. The magnitudes decrease with $\beta$ at fixed input and $s$. Confirmation magnitude increases with input and decreases with $s$, dissent has opposite monotonicities. Confirmation probability increases with input, $s$ and $\beta$ on $0<s\le\beta^2$. Raise $\beta$ first when taking an upper bound. Lower-bounding the magnitudes at $\beta=b$ can likewise be done before replacing $s$ by an endpoint. Bounds for the bonus $J$ use the upper dissent magnitude at the smaller $\beta$ only when $\tau\le b_0^2$.

Write $V(z)=T_3(k+1,i,z)$ and $C=1-\sigma a(1+ba)/(2b)$. A bound on the word's loss in score units is
\[
 b\left[P_*T_3(i+1,k,z_+)
  +\min\left\{\frac{1-b_0a}{2}V(z_-),
  b C^2\sup_{z_-\le v\le1}vV(v)\right\}\right].
\]
For the second dissent estimate use the identity
\[
 1-P(x,1/\beta)=\beta K(-x,1/\beta)
     [1-sx(1+\beta x)/(2\beta)]^2.
\]
An empty supremum contributes zero. Bound $v$ from above and $V$ from the left endpoint on each cell. Maximize these word bounds over the reachable input cells. Propagate backwards from $M$ through the actual intervals for the earlier voters, taking probability endpoints to maximize each mixture. The result from $A_j/2$ with counts $(1,0)$ gives $R_j$.

## Certificates

| Implementation | Units per one | Tail cells | Accepted outer regions | Nodes in successful prefix traversals |
|---|---:|---:|---:|---:|
| [Primary](prefix6.cpp) · [log](prefix6.log) | $2^{19}$ | 512 | 239 | 2,624,431 |
| [Independent](prefix6_audit.cpp) · [log](prefix6_audit.log) | $10^6$ | 500 | 178 | 3,428,982 |

Each outer region covers intervals for $\beta,s,U$. Both programs start at zero and cover $0<\beta\le7/10$, $0<s\le\beta^2$ and $0<U\le1$. They discard only regions proved incompatible with the squared-scale bound. Within each region, bisect $[0,1]^5$ for the five opening voters. At least one of the five strengths and $U$ is one. If only one can attain one, pin it there. Coordinatewise sorting of lower and upper endpoints bounds each order statistic. Shared midpoint faces are covered. If a guard interrupts a chart, subdivide the outer region and start the inner traversal afresh. Failure to cover any resulting subregion aborts verification.

All probabilities and magnitudes use outward rounding. At a copy threshold the confirming output is the input and the zero-mass dissent is assigned magnitude zero. These clipped maps retain the monotonicities used for the cell corners. The actual domain excludes zero ability. Upper probabilities of one and lower gains of zero keep cells reaching zero valid. Both programs use integer arithmetic with overflow traps. The second also uses signed 128-bit intermediates, enumerates absolute vote counts, uses different partitions and computes its own moment and probability bounds. The [additional tests](prefix6_check.py) compare each compiled ballot kernel to 1,800 exact evaluations of the underlying signal integrals, including at thresholds, in the [diagnostic log](prefix6_check.log).

Run `python3 -B minimum_peak/replay.py --frontier` from the project root. The proof depends on the exhaustive integer traversals and the cited analytic lemmas. Tests of individual ballot formulas are supplementary.
