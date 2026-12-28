# Direct rivals

Use expected half magnitude in units of $M$. Compare the [unstopped upper bound less the stopping loss](../seven_deep/README.md) with lower bounds for rank prefixes $3456,345621,346521,245631$. The incumbent now uses the actual sequence $x,y,z,1,c,d,e$. Any completion only adds nonnegative gains.

## Cancellation when $x\le1/4$

Here $z>8/13$. The voter of ability $z$ is always active. Let $Z=z^2$ and $H(X)$ be the expected squared magnitude after $z$ from squared input $X$. The [moment formula](../moment/README.md) yields
$$
 H(X)-Z/4=X\left(\frac34-\frac{t(Z-X)[4-t(3X+Z)]}{4[(2-tX)^2-t^2ZX]}\right).
$$
Bound $X$ by $X_m=9x_U^2/16$. In the subtraction replace the denominator by 16, $Z-X$ by $Z_L-X_m$, and $t[4-t(3X+Z)]$ by $t_L[4-t_L(3X_m+Z_U)]$. This is valid since $3X_m+Z_U<2$. The old mean $X$ is at most $x_U^2/4+3y_U^2/16$ by the same formula. For ADO the two voters before $z$ are the largest two remaining below $z$, in increasing order. Their mean squared output is bounded below at lower abilities and upper scale. Multiply that bound by $H'(0)=(3-tZ)/4+(tZ)^2/16$, minimized at upper $t,Z$, by convexity. Cancel $Z/4$ and divide the difference by four to obtain a score bound through vote four.

## Remaining incumbent gain

Only dissent at the fourth vote can add further gains. At input $u$, its probability is $q=sD^2/4$ with $D=2-tu(1+u)$ and $s=(1-u)/D$. Use the [unrestricted gain](../early_two/README.md) at upper abilities and lower scale, a decreasing convex function $G$ vanishing at the upper tail maximum $W$. For $s_L<W$, the chord gives
$$
 qG(s)\ \le\ G(s_L)\min\left(q_U,\frac{D_U^2}{4}\,
 \frac{\max_{s_L\le v\le W}v(W-v)}{W-s_L}\right).
$$
For $s_L\ge W$ use zero. Mix recursively with the adverse endpoint of each confirmation probability at votes three and two. The ADO comparison needs only its four-ballot lower bound.
