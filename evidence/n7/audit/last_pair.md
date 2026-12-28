# Last-pair tangent audit

**Both $J_i=H_i-2s$ are convex and nonincreasing on $s\ge0$.** In [pair](../sorted_three/pair.md#L3), only sign $i$ producing a tie permits a seventh gain. Put $u=s/d$, $r=e/d\in(0,1]$, $T=td^2\le1$, $a=1+iu$, $D=2+iTu(1-iu)$. Below copying,
$$
H_i/d=1+u^2+a(rD-a)_+^2/(4rD).
$$

On the active piece, writing $z=iaD_u/D$,
$$
d H_i''=1-3iTru/2+\frac a{4rD}
[2(z-3/2)^2+3/2+2Ta^2/D].
$$
[Dissent](../sorted_three/slopes.md#L5) gives curvature at least $1/d$. [Confirmation](../sorted_three/positive.md#L8) gives at least $1/(4d)$ below $u=1/2$. Above it, $z\le0$, $a\ge3/2$, $D\le9/4$ give bracket contribution at least one.

The positive-part square joins smoothly. At $u=1$ the left slopes are $2$ and $2-r(1-T)/2$ for confirmation and dissent, respectively. At $T=1$ the dissent addition equals
$$
(1-u)^2[r(2+u)-1]_+^2/[4r(2+u)].
$$
Thus both slopes rise weakly to two. Beyond copying $J_i=0$. The $-3/16$ lower bounds follow from $b=(1-1/(2r))_+\le1/2$ and $H_i'(0+)=i[(2+T)rb^2-(2-T)b]/4$. Thus $H_-'\ge-3/16$ and integrating curvature yields $H_-'\ge5/16$ from $u=1/2$. For $s<d\le c$, $K_+\ge s$, $0\le K_+'\le1$ and $p_+'\ge0$ give $J_+\le2c(1-s/c)^2$, $J_+'\ge-4(1-s/c)$. The [ability bounds](../sorted_three/pair.md#L15) leave confirmation slack $(1-u)^3/4$ after subtracting half the gain derivative.

**Tangent application.** Use the old subgradient, choosing zero at copying. In [both](../third_high5/high.cpp#L7) [drivers](../q0sixth/high.cpp#L7), for $C\le0$ use concavity on $0\le b\le(1-q/\tau)_+$ after replacing $r$ by its cap $\tau$. When $C,F>0$, $b=1-q/r>0$ and $b<1$,
$$
(Crb^2-Fb)(4Cq+F)(1-b)+F^2(1-b)
=((2Cq+F)b-F)^2+CqFb^2.
$$
For $b=1$ use $q=0$. This proves the rational lower bound directly.

`.venv/bin/python3 -B n7/audit/last_pair.py` checks [25 identities](last_pair.py). Upstream secants and high-chart traversals require separate verification.
