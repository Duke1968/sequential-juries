# Two suffixes for a high fourth voter

Let $M=a_7$, $T=M^2$. Fix an opening $M(x,y,1,w)$ with $1/2<x<y<1$ and
$w\ge7/8$. Assume the remaining abilities $0<a_0<b_0<c_0\le M/2$ and put
$v=K_y(x/2)$, $u=K_1(v)$ using the [normalized posterior](../q4thirda/README.md#histories).

**Claim.** If either $y\le w$ or $u\le w-1/16$, a completion with $a_0$
last attains the best fixed-prefix score. The second condition holds for
all $w\ge15/16$. In particular this removes suffix $021$ for prefix $3465$
at $w\ge7/8$, and for $3564,4563$ where the second condition holds.

Use the [weighted comparison](../q4thirda/README.md#weighted-comparison)
unchanged. We verify the altered hypotheses explicitly. The magnitude
$v$ is at most $3/4$, and $u\le7/8$. Both exchanged signs through four
are active at all relevant interior points. In the ordered case,
$u\le1/2+3w/8$ gives $w-u\ge3/64$. In the other case $w-u\ge1/16$.
At $++--$ the magnitude is at least $1/2$ in units of $M$. Indeed
$z=K_1(-v)\ge(1/4)/(2-21T/16)$ gives
$z(2-Tw+Tz)\ge1/4\ge2(1-w)$, so $K_w(z)\ge1/2$.

Let $c=c_0/M,\ t=c_0^2$. In units of $c_0$ the trailer magnitude
$h=K_w(-u)/c$ is at least $3/64$. For the smaller opening-split tie
$r=K_w(-s)/c$, where $s=K_1(K_y(-x/2))\le3/4$, take $w=7/8,s=3/4$ to get
$$
 r\ge\frac{1/8}{1-39T/64}\ge\frac{1/8}{1-575t/256}.
$$
Thus the original informative-tie bound applies. At $h\ge3/16$ the old
trailer condition $h\ge(1/16)/(1-325t/128)$ holds for $t\le1/4$.

The [additional verifier](mass.cpp) uses precisely the old step heights
and [inequalities](../q4thirda/bounds.md). For $1/32\le h\le3/16$ verify
the trailer credit on five closed thirty-seconds, the two spacing coordinates
in ordered quarters, with no scale cap beyond $t\le1/4$. The constant of
the first step extends to $h=1/32$. For the mass inequality take the old
28 closed slabs of width $1/32$, $x,y\in[1/2,1]$, $w\in[7/8,1]$,
$T\in[0,1]$. Propagate $x\le y$ and either $y\le w$ or $w\ge u+1/16$ by
monotone endpoint evaluation. The two panels use the original weights and
shared endpoints. The resulting strict comparison holds when $a_0$ can
observe as voter five. When it always copies, descending suffices.

| Additional test | Visits | Accepted | Depth |
|---|---:|---:|---:|
| $u\le w-1/16$ | 129,745 | 64,550 | 39 |
| $y\le w$ | 50,090 | 25,059 | 16 |
| Trailer | 378,393 | 189,204 | 24 |

Run `sh n7/v3third/mass.sh` from the root in addition to the original
[q4thirda replay](../q4thirda/run.sh).

**Limit.** At $(200,225,375,876,998,999,1000)/100000$, order $4563021$
beats both $4563120$ and $4563210$ by over $9/10^8$, but loses to
$3456210$ by over $46/10^6$. The [exact test](edge.py) therefore rules out
the unrestricted fixed-prefix comparison even with $w>7/8$.
