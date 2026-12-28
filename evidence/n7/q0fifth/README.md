# Strongest third with the weakest suffix voter first

Write $M=a_7$, $t=M^2$ and normalize by $M$. Suppose
$$
 A=(x,y,1,w,a,c,e),\qquad
 1/2<x<y<1,\quad 1/2<w<1,\quad 1/2<a<e<c<1.
$$
**No such order is optimal.** This excludes $6!/(2!3!)=60$ words in $q=0$.

The [position theorem](../third_halves/README.md) requires $\max(y,w,c)>2/3$. Also $15e<7a+8c$ by the [suffix theorem](../suffix_all/README.md). For strictness of this exclusion, an opening split followed by dissent at both three and four gives a positive-mass live tie. The third dissent leaves magnitude below $1/2<w$, and the fourth leaves magnitude below $w/2<a$. Thus voter five is informative there.

## Two comparisons

Use $S=4(\rho-1/2)/M$. The [driver](verify.cpp) compares against $B=(x,y,1,w,e,c,a)$ by moving along $(a+s,e-s)$ at votes five and seven, $0\le s\le e-a$. Enclose both abilities in $[a_L,e_U]$. A lower derivative bound at slot five above the upper one at slot seven gives $S(B)>S(A)$ by integration. These are entries 3 and 5 in [the shared derivative code](../q2sixlow/verify.cpp).

For each box $Q$ also sort $x,y,w,a,c,e$ at its rounded midpoint $p$, breaking ties by original position. With these local ranks try
$$
 3456210,\quad2456310,\quad2356410,\quad
 3465210,\quad3564210,\quad4563210,
$$
and also $B$ and $E=(x,y,1,w,c,e,a)$. At $p$ compute the [stopped gains](../q2sixlow/README.md#centered-comparison) by interval arithmetic. Select the rival with largest positive lower bound on the score difference $F$. Keep its permutation fixed, even if the ranking changes elsewhere on $Q$. Test
$$
 \underline{F(p)}+\sum_i\inf\big([\partial_i F](Q)(Q_i-p_i)\big)>0 .
$$
Map derivatives back to $(x,y,w,a,c,e,t)$ before subtracting. The scores are continuous and piecewise smooth on segments, so one-sided derivative bounds at copying thresholds suffice for both comparisons.

## Fourth-vote copying

Every second vote is active. The [strongest-fourth evaluator](../u7xy/README.md#accounting-for-third-vote-copying) uses zero third increment on a copy. With strongest third, both second and third votes are active. Their inputs are at most $3/4$, so $1-tv^2$ stays positive in the moment formulas.

A strongest-third rival may have fourth ability $W$ below $7/8$. For magnitude $Z$ after three, the score through four is
$$
 W+\frac{\mathbb E Z^2}{W}-\frac{\mathbb E (Z-W)_+^2}{W}.
$$
The [derivative calculation](../q2open/old.hpp) includes the copying correction. At $Z\ge W$ its derivatives in $Z,W$ are $-2p_0,p_0(2+p_0)$ for $p_0=(Z-W)/W$. A fourth copy preserves magnitude $Z$ and increases the favorite's lead by one. The recursion retains the full continuation from that state, since a high fifth voter could still be active. Both evaluators retain all gains through seven until quota. No additional cutoff on $W$ or weak-voter assumption is required.

## Coverage

Split $w,a$ into closed eighths, starting every other ability in $[1/2,1]$ and $t$ in $[0,1]$. Propagate $x\le y$, $a\le e\le c$ and the necessary inequalities above using mode 1 of [the trimming procedure](../q2sixlow/verify.cpp). Its lower cut on $a$ from fourth dissent is redundant here, being at most half. Try the centered test from depth four and the exchange first from depth nine when $e_U-a_L\le1/8$. Bisect a largest adverse center contribution when available, otherwise a longest weighted side with weights $(5,6,6,5,5,3,2)$. Cuts retain both endpoints. Intervals round outwards at scale $2^{26}$ with signed-overflow traps. An unresolved terminal box aborts.

All sixteen products passed in 7,815,729 visits to depth at most 35. A full replay of the released driver reproduced every panel count and depth. Of the strict leaves, 1,667,718 use the exchange and 2,239,157 a centered comparison.

Run `sh n7/q0fifth/run.sh` from the workspace root. Append `coverage` for the interval proof, `j i` for $j\le8w\le j+1$ and $i\le8a\le i+1$, or `diagnostics` for [independent rational joint-likelihood tests](check.py). These verify 384 score bounds and 192 bounds each for directional secants and fifth–seventh exchanges, including 24 fourth-vote threshold crossings.

**Limit of descending sorting.** At $M=0.96$ and normalized chronological abilities $(6700,6900,10000,5900,5010,5040,5011)/10000$, $A$ beats $E$ by more than $10^{-6}$ but loses to $B$ by more than $10^{-6}$, verified by exact likelihoods.
