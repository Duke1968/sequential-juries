# Middle exchange with three high opening voters

Normalize by $M=a_7$ and put $t=M^2$. Take
$$
 A=(x,y,z,1,c,d,e),\quad 1/2<x<y,\quad 1/2<z<y,\quad
 1/2<\min(c,d),\quad 0<e<\min(c,d).
$$
**The order $A$ is strictly suboptimal.** This excludes 40 rank words when $q=1$ and 80 when $q=0$. The [copying comparison](../midcopy7/README.md) handles $z\le K_t(x/2,y)$, where $K_t(v,h)=(h+v)/(2+tv(h-v))$. Here we prove strict improvement by swapping voters two and three whenever $z\ge K_t(x/2,y)$, including equality.

Put $j=x/(2y), r=z/y,T=ty^2,\delta=1-r$. Then $1/4<j<1/2$, $1/2<r<1$ and $K_T(j,1)\le r$. The pre-exchange second and third votes are active up to boundary equality, and after exchange $j<r$ and $K_T(j,r)<1$. At the equality a dissent of zero probability contributes zero. For the difference in $2\rho/M$ divided by $\delta$, the [two-ballot moment inequality](../six_midcopy/active.md#1-the-first-four-votes) gives a through-four lower bound of
$$
 \frac{y^2(1+r)}{32}
 \left(1-\frac T4(2-T+(10-4T)j^2)\right).
$$
The [symbolic check](../six_midcopy/pair.py) verified 2,250 positive coefficients.

The suffix is unchanged in the exchange. Use the [active exchange calculation](../v3front/README.md#third-ballot-active-on-agreement) with the actual $c,d,e$. The moment bound uses only the first four ballots. The remaining changes are divided differences of weighted gains $(h-v)_+^2/(2h)$ on histories reaching votes five through seven. The [weighted recursion](../seven_first/paths.md) uses the clipped update at each threshold, both product identities, and the upper bounds on mass divided by magnitude. It allows every $0<h\le1$, with no small-voter cut. Initializing it after ballot three includes the entire change in future gains and the fourth-vote copying correction, which vanishes here. The [implementation](../v3front/active.cpp) takes the original $T$ and the actual global $t$ in the respective units. A positive lower bound on the total suffices since $\delta>0$.

## Coverage

The [driver](verify.cpp) covers $j\in[1/4,1/2]$, $r,y,c,d\in[1/2,1]$ and $e,t\in[0,1]$. It intersects $jy\ge1/4$, $ry\ge1/2$, $r\ge K_T(j,1)$ and $e\le\min(c,d)$ using outward rounding. Panel $i$ has $i\le32y\le i+1$. From depth six test the exchange. On failure bisect a longest weighted side in $(j,y,r,c,d,e,t)$ with weights $(5,4,4,4,3,0,3)$, replacing the zero by two from depth 34. Both children include the cut. No acceptance depends on the choice of splitting weights.

All 16 panels passed in 64,786,730 visits, with 32,393,373 strict leaves and maximum depth 29. Thus no split in the last ability was needed. The grid is $2^{-24}$, with signed overflow traps. Guards reject incomplete traversals. [Independent likelihood checks](check.py) cover 440 exact exchanges including all 120 rank words and 80 copying equalities.

Replay with `sh n7/midactive7/run.sh` from the repository root with SymPy installed. Append any panel indices $16,\dots,31$ for selected panels or `diagnostics` for the polynomial and likelihood checks.
