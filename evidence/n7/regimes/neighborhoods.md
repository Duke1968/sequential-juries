# Eight explicit regions of strict optimality

Let $a$ be the center given by each vector of numerators divided by $d$. Within the indicated **closed** sup-norm radius of $a$, the listed order is uniquely optimal. Digits are zero-based ranks.

| Order | Numerators | $d$ | Radius |
|---|---|---:|---:|
| 3456210 | 1,6,7,10,11,12,13 | 19 | $10^{-6}$ |
| 2456310 | 1,2,3,4,5,6,7 | 13 | $8\cdot10^{-8}$ |
| 2356410 | 1,8,9,13,14,15,16 | 25 | $10^{-7}$ |
| 3456120 | 18,19,20,30,49,52,53 | 57 | $7\cdot10^{-9}$ |
| 3465210 | 2,3,4,12,14,15,16 | 62 | $10^{-9}$ |
| 3564210 | 10,13,14,104,105,106,118 | 1237 | $3\cdot10^{-10}$ |
| 4563210 | 4,5,6,1076,1077,1088,1367 | 4222 | $10^{-13}$ |
| 3465120 | 56,57,58,137,177,178,192 | 1127 | $8\cdot10^{-12}$ |

The proof uses exact finite comparisons at the centers and an analytic perturbation bound throughout each neighborhood. The radii are conservative.

## A common continuity estimate for all orders

Let the abilities move linearly from $a$ to $a'$ over $s\in[0,1]$, with $d_*=\|a'-a\|_\infty\le a_1/2$. Assume both endpoints are strictly ordered in $(0,1)$. Then for every fixed order
$$
 |\rho(a')-\rho(a)|\le L(a)d_*,
 \qquad L(a)=\frac74+\sum_{j=1}^7\frac{3(7-j)+4}{8a_j}. \tag{1}
$$

Use the [physical posterior formulas](separated.md). Denote the two signed children at incoming bias $v$ by $r=K(v,b)$ and $-u=-K(-v,b)$, with probabilities $P=P(v,b)$ and $1-P$. The conditional expected absolute derivative of the signed child in $v$ is at most one. Both derivatives are nonnegative and differentiating $Pr-(1-P)u=v$ gives their weighted sum $1-P_v(r+u)\le1$. The expected absolute derivative in $b$ is at most $1/2$, since
$$
 P r_b+(1-P)u_b
 =\frac{2(1-v^2)^2}{(2-v^2)^2-b^2v^2}\le\frac12
$$
by $v^2(4-3v^2-b^2)\ge0$. The same bounds hold on copying, with derivatives one and zero. Freeze both the tally and bias once a majority forms.

Let $J_i$ be the expectation at the current parameter of the absolute derivative in $s$ of the bias at depth $i$, differentiating each history separately. By the chain rule $J_i\le J_{i-1}+d_*/2\le i d_*/2$. For the history probabilities themselves, let $T_i$ be half the sum of absolute derivatives of their masses. Since $0\le P_v\le3/(4b)$ and $|P_b|\le1/(2b)$, differentiation of the two child masses gives
$$
 T_i\le T_{i-1}+\frac{3J_{i-1}}{4b}+\frac{d_*}{2b}.
$$
Both sequences start at zero. The payoff above $1/2$ is half the final absolute bias. Its derivative within each history contributes at most $J_7/2$. Its range is $[0,1/2]$, so mass changes contribute at most $T_7/2$ by zero total derivative of mass. Bound $b$ below by half its starting ability and pair the largest coefficients with the smallest abilities. This gives (1) on smooth pieces.

The finite vote tree has piecewise rational transition functions with finitely many pieces along this segment. An identically binding threshold uses the copying branch. At any change the impossible branch has vanishing mass and the surviving bias converges to the copying value. Thus reliability is continuous and the derivative bound integrates across all switches.

## Applying the estimate

Let $\Delta$ be the strict lower bound for the gap at a center from [the exact comparison](../search/gaps.csv). If $2L(a)d_*\le\Delta$ the winner remains strictly optimal by (1) applied twice. The [radius calculation](neighborhoods.py) intersects this bound with one third of the smallest adjacent gap including 0 and 1, then rounds down to one significant digit. [Exact data](boxes.csv) include the rational gaps used in this calculation.
