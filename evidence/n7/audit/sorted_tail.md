# Decreasing tails and upper caps

Use the normalized conditional score $2E|v_{\rm end}|$. The [last-pair audit](last_pair.md) supplies convexity of $H_\sigma(s)=2s+J_\sigma(s)$ on $s\ge0$ and $-3/16\le H_\sigma'\le2$. Here $J_\sigma=g_d+p_\sigma g_e(K_\sigma)$, $g_d=(d-s)_+^2/d$, and $\sigma$ is the vote creating a 3–3 tie. This is a separate dependency from the spacing theorem.

## Ability derivatives

At $v<c$, set $u=v/c,\ T=tc^2,\ D_i=2+iTu(1-iu)$ and $B_i=p_i\partial_c K_i$. Differentiating the signal integrals gives
$$
\partial_c p_i=-iu[2-T(1+u^2)]/(4c),\qquad
B_i=(1+iu)(1-Tu^2)/(2D_i).
$$
Thus $B_+\le(1+u)/4$ and $B_-\le(1-u^2)/4$. Also $1-K_+/c\le(1-u^2)/2$. Both latter comparisons reduce to $u[2-T(1+u^2)]\ge0$.

* For the [last pair](../sorted_three/pair.md), substitute $c=d$ in these formulas. With $e\le d$, the possible derivative loss on dissent is $\le2 B_-$. On confirmation it is $\le u(1-u)^2/2+B_+(1-u^2)$. The derivative in $d$ is therefore at least $(1-u^2)/2$ while active. The last gain is nondecreasing in $e$ directly.
* For the [fifth vote](../sorted_three/triple.md), margins $2,-2$ give $2v+g_c+p_\mp J_+(K_\mp)$. At margin 2 the derivative is at least $1-u^2-(35/16)B_-\ge29(1-u^2)/64$. For margin $-2$, $d\le c$ implies $J_+(s)\le2c(1-s/c)^2$ and $J_+'(s)\ge-4(1-s/c)$ below $c$. Indeed $K_+\ge s$, $0\le\partial_s K_+\le1$, and the probability derivative in $s$ is favorable. The resulting lower bound is $1-u^2-u(1-u)^2-2B_+(1-u^2)\ge(1-u)^3/2$.
* At margin zero, differentiate $\sum p_iH_-(K_i)$. Bound its unfavorable probability term by the tangent slope at $K_+$. This leaves weights $(1-u^2)/2-B_-$ and $B_-$ on the slopes at $K_+,K_-$. Since $K_+\ge d/2$ in the decreasing case, the slopes are at least $5/16,-3/16$ respectively. The derivative is $\ge(1-u^2)/32$.

Knots have matching values. For a fixed prefix and fixed other abilities the upstream history probabilities are unchanged. A strict increase occurs exactly when the raised voter is active on a live positive-mass history at the upper endpoint, hence on a nonempty interval. Equality of magnitude and ability is copying.

## Fifth ability below the sixth

Sort the last pair first. For $c<d$ the [cap](../sorted_three/cap.md) compares with $c=d$ without assuming monotonicity everywhere. The margin 2 argument above still applies. At a tie, $H_-''\ge1/d$ below $d$ implies $H_-(d/2)-H_-(0)\ge d/32$. Convexity and Jensen cover $c\le v$ or $c\le d/2$. Else $K_++K_-\ge c$ gives slope sum at least $c/d-3/8\ge1/8$, and $H_-'(K_+)>0$. The larger weight is on this positive slope.

For margin $-2$ write $r=K_+$ and $p=p_+$. Differentiating $2p_-K_-+pH_+(r)$ twice gives
$$
\frac{v^2}{2c^3}(2+H_+')+p''(H_+-rH_+')+pH_+''(r')^2\ge0.
$$
Here $p''=v(2-tv^2)/(2c^3)$, and at $c=d$ the excess over copying is $p[J_+(r)-g_e(r)]\ge0$. The active limit at $v=0,c\downarrow0$ is half the copying value. This also validates the endpoint convention in the [box bound](../sorted_three/box.md). For a tie the even convex majorant $\max(H_-(|s|),H_-(0))$ costs at most $d\alpha^2/2$ by integrating the curvature bound, where $\alpha=(-H_-'(0+))_+$. Writing $b=(1-d/(2e))_+$ gives $\alpha=b[(2+td^2)(e/d)b-(2-td^2)]_+/4\le1/16$. It vanishes for $td^2\le2/3$ or $e/d\le5/6$.

[Independent checks](sorted_tail.py) cover 39 identities, 2,880 integrated likelihood comparisons and 675 one-coordinate increases, including 189 copying cases. The earlier failed check used an incorrect expression for $D_--[2-T(1+2u-u^2)]$. The correct factor $T(1-u)(1+2u)$ is nonnegative. Only the checker needed correction.
