# The second-weakest opener with the strongest third

Normalize by $M=a_7$ and set $t=M^2$. Consider a strict profile and
$$
 A=(x,y,1,w,c,d,e),\qquad x>1/2,\quad y>x,\quad 0<e<x<\min(c,d),\quad \max(c,d)<w<1.
$$

The [lower](low.cpp) and [upper](high.cpp) proofs exclude $A$ strictly whenever $w\le7/8$ or $c<d$. They cover **both** $e\le1/2$ and $e>1/2$. In either case $e$ has rank 0 and $x$ rank 1. There are four choices of $y$ and two orientations of $c,d$. The upper proof here covers the four words with $c<d$.

## Lower fourth ability

For $w\le7/8$ use the [first–seventh method](../q0first/README.md#comparisons) with a different exchange. Move $(x,d)$ to $(x+s,d-s)$, $0\le s\le d-x$. Widen both coordinates to $[x_L,d_U]$. Integrate if the derivative lower bound for coordinate 0 exceeds the upper bound for coordinate 4 in $(x,y,w,c,d,e,t)$. The centered test uses the same six locally ranked rivals and the exchange $(d,y,1,w,c,x,e)$. The second ballot stays active in every comparison. If $e<1/2$ the rounded midpoint ranks $e$ lowest, so every ranked rival leaves it last. Its final gain at input $v$ is $(e-v)_+^2/e$, continuously extended by zero at $e=0$. The derivative computation uses [the terminal ratio bounds](../u3weak/verify.cpp).

Take closed eighths $j\le8w\le j+1,\ i\le8x\le i+1$ for $4\le i\le j\le6$ and initialize $y,c,d$ in $[1/2,1]$, $e,t$ in $[0,1]$. Intersect with the weak versions of the displayed order constraints. Use the same subdivision and rounding as in the [first–seventh proof](../q0first/README.md#coverage), with exchange priority from depth nine when $d_U-x_L\le1/8$.

## Upper fourth ability with $c<d$

For $w\ge7/8$ compare directly to $(x,y,w,1,c,d,e)$. As in [the conditional exchange](../q2weak/README.md), score in units $4(\rho-1/2)/M$ and take divided differences new minus old over $1-w$. The favorite's margin $m$ and normalized magnitude $a$ after two votes satisfy
$$
\begin{aligned}
 m=0 &: \qquad a=K(-x/2,y)\in[1/8,4/9],\\
 m=2 &: \qquad a=K(x/2,y)\in[4/11,3/4],\quad a\le K(c/2,1)\le1/2+c/4,
\end{aligned}
$$
where $K(s,h)=(h+s)/(2+ts(h-s))$. Indeed the split magnitude lies between $(y-x/2)/2$ and $K(-1/4,1)$, and $K(1/4,1/2)\ge4/11$ at agreement. In both orders votes three and four are active since $K(a,1)\le(1+a)/2\le7/8$. Include equality by continuity.

Use [both bounds through five](../q2weak/README.md#two-bounds-through-five) with the following extensions.

1. For the through-four bound, write $X=a^2$, $V=tX$, $k_h=t(h^2-X)/(1-V)$, $D_h=4-k_hV$, $f=k_1+k_w$. Then
$$
 G=1-H_1/w-(1+w)L,\qquad
 H_1=X+(1-X)(1-V)/D_1,\qquad L=4(1-V)/(D_1D_w).
$$
The earlier concavity in $w$ and monotonicity in $t$ still hold because $0\le k_h\le1$. For monotonicity in $X$, use the tangent at zero to the convex function $(k-V)/(4-Vk)$, giving
$$
 \frac{-L_X}{t}
 =\frac4{D_1D_w}\!\left[1-\sum_{h=1,w}\frac{k_h-V}{4-k_h V}\right]
 \le\frac{1+V/2-(4-V^2)f/16}{4-Vf}\le\frac14+\frac V8.
$$
The first inequality uses $D_1D_w\ge16-4Vf$ and the last follows from $3V^2+4V\le4$ for $V\le9/16$. At $t=0$ use $L_X=0$. By [the moment curvature estimate](../q3down/README.md#a-quantitative-moment-inequality), $H_1'\ge9/16+9V/32$. Thus
$$
 G_X\le-(9/16+9V/32)/w+(1+w)(1/4+V/8)<0.
$$
Use $X_U,t_L$ and both endpoints of $w$ to lower-bound $G$. Add the conditional fifth gains, counting zero on histories already stopped.

2. For the hypothetical fifth vote apply the same [two-observation polynomial](../six_midcopy/active.md) with the extended substitutions
$$
 a^2=\frac{9u}{16(1+u)},\qquad
 w^2=\frac{49+64v}{64(1+v)},\qquad
 t=\frac{z}{1+z}.
$$
After removing the single factor of $w$ and clearing denominators, [integer expansion](pair.py) gives 2,250 positive coefficients. The lower bound $1-t(2-t+(10-4t)a^2)/4$ decreases in $a,t$, so evaluate at the upper endpoints. Remove the full hypothetical square on unanimity and only the squared positive overshoot elsewhere. Fourth dissent leaves magnitude at most half. Use the larger of the two resulting through-five lower bounds.

For the remaining gains [propagate even a copied fifth vote](../q2weak/README.md#propagating-a-possible-fifth-copy), since $d>c$ can still be informative. Use the [conditional tangent](../third_high5/README.md#eliminating-the-last-ability) on votes six and seven. The normalized magnitude at six is $q=K(\sigma V_5,d)/d$ for old input $V_5\le d$ and tie-producing sign $\sigma$. Equivalently evaluate $K(\sigma V_5/d,1)$ at scale $td^2$. Write $\tau$ for an upper bound on $c/d$ capped at one. In the tangent's final term
$$
 C(e/d)b^2-Fb,\qquad b=(1-dq/e)_+,
$$
use $e/d\le\tau$ and $b\le B=(1-q_L/\tau)_+$. For $C_L\le0$ the lower bound is $\min(0,C_L\tau B^2-F_UB)$ by concavity. Otherwise use the earlier bound with this $B$, namely zero if $F_U\le0$ and $\max(-F_U B,-F_U^2/(4C_Lq_L+F_U))$ if $F_U>0$. Include zero on possible sixth copying.

Split $c$ into closed eighths from $1/2$ to one, with $d\in[1/2,1]$, $w\in[7/8,1]$, $t\in[0,1]$ and the two input ranges above. Intersect with $c\le d\le w$ and the displayed agreement bounds. From depth four require the total lower bound strictly positive. Split a longest weighted side of $(a,w,c,d,t)$ with weights $(5,4,4,3,2)$. Keep both endpoints and round outwards on the $2^{-24}$ grid.

## Reproduction

Run `sh n7/q0sixth/run.sh` with SymPy installed. Options are `coverage` for both interval proofs, `low j i` for the $(w,x)$ eighths, `high m i` for opening margin $m$ and the $c$ eighth or `diagnostics` for the joint-likelihood checks. Omitting the two indices runs a whole band. Both interval traversals trap signed overflow and abort at unresolved limits.

* Low band. The six products passed in 2,975,566 visits, including 1,398,159 centered leaves and 89,627 exchanges, with maximum depth 26. [Rational checks](check.py) compared 336 values, 168 first–sixth bounds and 168 directional bounds including 21 fourth-vote thresholds.
* High band. The eight products passed in 8,946,799 visits, with maximum depth 28. [Rational checks](upper.py) compared 480 conditional secants including 56 fifth-vote and 27 sixth-vote thresholds, with 179 high final voters.


A full replay reproduced every count and depth. The low-band counts also matched after adding an assertion that a box extending below half in the final coordinate assigns that slot the lowest rank at the midpoint.
