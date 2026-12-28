# Secant bounds for the weak case

Use the [exchange notation](README.md), $\delta=c-x>0$ and objective $4(\rho-1/2)/M$. Divide new minus old by $c\delta$. The gain through four is the change in the expected squared magnitude entering voter four, divided by $c\delta$. All four voters are active on every path. The [moment derivative comparison](../first_b_close/README.md#1-bounds-common-to-both-traversals) therefore gives the lower bound
$$
 B=\frac{(1+X)(3-A+A^2/4)(3-B_0+B_0^2/4)}{64},
 \qquad A=ty^2,\quad B_0=tH^2.
$$
Here we retain the full initial derivative $h_D'(0)=(3-D+D^2/4)/4$ of the [one-vote moment](../moment/README.md). Fourth confirmation leaves magnitude at least $1/2$, so all subsequent gains vanish.

**Dissent branches.** Use the [paired histories and exact differences](../first_b_below/README.md#1-pairing-histories-on-both-signs-at-vote-four) with third ability $H$ in the two third-vote probabilities, magnitudes and corresponding secants, $C=1$ and fourth sign $e=-1$. The [verifier](verify.cpp) retains the signed fifth loss and bounds each final-pair loss by $[L_6+L_7]_+$ as in that proof. It checks that their sum is strictly below $B$.

The fifth clipping, retained signs and seventh-ability argument use no ratio hypothesis beyond the following derivative bounds. For denominator $D=2+tv(h-v)$,
$$
 K_v=\frac12+\frac{t(3v^2-h^2)-t^2v^2(h-v)^2/2}{D^2}.
$$
This derivative is nonnegative by $2+t(2v^2-(h-v)^2)\ge2-2th^2$. At voter two $|v|\le h/2$, giving $K_v\le1/2$. At voter three $|v|\le3/8$ and $K_v\le1$, by $K_v\le1/D$ on negative inputs and $K_v\le(1+th^2)/2$ on positive inputs.

At fourth dissent the incoming magnitude $u\le11/16$. For $h=1$ the inequality $K_v(-u,1)\le1$ follows from
$$
 2+t(1-2u-5u^2)+t^2u^2(1+u)^2>0.
$$
The left side decreases weakly in $u$ on this range, then at $u=11/16$ decreases in $t$ and is positive at one. For $h\le1/2$, the two one-sided bounds from voter three give $K_v\le2/3$ on active inputs. Including copying the confirmation update is 1-Lipschitz. Consequently the magnitude secant after five satisfies $|\gamma|\le1/4$. With $T=tc^2\le1/4$, the retained sixth output secant on active votes has lower bound
$$
 2(1-T)/(2+T/4)^2-(2/3)|\gamma|>0.
$$
On a possible confirming copy take zero instead. Here the new fifth magnitude cannot exceed the old one on that retained branch. A dissenting copy has zero retained weight. These are precisely the hypotheses of the [seventh-loss bound](../first_b_below/README.md#3-comparing-the-final-pair).

**Coverage.** Start $(X,y,\beta,c,t,H)$ in $[0,1]\times[3/16,1/2]\times[3/8,1]\times[3/16,1/2]\times[0,1]\times[8/13,1]$. Intersect with the panel, $c\le y$ and $\beta c>r$. Bisect the longest weighted side with weights $(5,4,5,8,1,4)$, retaining shared endpoints. The scale is $2^{24}$ with outward rounding and overflow traps. Unresolved limits abort.
