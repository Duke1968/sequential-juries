# The first–seventh comparison with all abilities high

Normalize by the maximum $M$ and put $t=M^2$. For strict profiles with every normalized ability above half, consider

$$
 A=(x,y,1,w,c,d,e),\qquad x<y,\qquad x<e<\min(w,c,d).
$$

The [interval proof](verify.cpp) excludes $A$ strictly. These are 30 words. The lowest rank goes first. Any of five other nonmaximal ranks can go second. The lowest of the remaining four goes last, with six permutations of the other three.

## Comparisons

Write $S=4(\rho-1/2)/M$. Move the first and last voters along $(x+s,e-s)$, $0\le s\le e-x$, widening both abilities to $[x_L,e_U]$. In [the derivative evaluator](../q2sixlow/verify.cpp), entries 0 and 5 refer to these voters in the coordinates $(x,y,w,c,d,e,t)$. A lower bound on entry 0 above the upper bound on entry 5 gives strict improvement by integration. The moving opener can cross $y$ since the second ballot remains active throughout.

A second test takes the rounded midpoint $p$ and sorts the six nonmaximal slots there, breaking ties by slot index. In these ranks try

    3456210  2456310  2356410  3465210  3564210  4563210

and also $(e,y,1,w,c,d,x)$. Use the rival with largest positive lower bound on the score difference $F$ at $p$. Keep its slot permutation fixed throughout the box $Q$, even if the ranking changes. Enclose the score derivatives in the original coordinates and require
$$
 \underline{F(p)}+\sum_i\inf\left((Q_i-p_i)\,\partial_i F(Q)\right)>0.
$$

Continuity and one-sided derivatives on segments justify both comparisons at copying thresholds. The evaluators and fourth-copy correction are as in [the fifth-voter proof](../q0fifth/README.md#fourth-vote-copying). With the strongest third its input magnitude is at most $3/4$. A copy at four preserves public magnitude and adds one vote for the favorite, with the continuation retained to quota. [Strongest-fourth rivals](../u7xy/README.md#accounting-for-third-vote-copying) allow a copy at three. No ordering of $w,c,d$ is assumed.

## Coverage

Use closed eighths $j\le8w\le j+1$, $i\le8x\le i+1$ for $4\le i\le j\le7$ since $x<w$. Other normalized abilities start in $[1/2,1]$, with $t$ in $[0,1]$. Clip only by $x\le y$, $x\le e\le\min(w,c,d)$. Use the midpoint test from depth four, giving priority at depth nine or greater to the exchange when $e_U-x_L\le1/8$. A failed box splits at an integer midpoint, retaining both endpoints. The cut maximizes an adverse midpoint contribution when available and uses a weighted longest side otherwise. Intervals round outwards at scale $2^{26}$ with signed-overflow traps. Unresolved terminal boxes abort.

Run `sh n7/q0first/run.sh` from the workspace root. Append `coverage` for the ten interval products, `j i` for one product or `diagnostics` for the [rational joint-likelihood checks](check.py). These compare 336 values, 168 first–seventh secants and 168 directional bounds, including 21 fourth-vote threshold crossings.

All ten products passed in 8,952,664 visits to depth 29, with 2,996,508 centered leaves and 1,479,829 exchanges. The released driver reproduced every count and depth on replay.
