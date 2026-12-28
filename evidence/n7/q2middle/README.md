# Two high middle voters in decreasing order with a weak opener

Normalize abilities and posterior magnitudes by $M=a_7$ and write $t=M^2$.
With the strongest fourth, consider
$$
 A=(x,y,z,1,c,d,e),\qquad 0<x,e\le1/2<z<y<1,\quad 1/2<c,d<1.
$$
**$A$ is strictly suboptimal.** This excludes 24 words when $q=2$.
It allows either order of $c,d$ and either order of $x,e$.

## Active exchange

For $z\ge K_t(x/2,y)$ where $K_t(s,h)=(h+s)/(2+ts(h-s))$,
apply the [active comparison](../v3front/README.md#third-ballot-active-on-agreement)
to $(x,z,y,1,c,d,e)$. The domain is the same as in
[the one-high case](../v3high/README.md) except for $d$.
The [polynomial calculation](../six_midcopy/active.md) ends at vote four.
The [path secants](../seven_first/paths.md) allow remaining abilities up
to one.

Use $j=x/(2y)\le1/2$, $r=z/y\in[1/2,1)$ and scale $ty^2$.
The gate implies $r\ge K_{ty^2}(j,1)$. Bound the change of
$2(\rho-1/2)/M$ divided by $1-r$. Use the active limit at equality.
The exchange test rounds intervals out from $2^{-26}$ to $2^{-24}$.

## Centered comparisons

Let $v,w,h,j$ name the four voters $y,z,c,d$ in increasing order of the
midpoints of their current intervals, breaking ties by incumbent position.
Compare against the middle reversal and the fixed permutations
$$
 (v,h,j,1,w,x,e),\qquad (w,h,j,1,v,x,e),\qquad (v,w,j,1,h,x,e).
$$
The midpoint chooses the rivals for the box. Their ranks need not remain
ordered within it. Every second ballot is active since its ability exceeds
half the first. Account for third-ballot copying in either order with
[the stopped recursion](../u7xy/README.md#accounting-for-third-vote-copying).
When $x_L<1/16$, use the score through six for these last three rivals,
dropping a nonnegative final gain. This avoids a derivative division
at $x_L=0$. Otherwise include the seventh ballot even when $e>x$.

For each rival use $F=4(\rho_{\rm rival}-\rho_A)/M$, with truncation
as specified. At the rounded midpoint $p$ of the box $B$ test
$$
 F_L(p)+\sum_k\inf\big((B_k-p_k)[\partial_k F](B)\big)>0.
$$
Use partial derivatives in $(x,y,z,t,c,d,e)$. The fourth slot represents
$t$ in both orders. Restore every rival derivative to the incumbent
voter's position. In a truncated score the partial with respect to $e$
is zero. The piecewise derivative bounds include both one-sided limits
and apply on every segment to a feasible point.

## Coverage and checks

Start $y$ on each closed eighth above $1/2$. Use $[0,1/2]$ for $x,e$,
$[1/2,1]$ for $z,c,d$ and $[0,1]$ for $t$. Enforce $z\le y$ after each
split. At every node try the active test. From depth five also try
the centered comparisons. On failure bisect the direction contributing
the largest variation penalty for the best lower bound among positive
midpoint gaps. Without such a direction bisect a longest weighted side
with weights $(5,7,7,3,5,4,1)$. Both children include the split point.

The [integer verifier](verify.cpp) completed 4,359,488 visits to depth
31, with 731,382 active exchanges and 1,448,364 centered comparisons
succeeding. The arithmetic uses outward bounds with signed overflow traps.

Run `sh n7/q2middle/run.sh` from the project root with SymPy.
Append an eighth index 4 to 7 to replay one slab. The separate
[likelihood audit](check.py) compared 1,120 difference secants on
280 rational boxes, including 144 endpoints where the third voter
copies on agreement and 87 boxes with the truncated rivals.
These tests supplement the interval proof.
