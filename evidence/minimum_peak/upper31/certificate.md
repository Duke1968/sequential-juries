# Thirty-one voters, auxiliary comparison

Use the zero-scale update $x_e=(x+eh)/2$, $p_e=(1+ex/h)/2$ for $|x|<h$ and copying otherwise. Stop at quota 16 or after the 20 effective voters. Score the terminal $|x|$. The 11 fillers are omitted in this calculation.

The six type labels 1 through 6 have abilities $(108,184,408,200,1023,1024)/1024$ and multiplicities $(2,1,1,1,7,8)$. The unique maximizing type word is $12355555566666666514$. [Integer checker](cert.cpp) and [transcript](cert.out) establish a score gap above $2\cdot10^{-10}$. The [derivative checker](gradient.cpp) and [transcript](gradient.out) place the best unit derivative at position 17 with a margin above $0.00012$ over positions 10 through 16.

## Integer Bellman upper bound

For a remaining multiset of size $l$, track $r=3-$ negative count and $s=3-$ positive count, clipping each from below at $-1$. The positive quota remaining is $l-1-r$ when $r\ge0$, and at least $l$ otherwise. Thus $l\le r+1$ or $l\le s+1$ or $l=0$ is terminal. These terminal tests apply independently of the collapsed states. Mixed-radix indexing of remaining inventories spans $3\cdot2^3\cdot8\cdot9=1728$ codes.

At each state bound each possible continuation simultaneously by a piecewise-linear curve on $[-1,1]$ with mesh $1/1024$. Terminal values $|x|$ are exact. For other states, maximize over all available types at the grid nodes. Ballots may depend on the history in this upper bound. Copy intervals directly inherit the corresponding child curve. In an active cell, child arguments travel through half a child cell because every $h$ is grid-aligned. Let $U_i,W_i$ be the upper continuation values for positive and negative children at the two endpoints $i=0,1$. The linear interpolants are valid throughout the cell, including zero-probability boundaries. With $u$ denoting cell fraction and $\Delta=p_1-p_0$, their probability-weighted sum exceeds its endpoint chord by exactly
$$
u(1-u)\Delta[(W_1-W_0)-(U_1-U_0)].
$$
Consequently raising both endpoints by the positive part of this coefficient divided by four suffices. The nodewise maximum dominates every such raised chord. Induction proves the bound on every branch, without an assumption of convexity.

Values are integer ceilings in units $1/G$, $G=2^{38}$. With $H=1024h$, child evaluations use twice their grid tick values, $P_i=2G U_i$, $B_i=2G W_i$. The probability is $t_i/(2H)$ with $t_1=t_0+1$. Write $V_i=t_iP_i+(2H-t_i)B_i$. The raised bound in grid ticks is
$$
\left\lceil\frac{4 V_i+[(B_1-B_0)-(P_1-P_0)]_+}{16H}\right\rceil.
$$

## Exhaustion

Maintain all live paths of each fixed prefix, including the exact tally, the signed posterior on mesh $2^{-30}$, and upper probability ticks $2^{-52}$. The mesh is exact since at most 20 halvings follow dyadic inputs of denominator 1024. Starting with parent ticks $M$, put $a=\lfloor M p_+\rfloor$. Upper child ticks are $a+1,M-a$ on active ballots. Lower ticks in the witness evaluation are $a,M-a-1$, skipping zero parents. Copies retain the entire mass. The objective is nonnegative, so the directed bounds accumulate. For each extension subtract the chosen type and sum the corresponding Bellman ceilings times live upper masses, plus already stopped contributions. A bound below the witness lower score prunes every completion. At complete words the exact terminal payoffs are used. The mixed-radix recursion on available types counts every completion, including those under pruned prefixes.

All grid values are checked at most $2G$. Products within the raised formula stay below $2^{58}$. With $X=2^{30}$ and $J=X/1024$, active probability ticks use $M(hX+xX)/(2JH)$ with numerator at most $2^{83}$. The first integer division by $2J$ gives at most $2^{62}$ and the second division preserves the exact floor. Linear interpolation numerators are below $2^{60}$. Upper mass sums stay below $2^{52}+2^{20}$. Accumulated score ticks fit signed 128-bit integers. Even multiplying a score below $2^{91}$ by $10^{10}$ fits. The $10^{11}$ margin multiplier applies to a difference bounded by the lower score $\le 2^{90}$.

## Independent local derivatives

Every visited threshold is strict in the target. In the tree let $u,v$ be child values and $a,b$ their derivatives in the incoming signed posterior. With $p=p_+$, $q=1-p$, the active-node derivatives are
$$
V_x=(u-v)/(2h)+(pa+qb)/2,\qquad
V_h=x(v-u)/2+(pa-qb)/2\quad(h=1).
$$
Copies transmit the child input derivative. Terminal derivatives are $\operatorname{sgn} x$. Sum reach-weighted unit derivatives separately at each position.

The derivative checker rounds each output toward zero in units $2^{-52}$. Values err by at most 20 ticks per node. Since $1/h<10$, the input derivative error satisfies $E\le 1+200+E_{\rm child}/2$ ticks, hence at most 402 ticks. A unit derivative errs by at most $1+20+201=222$ ticks. The floored forward masses lose at most $2^{20}$ ticks summed at any depth. Each local unit derivative has magnitude at most six, and the aggregate derivative error per position is below $(6\cdot2^{20}+222)2^{-52}<2\cdot10^{-9}$. The check requires the tick-based gap above $0.00013$, giving the stated strict margin. Integer intermediate products use signed 128-bit arithmetic with $|V_x|\le10$ and local derivative bound six checked at every node.
