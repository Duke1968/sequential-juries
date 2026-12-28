# A high fifth voter at $q=2$

Normalize by $M=a_7$ and put $t=M^2$. Consider
$$
 A=(x,y,z,1,c,d,e),\qquad 0<e<d\le1/2<\min(x,y,z,c),\quad x<y.
$$
The following comparisons use strict abilities and include every copying threshold.

## Decreasing middle pair

**If $y>z$, $A$ is strictly suboptimal.** This excludes
`2436510`, `2536410`, `2546310`, `3426510`, `3526410`, `3546210`, `4526310` and `4536210`.

Let $K_t(s,h)=(h+s)/(2+ts(h-s))$, with $s$ signed. Split at $v=K_t(x/2,y)$, the larger posterior magnitude after two votes.

### Case $z\ge v$

Swap votes two and three. The [active calculation](../v3front/README.md#third-ballot-active-on-agreement) applies with the [high-fifth continuation](../v3high/README.md). Write $j=x/(2y), r=z/y, T=ty^2$. Then
$$
 1/4<j<1/2<r<1,\qquad K_T(j,1)\le r.
$$
The incumbent's second and third votes are active up to the threshold. The rival's corresponding inputs satisfy $j<r$ and $K_T(j,r)\le r<1$. Thus [the moment inequality](../six_midcopy/active.md#1-the-first-four-votes) gives the following lower bound for the increase of $2(\rho-1/2)/M$ through four divided by $1-r$:
$$
 \frac{y^2(1+r)}{32}\left(1-\frac T4[2-T+(10-4T)j^2]\right).
$$
[Weighted path secants](../seven_first/paths.md) bound all subsequent gains through quota. They allow arbitrary remaining abilities at most one. Neither step requires $x\le1/2$ or $c\le1/2$.

[The driver](active.cpp) invokes the same `front::Exchange::margin` on four closed eighths of $y$ from half to one. Use the displayed $j,r$ ranges with endpoints, $1/2\le c\le1$, $0\le e\le d\le1/2$ and $0\le t\le1$. Intersect $jy\ge1/4$, $ry\ge1/2$, and $r\ge K_T(j,1)$. Bisect a longest weighted side in $(j,y,r,c,d,e,t)$ with weights $(5,6,4,4,3,1,2)$ until the lower bound is strictly positive.

### Case $z\le v$

Compare the full incumbent raised to $e=d$ against
$$
 (\min(x,z),\max(x,z),y,1,c,d)
$$
through six, appending $e$ to the actual rival. Both replacements lower the comparison margin by nonnegativity and monotonicity of the last gain. The order of $x,z$ matters. For chronological abilities $99(98,99,51,100,60,32,18)/10000$, the incumbent beats the plain second–third swap by more than $3/10000$ but loses to the displayed prefix by more than $1/200$ [in exact arithmetic](check.py).

Use the [centered comparison](../u7xy/README.md#accounting-for-third-vote-copying) in units $4(\rho-1/2)/M$ with the appropriate permutation on each side of $x=z$. Both second abilities are at least half, so the second votes are active. Every third input is at most $3/4$, since the opening posterior is at most $1/2$. Thus $1-tu^2\ge7/16$ in the moment recursion at input $u$. The derivative hulls include both branches at copying thresholds, and integration along segments from the center remains valid across them. Differentiate both occurrences of $d$ together for the incumbent. For $d_L<1/32$, replace them both by the fixed $\max(d_U,1/32)\le c$ using [pair monotonicity](../sorted_three/pair.md).

[The copying driver](copy.cpp) starts $x,y,z,c$ in $[1/2,1]$, $d$ in $[0,1/2]$, $t$ in $[0,1]$. Propagate $x,z\le y$, $z\le v$ and the chosen order of $x,z$. From depth five try the strict centered bound. Otherwise bisect the largest adverse derivative term when available, or a longest side with weights $(5,6,7,2,5,4)$ on $(x,y,z,t,c,d)$.

## Increasing triple

For $x<y<z$ with $z>c$, the rank word is one of `2356410`, `2456310`, `3456210`. The sole other word is `2346510`, where $x<y<z<c$.

**In the latter case one of the three listed rivals strictly beats $A$.** Apply the [third–fifth comparison](../v3promote/method.md) with $x>1/2$ and $c>1/2$, dropping the earlier ratio cutoff. The exact comparisons are

| Rival | Test |
|---|---|
| $(x,y,c,1,z,d,e)$ | Exchange secant retaining the actual $e$ |
| $(x,z,c,1,y,d,e)$ | Direct or centered |
| $(y,z,c,1,x,d,e)$ | Direct or centered |

The hypotheses used by the calculations persist. In all four orders the first three increase, the fourth is strongest, and the fifth can copy only where all later gains vanish. In particular the third input is at most $3y/4$ in $A$, strictly below $z<c$. The [secant calculation](../v3promote/secant.hpp) only requires an active third ballot in both orders and later $d,e\le z$. It bounds the score increase divided by $c-z$ on the strict side, including boxes touching equality. For the direct and centered tests the sixth ability is $d$ in both rivals. Thus $e/d\in[0,1]$ gives the same [terminal correction](../t4zc/README.md#recovering-the-last-gain), without any comparison between $c$ and $8/13$.

[The driver](promote.cpp) uses ten products of closed eighths $i,j$ for $x,z$ with $4\le i\le j\le7$, propagating $x\le y\le z\le c$. The other coordinates start at $y,c\in[1/2,1]$, $d\in[0,1/2]$, $t\in[0,1]$. It uses [the same tests, ratio subdivisions and splitting rules](../v3promote/method.md#arithmetic-and-traversal) in mode zero. Each test either certifies a single fixed rival for the box or allows further subdivision.

## Replay and audit

The three interval drivers use outward integer rounding, signed-overflow traps, closed bisections and failing terminal guards. Arithmetic uses denominator $2^{24}$ in the active comparison and $2^{26}$ otherwise.

| Test | Starting products | Visits | Strict leaves | Maximum depth |
|---|---:|---:|---:|---:|
| Active exchange | 4 | 14,193,606 | 7,096,805 | 32 |
| Copying comparison | 2 | 198,111 | 98,407 | 21 |
| Promotion | 10 | 14,919,384 | 7,459,697 | 40 |

The promotion leaves split into 6,326,797 exchange bounds and 1,132,900 centered comparisons. No direct-only leaf was needed. The complete traversals used sources identical to the released drivers after adjusting relative include paths. C++17 checks included the prohibition on C++20 extensions.

Run `sh n7/q2early/run.sh` from the workspace root with SymPy available. Append `active i`, `copy`, or `promote i j` for individual products, or `coverage` for all interval traversals. The `diagnostics` option checks the 2,250 positive polynomial coefficients and [rational comparisons](check.py) against independent conditional likelihoods. It tested 278 active margins, 150 copying comparisons including 72 shared thresholds, 504 promotion lower bounds and the reversal obstruction.
