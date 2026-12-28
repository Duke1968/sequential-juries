# Promoting the sixth voter

Use $M=a_7$, $t=M^2$, normalized abilities and score $F=4(\rho-1/2)/M$. Write the incumbent as $(x,y,z,1,c,d,e)$, where $0<x<y\le1/2$, $0<e<d\le1/2<\min(z,c)$, $\max(z,c)\ge8/13$. Assume $x<d$. The [small-opening bounds](../r4small/bounds.md) settle $y\le9/64$ or $d\le9/64$ since $x<d$. In what follows assume $\min(y,d)\ge9/64$. We compare it with four fixed permutations.

* With $r=y$ if $y<d$, otherwise $r=x$, exchange $r$ and $d$.
* Start with any one of $x,y,d$, then put $\min(z,c),\max(z,c),1$, then the remaining two weak voters in decreasing order and finally $e$.

For the second test use the [direct bound](../r4small/bounds.md). In the incumbent raise the last triple to $(c_U,d_U,d_U)$ by [conditional monotonicity](../sorted_three/README.md). Subtract [stopping loss](../seven_deep/README.md#local-comparison) and compare with [prefix lower bounds](../six_positions/bounds.md) through four or six. No exchange of abilities depends on any observed vote.

## Exchange through five

Use dots for secants divided by $\delta=d-r>0$. Let $B$ denote squared magnitude after three votes. All first four voters observe, since each current magnitude lies below the next ability, also after the exchange. Set
$$
 \alpha_h=(12-4th^2+t^2h^4)/16.
$$
Then
$$
 \dot{\mathbb E B}\ \ge\ \alpha_z\frac{d+r}4
 \begin{cases}1-tx^2/4&r=y,\\ \alpha_y&r=x.\end{cases}
$$
Indeed the [one-vote second moment](../moment/README.md) minus $\alpha_z$ times squared input is increasing and convex in squared input. This gives an even convex remainder in signed bias. If $r=y$, increasing the second ability spreads its posterior endpoints at fixed mean. The second moment's derivative in squared ability at input $u=x/2$ is $(1-tu^2)J^2/4\ge(1-tu^2)/4$ in the moment lemma. If $r=x$, averaging the remainder over voter $y$ [preserves even convexity](../opening/README.md#2-convexity-when-all-votes-are-observed), hence increasing the opening magnitude cannot decrease its expectation. The second moment at $y$ has slope at least $\alpha_y$. Both arguments extend to weakly increasing functions by adding $\epsilon v^2$ and taking a limit.

Multiply this bound by $\alpha_1/c$. The [through-five identity](../s4two/README.md) leaves exactly four weighted corrections, one for each history through three modulo sign. With $v=\sqrt B$, mass $w$, favorite's vote margin $m$, and $K,P,L$ as there, each is
$$
 \frac wc\big[L(B)-P(v,1)R_m(K(v,1)-c)\big],\qquad
 R_3(u)=u^2,\quad R_m(u)=u_+^2\quad(m\ne3).
$$
Fourth dissent gives magnitude at most $1/2$ and leaves the contest open. Confirmation stops precisely at $m=3$. This explains both the correction and its change at unanimity.

For $L$ use the mean value theorem. With $T=tB,\ k=t(1-B)/(1-T),\ A=1-T,\ D=4-kT$, the derivative of the second moment after voter four is
$$
 f(T,k)=1-A(1+k)/D+kA(k-T)/D^2.
$$
It decreases in $k$ since $D^3f_k=-4(1-T)(T+2)(2-k)\le0$ and increases in $T$ at fixed $k$, since $D^3 f_T=2[k^3+8+4k(1-k)+2Tk(1-k)]$. Thus $L'=f-\alpha_1\ge0$. The secant of $u_+^2$ is between the endpoint derivatives and in $[0,u_++u'_+]$, equaling the upper endpoint if both arguments are nonnegative.

## Histories and copying

For $r=y$ use the [second-vote secants](../r4middle/exchange.md) with new ability $d$. For $r=x$ the signed inputs are $v=i x/2$, $V=i d/2$ at sign $i=\pm1$. At fixed ability $h$, the active secants with $\dot v=(V-v)/\delta$ are
$$
 \dot P=\dot v[2+t(h^2-v^2-vV-V^2)]/(4h),\qquad
 \dot K=\dot v[1-tK(v,h)(h-v-V)]/[2+tV(h-V)].
$$
Propagate them through four. Intersect both product rules for each mass-weighted term. A sign $i$ updates the margin to $1+im$.

Count only live gains after five. At voter five clip the magnitude to $c$ in both updates, enclosing its secant between zero and the original secant at a switch. Restore the excess on confirmation. Both endpoints copying at five kill all later gains. At six apply the [same clipping rule with a moving threshold](../r4middle/exchange.md), whose secant is $-1$. Only the sign opposite the margin after five can produce a seventh-vote gain. The identity for gain $(h-v)_+^2/h$ and its [lower bounds](../six_zd/README.md) hold for any positive $r<d$.

If both sixth votes copy, the old remaining gains vanish since $e\le d$. One can drop the new final gain even when $e>r$. On boxes with $r_U\le1/8$ and $d_L\ge9/64$ drop both new gains after five, dividing the old loss by $\delta\ge9/64-1/8=1/64$. All product rules retain these truncated endpoints. In boxes straddling $1/8$ with $r_L<1/16$ the exchange test declines. Otherwise for $r_U>1/8$ the two endpoint values and their secant include the seventh vote, even when the new sixth vote copies.
