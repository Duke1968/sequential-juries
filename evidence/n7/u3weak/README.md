# Two weak openings, two high voters after the strongest

Divide abilities and posterior magnitudes by $M=a_7$, put $t=M^2$ and consider
$$
 (x,y,z,1,h,d,e),\qquad x,y,e\le1/2<z,h,d,\quad x\le2y,\quad \max(z,h,d)\ge8/13.
$$
Let $u<v<w$ be $z,h,d$ in increasing order, $H=\max(x,y)$ and $L=\min(x,y)$. **The fixed rival $(u,v,w,1,H,L,e)$ wins strictly.** When $q=3$ this excludes 36 orders with suffix $cba$ or $bca$ and seven informative ballots. At $x\ge2y$ voter two always copies. This is a computer-assisted comparison.

The [three-high extension](high.md) covers $q=2$ with a different final triple.

## A polynomial bound through four

Use units $4(\rho-1/2)/M$. At magnitude $r$ and ability $s$, use
$$
 D(j,s)=2+tj(s-j),\qquad K(j,s)=(s+j)/D(j,s),\qquad P(j,s)=(s+j)D(j,s)/(4s)
$$
at $j=\pm r$ on activity. Write $B(x,y)$ for the random squared posterior after $x,y$. Its mean is $M_y(x^2/4)$, where the [conditional second moment](../six_fourinc/moment.md) from squared input $X\le s^2$ is
$$
 M_s(X)=X+\frac{(s^2-X)(1-tX)^2}{4(1-tX)-t^2 X(s^2-X)}.
