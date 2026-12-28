# Strongest third with voter four weakest among the last four

Write $M=a_7$, $t=M^2$ and normalize by $M$. The order
$$
 A=(x,y,1,w,c,d,e),\qquad
 1/2<x<y<1,\quad 1/2<w<e<\min(c,d)<1
$$
with all six nonmaximal abilities strictly below one is **strictly suboptimal**. This excludes $6!\,2/(2!\,4!)=30$ words in $q=0$.

## Exchanges and centered comparisons

Use $S=4(\rho-1/2)/M$. Along the exchange of voters four and seven replace $w,e$ by $w+s,e-s$, for $0\le s\le e-w$. Both coordinates lie in $[w_L,e_U]$. Compute the derivative ranges on this enlarged box and require
$$
 \inf\partial_4S>\sup\partial_7S .
$$
This proves strict improvement by integration. With the strongest ability omitted from the coordinate list, the derivative entries in [the common code](../q2sixlow/verify.cpp) are 2 and 5, indexed from zero.

The second test uses the [same centered calculation](../q0fifth/README.md#two-comparisons) with this new exchange as a rival. Order the six nonmaximal abilities by their midpoints rounded down, breaking ties by incumbent position. Try local rank words
$$
 3456210,\quad2456310,\quad2356410,\quad
 3465210,\quad3564210,\quad4563210
$$
and $(x,y,1,e,c,d,w)$. Holding the most favorable midpoint permutation fixed throughout the box $Q$, require the lower bound
$$
 \underline{F(p)}+\sum_i\inf\big([\partial_i F](Q)(Q_i-p_i)\big)>0
$$
for its score advantage $F$ and rounded midpoint $p$. Restore the derivatives to coordinates $(x,y,w,c,d,e,t)$ before subtracting.

For the [strongest-third recursion](../q2open/old.hpp) a fourth voter of ability $W$ can copy on any ordering with incoming magnitude $Z\ge W$. The through-four correction $-(Z-W)_+^2/W$ has derivatives $-2r,r(2+r)$ with $r=(Z-W)_+/W$ in $Z,W$. On copying, continue at the same magnitude with the favorite's lead increased by one. The fifth voter may observe even after a fourth copy. In particular the exchange test includes both branches over the full interval between $w$ and $e$. For [strongest-fourth rivals](../u7xy/README.md#accounting-for-third-vote-copying) the third ballot may copy. In either order the second ballot is active since every ability exceeds half. Value continuity and inclusion of one-sided derivatives justify integration through all copying thresholds.

Simply moving the strongest voter fourth can lose. At normalized chronological abilities $(97,99,100,73,76,75,74)/100$ with $M=0.16$, $A$ beats the third–fourth swap by more than $1/2000$ and loses to the fourth–seventh swap by more than $1/25000$ [in exact arithmetic](check.py).

## Replay

Start all abilities in $[1/2,1]$ and $t$ in $[0,1]$. Use closed eighths $j,i$ for $w,c$ with $4\le j\le i\le7$. Intersect $x\le y$ and $w\le e\le\min(c,d)$ on every box. The [driver](verify.cpp) tests centered comparisons from depth four, first trying the exchange from depth nine when $e_U-w_L\le1/8$. Otherwise split the largest positive center penalty if available or bisect a longest weighted side with weights $(5,6,6,5,5,3,2)$. Children share the cut. Use outward rounding at scale $2^{26}$ and signed-overflow traps. Unresolved terminal boxes abort.

All ten products passed in 2,745,626 visits to depth at most 28. An independent replay of the released driver reproduced every panel count and depth. The fourth–seventh derivative certified 16,951 leaves and the centered test certified 1,355,867.

Run `sh n7/q0fourth/run.sh` from the workspace root. Append `coverage` for the interval traversal, `j i` for a single product, or `diagnostics` for [independent rational checks](check.py). These verify 336 score bounds, 168 exchange bounds and 168 directional secants, including 21 fourth-vote threshold crossings.
