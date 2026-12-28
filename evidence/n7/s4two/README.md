# A high fifth voter and a descending weak opening

Normalize by $M=a_7$, put $t=M^2$, and write the order $(x,y,z,1,c,d,e)$. Suppose
$$
 9/64\le y<x\le1/2,\quad x\le2y,\quad
 1/2<z,c<1,\quad \max(z,c)\ge8/13,\quad 0<e\le d\le1/2.
$$
A fixed rival wins strictly. For $y\le9/64$ use [the small-opening comparison](../r4small/bounds.md). At $x\ge2y$ voter two always copies. Thus for fully informative orders $ij46$ or $ij56$ with descending suffix and four weak voters, only $i<j$ needs consideration in this sector.

## Combining votes four and five

Use expected posterior magnitude in units of $M$, i.e. $2(\rho-1/2)/M$. A live ballot of ability $h$ has gain $(h-v)_+^2/(2h)$ from magnitude $v$. Write
$$
 D(v,h)=2+tv(h-v),\qquad K(v,h)=(h+v)/D(v,h),\qquad
 P(v,h)=(h+v)D(v,h)/(4h)
$$
for active updates at signed input $v$.

Compare the opening reversal $(y,x)$ to $(x,y)$. Set $r=y/x$, $\delta=1-r$, and use dots for new minus old divided by $\delta$. Given a history through three, write $v$ for its magnitude, $B=v^2$, $m$ for the posterior favorite's margin. Voter four is active. Write $k$ for its output magnitude. If vote five is live then
$$
 k+\frac{(c-k)_+^2}{2c}
 =\frac{c^2+k^2-(k-c)_+^2}{2c}.
$$
At a stopped majority replace $(k-c)_+^2$ by $(k-c)^2$. On fourth-vote dissent $k\le1/2<c$ and the majority remains open. Each informative vote favors its own side afterwards, and unanimity at three implies $m=3$. Thus, with $R_m(u)=u^2$ for $m=3$ and $R_m(u)=u_+^2$ otherwise, the conditional value through five equals
$$
 \frac{c^2+M_1(B)-P(v,1)R_m(K(v,1)-c)}{2c}.
$$
Here $M_1(B)$ is the [fourth output's expected square](../six_fourinc/moment.md) with parameter $t$. Write
$$
 M_1(B)=\tfrac14+A B+L(B),\quad
 A=\frac{12-4t+t^2}{16},\quad
 L(B)=\frac{t B^2[16-t(8-t^2)-tB(12-4t+t^2)]}
 {16[(2-tB)^2-t^2 B]}.
$$
This isolates the common constant and the main linear part before bounding any history separately.

## Secant certificate

The [opening bound](../seven_fourinc/exchange.md) gives $\dot{\mathbb E B}/2\ge G$. This follows from the [opening moment inequality](../six_fourinc/moment.md) and the supporting lines for the [third-vote expected square](../six_fourinc/README.md#opening-exchange-in-row-three). It applies here since $r\ge1/2$ and the fourth voter is strongest. Start the lower bound at $AG/c$.

On each history through three, with path weight $w$, add the divided difference of
$$
 \frac{w L(B)-w P(v,1) R_m(K(v,1)-c)}{2c}.
$$
Use $\dot L=\dot B(M_1'(\xi)-A)$ for intermediate $\xi$, with the same increasing derivative formula as in the opening bound and $M_1'(0)=A$. For $R_m$ use the exact square secant at $m=3$. Otherwise the secant lies between the endpoint derivatives and between zero and the sum of the two positive parts, attaining that sum if both arguments are nonnegative. The magnitude and probability secants for ballot four use active formulas throughout.

Continue the [weighted path recursion](../seven_first/paths.md) through the end, adding only gains at votes six and seven. For a product $fg$ intersect the enclosures from $\dot f g+f'\dot g$ and $\dot f g'+f\dot g$, where primes denote rival values. Copying and zero-mass branches use the [clipped secants and mass ratios](../six_front/README.md#small-abilities). The seventh ballot contributes only on a tie. The entire opening reversal stays fixed across histories.

A second test, available when $z<c$ and $x\le3/8$ or whenever $z>c$, uses [the direct comparison](../r4small/bounds.md). Bound the incumbent with the final triple raised to $(c_U,d_U,d_U)$, using monotonicity of [decreasing triples](../sorted_three/README.md). Start a rival with one of $x,y,d$, then $\min(z,c),\max(z,c),1$, then the other two in decreasing order, finally $e$. Prefix lower bounds through four or six suffice. No ordering of $e$ relative to $x,y$ is required.

## Exhaustive check

[verify.cpp](verify.cpp) partitions $x,z$ into closed eighths starting at $9/64,1/2$ respectively. Split by which of $z,c$ is larger, imposing the lower bound $8/13$ on the larger one. Use the direct test where available. For remaining boxes apply the combined reversal bound above, except when $z\ge c$ in the second panel and $c_U\le11/16$. In that case use the [original reversal bound](../seven_fourinc/exchange.md) with its gains starting at five, without the expected-square correction. All parameters meet that bound's hypotheses of $1/2\le r<1$ and strongest fourth.

Bisect a longest weighted side in $(x,r,z,c,d,e,t)$. In the first panel use weights $(5,4,3,4,3,1,1)$ at $x\le3/8$ and $(4,5,4,5,5,1,1)$ otherwise. In the second panel use $(25,10,30,40,10,1,10)$. Intersect with $xr\ge9/64$, the panel and $e\le d$ by outward endpoint bounds. The $2^{-24}$ grid lifts exactly to $2^{-26}$ for the direct test. Closed $r=1$ endpoints only enclose limits of divided differences. The run used signed integer overflow traps and fatal limits on depth and visits.

| Panel | Visits | Maximum depth | Reversal leaves | Direct leaves |
|---|---:|---:|---:|---:|
| $z\le c$ | 2,330,440 | 25 | 850,225 | 315,001 |
| $z\ge c$ | 13,382,466 | 29 | 3,247,410 | 3,443,829 |

From the workspace root, with a C++17 compiler,

```sh
c++ -std=c++17 -O3 -ftrapv n7/s4two/verify.cpp -o /tmp/s4two
/tmp/s4two
c++ -std=c++17 -O3 -ftrapv n7/s4two/probe.cpp -o /tmp/s4two-probe
python3 -B -m n7.s4two.check /tmp/s4two-probe
```

The separate [probe](probe.cpp) and [check](check.py) compare the maximum of the two reversal bounds and the direct decisions with exact likelihoods. All 480 rational cases passed, including opening copies, nearly equal abilities and tiny last voters. There were 473 successful direct tests in this sample. These diagnostics supplement the exhaustive interval proof.