$$
By [differentiation](../six_fourinc/README.md#opening-exchange-in-row-three), $M_s$ is convex with slope at least $m_s=(12-4ts^2+t^2s^4)/16$. For $s'\ge s$,
$$
 M_{s'}(X)-M_s(X)\ge (s'^2-s^2)(1-tX)/4.
$$
The difference has numerator $4(s'^2-s^2)(1-tX)^3$ over the two denominators, each at most $4(1-tX)$.

**Increasing convex order.** Raising the second ability and then the first from $(x,y)$ to $(u,v)$ increases $B$ in increasing convex order. To check expectations of $(B-b)_+$ for $b\ge0$, consider input $r$ to ability $s\ge r$.

* Increasing $s$ raises both support points $K(\pm r,s)^2$, while $P=P(r,s)$ falls. The upper point's weighted square $P K(r,s)^2=(s+r)^3/(4sD(r,s))$ increases. Its derivative has sign $4s-2r+tr(s^2-4sr+r^2)\ge 2s-2trs^2\ge0$. Thus the upper contribution $(P K(r,s)^2-Pb)_+$ increases, as does the lower contribution.
* Increasing $r$ raises the upper point and its probability. This suffices for strikes at or above the old lower point. Below it the old expectation equals the old mean minus $b$, and the mean increases by the moment formula.

These comparisons suffice by piecewise linear approximation of increasing convex functions. In particular
$$
 \Delta=\mathbb E B(u,v)-\mathbb E B(x,y)\ge [m_v(u^2-x^2)+(1-tx^2/4)(v^2-y^2)]/4.
$$
Also $\mathbb E B(u,v)\le (4v^2+3u^2)/16$ by the moment formula and $t(v^2+3u^2/4)\le4$.

**Changing the third voter first.** Through four the score is one plus the expected third squared posterior. First raise $z$ to $w$ on the old opening. Then change the opening with $w$ fixed. Every third input in these two steps is within ability. For the second step use the increasing convex function $M_w(X)-m_w X$. The total increase is at least
$$
 \begin{aligned}
 &m_w\Delta+\frac{w^2-z^2}{4}(1-t\mathbb E B(x,y))\\
 &\quad=\left(m_w+\frac{t(w^2-z^2)}4\right)\Delta+\frac{w^2-z^2}{4}(1-t\mathbb E B(u,v))\\
 &\quad\ge \Phi:=\frac{m_z}{4}\left[m_v(u^2-x^2)+(1-tx^2/4)(v^2-y^2)\right]
  +\frac{w^2-z^2}{4}\left[1-t(4v^2+3u^2)/16\right].
 \end{aligned}
$$
The coefficient of $\Delta$ in the middle line exceeds $m_z$ by $t^2(w^4-z^4)/16$. This argument avoids assuming that $z$ would act after the new opening.

## Remaining gains and clipping

Let $T$ denote only the expected gains at five through seven. The recursion in [verify.cpp](verify.cpp) uses the [active derivatives](../six_zc/README.md#3-comparing-scores-at-a-common-center). At magnitude $r$ with $k$ votes cast and posterior favorite's lead $m$, return zero for $k+|m|\ge8$. Otherwise the next ability $s$ contributes $J=0$ for $k<4$ and $J=(s-r)_+^2/s$ for $k\ge4$, with zero at $s=0$. Denote the two continuations by $T_i$ from $K(ir,s)$ and lead $1+im$. On activity differentiate
$$
 T=J+P(r,s)T_++[1-P(r,s)]T_-.
$$
The derivatives of $J$ for $k\ge4$ in $(r,s)$ are $(-2f,f(2-f))$ with $f=(1-r/s)_+$. For copying propagate the confirming child at unchanged magnitude. A subsequent stronger voter can still act. Take the hull across overlapping regimes, clipping the active input to $r\le s$. If the last voter is absent the sixth contributes only its own gain. The enclosures hold for integration along segments by continuity and piecewise smoothness, including a segment lying in a threshold. Start after ballot one at magnitude half the opening ability.

## The common boundary

Suppose $x,y\ge31/64$, $h,d\le33/64$. Then $z\ge8/13$ and $u,v$ are the increasing rearrangement of $h,d$. Join the two orders by a line segment in position coordinates. Throughout it the first two and fifth and sixth abilities belong to $[31/64,33/64]$, while $z,e$ stay fixed. Write $F_j$ for the score derivative in position $j$.

Use the derivatives of $T$ above. For the first two positions, denoting their current abilities by $p,q$, add lower bounds
$$
 m_z M_q'(p^2/4)p/2,\qquad m_z(1-tp^2/4)q/2,
$$
respectively. They follow by the increasing convex order and moment bounds with $z$ unchanged. The interval test verifies
$$
 \min(F_1,F_2)>F_6,\qquad F_2>F_5,\qquad F_1+F_2>F_5+F_6.
$$
Put $X=1/2-x$, $Y=1/2-y$, $B=u-1/2$, $C=v-1/2$. The losses in positions five and six from the weaker initial abilities have sizes $\min(X,Y),\max(X,Y)$, offset by increases $X,Y$ at positions one and two. The shared part uses the sum inequality and the excess uses $\min(F_1,F_2)>F_6$. The other losses are $B,C$ in either order, offset by increases $B,C$. Again use the sum inequality for $B$, then $F_2>\max(F_5,F_6)$ for $C-B$. Integrating proves strict improvement.

The boundary verifier bisects the longest weighted side in positions $1,2,3,5,6,7$ and $t$ with weights $(6,8,5,10,8,2,2)$. The common test passed in 132,093 visits.

## Main comparison

* The direct test compares an [unstopped upper bound minus majority losses](../seven_deep/README.md#local-comparison) to a [prefix lower bound](../six_positions/bounds.md) through four or six. Use a quarter of our units throughout that test. Raise $d,e$ to their upper endpoints by [last-pair monotonicity](../sorted_three/pair.md), valid conditional on any first five. When $h\ge d$ raise the entire triple by [sorted monotonicity](../sorted_three/README.md). Otherwise retain the interval of $h$.
* For $y_L\ge1/16$ use the centered test on $G=\Phi+T_{\rm rival}-T_{\rm incumbent}$. Include the seventh voter on both sides when $h_U+d_U-x_L-y_L<5/8$ and $\min(x_L,y_L)\ge1/4$. Otherwise omit it from the rival and fix it at $e_U$ on the incumbent side, a valid lower bound by monotonicity of the final gain. The verifier differentiates the displayed polynomial and both continuations, matching derivatives by voter and scale. At the center $p$ of box $B$, certify
$$
 \underline G(p)+\sum_i\inf\big((B_i-p_i)[\partial_i G](B)\big)>0.
$$
Midpoints are rounded down, raising the second coordinate if needed to preserve $x\le2y$. Ordering and activity constraints on the first three voters hold along segments to admissible points because the defining coordinate inequalities are linear.

The direct and centered tests use the same fixed rival. The omitted last ballot contributes nonnegative gains on completion.

## Replay

Divide $w$ into four closed eighths starting at $1/2$, intersecting with $w\ge8/13$ by outward rounding. Start $x,y,e\in[0,1/2]$, $z,h,d\in[1/2,1]$, $t\in[0,1]$. Propagate the linear inequalities by endpoint cuts. Put $j=0,1,2$ according as $z$ is largest, intermediate or smallest among $z,h,d$. The mode is $4j+2[x<y]+[h<d]$, taking both closed sides at boundaries. On each unresolved box bisect the coordinate with largest positive penalty when available, otherwise a longest weighted side in $(x,y,z,t,h,d,e)$ with weights $(5,6,6,2,6,6,1)$. The seven-vote centered test uses the weighted choice below depth eight. The grid is $2^{-26}$ with outward rounding and signed overflow traps. Exhausting a resource guard fails the run.

| Mode | Visits | Direct | Centered | Common boundary | Depth |
|---:|---:|---:|---:|---:|---:|
| 0 | 872,806 | 16,345 | 418,346 | 1,714 | 30 |
| 1 | 406,458 | 5,148 | 197,189 | 894 | 28 |
| 2 | 1,423,050 | 19,329 | 689,892 | 2,306 | 36 |
| 3 | 677,260 | 5,293 | 331,518 | 1,821 | 38 |
| 4 | 408,464 | 32,509 | 171,725 | 0 | 30 |
| 5 | 74,578 | 5,671 | 31,620 | 0 | 24 |
| 6 | 612,282 | 47,556 | 258,587 | 0 | 31 |
| 7 | 91,620 | 6,533 | 39,279 | 0 | 24 |
| 8 | 109,400 | 11,996 | 42,706 | 0 | 27 |
| 9 | 70,584 | 7,708 | 27,586 | 0 | 25 |
| 10 | 151,392 | 12,113 | 63,585 | 0 | 24 |
| 11 | 92,314 | 9,496 | 36,663 | 0 | 23 |

Run `sh n7/u3weak/run.sh` at the workspace root. Append `-1` for the common boundary alone, a mode for its four slabs, or a mode and slab index $k=4,5,6,7$ for $k/8\le w\le(k+1)/8$. The main count is 4,990,208 visits. A [separate probe](probe.cpp) and [exact likelihood check](check.py) passed 480 rational comparisons and 1,440 directional secants, including second and fifth copying thresholds.
