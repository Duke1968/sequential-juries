# Rotation after three votes

Let $v$ be the normalized posterior magnitude, $m$ the signed margin toward its favorite, and $\Delta_m(v)$ the improvement in expected final normalized magnitude from replacing $b,1,c,d$ by $1,\operatorname{desc}(b,c,d)$, where $c\ge d$. The gain from asking $h$ is $g_h(v)=(h-v)_+^2/(2h)$. A sign $i$ relative to the favorite sends the margin to $1+im$.

## The copying region

For $v\ge b$ we have
$$
 \Delta_3(v)\ge g_1(v),\qquad \Delta_{1}(v),\Delta_{-1}(v)\ge0.
$$
At margin three, copying stops the old tally. For the other margins both orders observe the strongest at the same magnitude. Let $h\ge j$ be the first two remaining abilities in the new order, so $h\ge c$, $j\ge d$. We can discard the new last voter's nonnegative gain.

* For $m=1$, confirmation by the strongest stops the old tally. On dissent the old order has at most the unrestricted gains of $c,d$, and both $h,j$ act in the rival since its margin is zero.
* For $m=-1$, after either strongest ballot the old margin is one. The gain from $c,d$ includes $d$ only on dissent at $c$. In the rival the margin is zero on confirmation and two on dissent. In the latter case $j$ likewise acts only on dissent at $h$.

The unrestricted two-voter value increases weakly in each ability. The last decision's value $|s|+g_j(|s|)$ is convex in the signed posterior $s$. Increasing the first ability spreads the posterior endpoints outward while preserving their mean. For the restricted value at input $r$, it suffices to show monotonicity of
$$
 T(h,j)=g_h(r)+p_-g_j(K_-),\quad
 D=2-tr(h+r),\quad K_-=(h-r)/D,\quad p_-=(h-r)D/(4h)
$$
when $h>r$, extending by zero below. Clearly $T$ increases weakly in $j$. In $h$ we have $p_-'\ge0$, $g_j'\ge-1$ and
$$
 p_-K_-'=\frac{(h-r)(1-tr^2)}{2hD}
 \le\frac{h-r}{2h}\le\partial_h g_h(r)
$$
since $D-(1-tr^2)=1-thr\ge0$. This proves the copying claims.

## Active region certificate

For $v<b$ the [verifier](verify.cpp) proves the following strict lower bounds. Shared endpoints belong to both charts.

| $b$ at most | $m$ | $v$ | Bound | Visits | Depth |
|---|---:|---|---:|---:|---:|
| $9/20$ | 3 | all | $7/64$ | 1,687,531 | 30 |
| $9/20$ | 1 | $[0,1/8]$ | $-.036$ | 6,565 | 29 |
| $9/20$ | 1 | $[1/8,1/4]$ | $-.027$ | 25,191 | 27 |
| $9/20$ | 1 | $[1/4,3/8]$ | $-.018$ | 47,209 | 24 |
| $9/20$ | 1 | $[3/8,9/20]$ | $-.009$ | 34,397 | 21 |
| $9/20$ | -1 | all | $-.036$ | 139,813 | 31 |
| $1/2$ | 3 | all | $1/12$ | 171,491 | 23 |
| $1/2$ | 1 | all | $-.043$ | 12,331 | 32 |
| $1/2$ | -1 | all | $-.043$ | 84,545 | 33 |
| $1/2$ | 1 | $[1/8,3/16]$ | $-.032$ | 22,143 | 27 |
| $1/2$ | 1 | $[3/16,1/4]$ | $-.0275$ | 44,043 | 24 |
| $1/2$ | 1 | $[1/4,5/16]$ | $-.0225$ | 101,313 | 38 |
| $1/2$ | 1 | $[5/16,3/8]$ | $-.0188$ | 42,629 | 23 |
| $1/2$ | 1 | $[3/8,7/16]$ | $-.0125$ | 82,529 | 25 |
| $1/2$ | 1 | $[7/16,1/2]$ | $-.0075$ | 48,339 | 21 |
| $1/2$ | -1 | $[.11,1/2]$ | $-.035$ | 231,771 | 46 |
| $1/2$ | 3 | $[3/16,1/2]$ | $.11$ | 515,937 | 26 |

At margin three use the [stopped recursion](../seven_latest/certificate.md) directly. At the other margins the incumbent always reaches ballot five. Let $V$ be its magnitude after $b$. The incumbent's advantage through five over the rival through four is
$$
 \frac{\mathbb E V^2-v^2}{2}
 =\frac{(b^2-v^2)(1-tv^2)^2}{2((2-tv^2)^2-t^2v^2b^2)}
 \le\frac{b^2-v^2}{8}.
$$
The equality follows from the two possible updates. In the denominator the bracket exceeds $4(1-tv^2)^2$ by $tv^2(4-3tv^2-tb^2)\ge0$. Subtract this upper bound and the old continuation after five from the new continuation after four. At each node take the probability endpoint less favorable to the desired comparison.

Start $v,b$ in the table ranges, $c,d,t\in[0,1]$. Intersect with $v\le b$ and $d\le c$. Bisect a longest weighted side in $(v,b,c,d,t)$ using weights $(4,3,6,4,1)$ and a shared midpoint. Arithmetic rounds outward on the $2^{-24}$ grid with signed overflow trapping. Comparing an integer lower endpoint strictly above a truncated grid threshold suffices.

The interval traversal is part of the proof. The independent Python checks cover the scalar combinations and selected exact scores.

```sh
c++ -std=c++17 -O3 -ftrapv n7/seven_fifth/verify.cpp -o /tmp/seven_fifth
/tmp/seven_fifth
python3 -B -m n7.seven_fifth.check
```
