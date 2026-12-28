# Strong successors after the second voter

For $z,w\ge3/4$ compare $x1zwcd$ with $xz1wcd$ and $x1zwdc$. [Source argument](../six_sec_order/README.md) and [exchange identities](six_second.py) use $1-z>0$. Write the state masses as $A\pm MB$, $t=M^2$. Conditional on first plus, start at $(1,x/2)$. Integrating at cut $r=\max(-1,\min(1,-B/(Ah)))$ gives
$$
(A',B')=(Au+tBv,Bu+Av),\quad u=(1-\sigma r)/2,\quad v=\sigma h(1-r^2)/4.
$$
This update also gives the limiting units at $t=0$. Omit zero masses. Quota and exhaustion give $|B|$ in normalized magnitude units.

For clamped old/new fourth inputs, let $G,G'$ be conditional future gains and $m,m'$ their fourth-history masses. The code adds
$$m(G'-G)/\delta+((m'-m)/\delta)G'=(m'G'-mG)/\delta.$$
The right side remains defined if only one history survives. When the fourth copies along unanimity, confirmation reaches quota, dissent has zero weight. Earlier split or dissent bounds the prior by $3/4$.

[Independent path check](sec_order_paths.py) verified 11,165 weighted continuation intervals at 1,595 rational points, including 84 fourth, 169 fifth and 168 sixth threshold equalities. It tested the reversal lower bound at 1,049 eligible boxes.

## Scope of the arithmetic

At $(x,z,t,w,c,d)=(3/4,3/4,0,3/4,2^{-24},1-2^{-24})$ a custom box triggered signed overflow before a slope cap. The product was $230285\cdot140737488355328$. [Depth geometry](secant_mesh.md) excludes both failing stress boxes. The weighted split ignores position, so every node at depth 34 has fifth width $2^{18}$ ticks. Even at guard depth 75 this width is at least 2,048 ticks. Every positive fifth lower endpoint is a multiple of the width.

[Widened replay](sec_order_wide.py) replaces the four corner products by signed 128-bit products and counts excursions past 64 bits before rounding. Products of signed 64-bit inputs fit. The check requires 47,132,353 nodes, depth 34 and zero excursions. The other arithmetic retains signed overflow traps. This run shares the comparison and subdivision strategy. The diagnostic for arbitrary boxes uses the widened helper.
