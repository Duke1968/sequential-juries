# A lower bound for the first–sixth exchange

Use the [ordering and normalization](README.md) with $x\ge1/4$. Compare
$$
 A=(x,y,z,1,c,d,e),\qquad B=(d,y,z,1,c,x,e).
$$
Use $4(\rho-1/2)/M$, $t=M^2$, $\delta=d-x>0$, and write a dot for the difference $B-A$ divided by $\delta$. The [calculation](exchange.hpp) returns a lower bound on the score secant simultaneously for all $0<e\le d$, including $e>x$. Only a positive lower bound accepts a box.

For signed incoming magnitude $s$ at active ability $h$ put
$$
 D(s,h)=2+ts(h-s),\qquad
 K(s,h)=\frac{h+s}{D(s,h)},\qquad
 P(s,h)=\frac{(h+s)D(s,h)}{4h}.
$$
These describe the probability and output magnitude of a confirmation at $s=v$ or dissent at $s=-v$ from input $v\ge0$. At $v\ge h$ the voter copies. A vote of relative sign $i$ changes the favorite's margin $m$ to $1+im$. A live vote at $v$ adds $g(h,v)=(h-v)_+^2/h$ in expectation. Both lists have four active initial votes since the first three abilities increase.

## A hypothetical score through five

Write $R$ for the magnitude after three votes. Allow a fifth observation on every history, including unanimity, using the full square $(c-k)^2/c$ even when its input $k$ exceeds $c$. The hypothetical value through five is
$$
 c+\frac1c\mathbb E M_1(R^2),\qquad
 M_h(X)=X+\frac{(h^2-X)(1-tX)^2}{4(1-tX)-t^2X(h^2-X)}.
$$
Indeed the through-four score is twice the expected magnitude $k$, and $2k+(c-k)^2/c=c+k^2/c$. The displayed [second moment](../six_fourinc/moment.md) applies to $X\le h^2$.

Put $m_h(v)=M'_h(v^2)$, $\alpha_h=m_h(0)=(12-4th^2+t^2h^4)/16$. With $T=tv^2$, $r=t(h^2-v^2)/(1-T)$ and $D_0=4-Tr$, differentiation gives
$$
 m_h(v)=1+(1-T)\left[\frac{r(r-T)}{D_0^2}-\frac{1+r}{D_0}\right],
 \quad M_h''(v^2)=\frac{2t[r^3+16-8r+4T(1-r)]}{(4-Tr)^3}\ge\frac{9t}{32}.
$$
The last inequality uses $0\le r\le1$ as in [the quantitative moment bound](../q3down/README.md#a-quantitative-moment-inequality).

For a second-vote output $v$, define
$$
 p=P(v,z),\quad K_+=K(v,z),\quad J=K(-v,z),
 \qquad F(v)=p M_1(K_+^2)+(1-p)M_1(J^2).
$$
The residual $A_*(v)=F(v)-\alpha_1\alpha_zv^2$ is even convex on $[-z,z]$. Indeed $Q(X)=M_1(X)-\alpha_1X$ is increasing convex, so $Q(s^2)$ is even convex. Its expectation through the observation $z$ is even convex by [preservation under observation](../opening/README.md#2-convexity-when-all-votes-are-observed), applying the result to $Q(s^2)+\varepsilon s^2$ and passing to the limit if necessary. The remaining term is $\alpha_1(M_z(v^2)-\alpha_zv^2)$.

For $v\ge0$ use
$$
 \tfrac12 A_*'(v)\ge
 v\alpha_1(m_z(v)-\alpha_z)
 +v m_z(v)(m_1(J)-\alpha_1)
 +p K_+ (K_+)'(m_1(K_+)-m_1(J)),
 \quad (K_+)'=\frac{1-tK_+(z-2v)}{D(v,z)} .
$$
To see this, differentiate the expectation of $Q$. The probability term satisfies $p'[Q(K_+^2)-Q(J^2)]\ge p'Q'(J^2)(K_+^2-J^2)$ since $p'\ge0$. Combining this with the two support derivatives produces $2v m_z(v)Q'(J^2)$ plus the displayed upper-support correction. All multipliers are nonnegative. For each difference $m_h(b)-m_h(a)$ take the larger of interval subtraction and $9t(b^2-a^2)/32$.

Denote the old magnitudes after two votes by $U=K(x/2,y)$ and $V=K(-x/2,y)$, with $U',V'$ using $d$ in place of $x$. Let $q=P(x/2,y)$ and $q'=P(d/2,y)$. The mean magnitude increases by $\delta L$ with $L=(x+d)/(8y)$, because the mean for incoming $s$ is $(y^2+s^2)/(2y)$. Put $W=q'\dot U$. A lower bound on the hypothetical score secant is
$$
 \frac1c\left[
 \alpha_1\alpha_zm_y(x/2)\frac{x+d}{4}
 +\min(L,W)A_*'(U)+(L-W)_+A_*'(V)\right].
$$
For the quadratic part use convexity of $M_y$. For the residual use the tangent at each old support point and $\dot q\ge0$, with $A_*(U)-A_*(V)\ge A_*'(V)(U-V)$. This gives $W A_*'(U)+(L-W) A_*'(V)$, at least the stated bound by $A_*'(U)\ge A_*'(V)$.

## Removing hypothetical gains

Fourth dissent leaves at most $1/2<c$ and never decides the election. For each fourth confirmation subtract the secant of $p_4 b^2/c$, where $p_4$ is the path probability. Take $b=k-c$ on unanimity, and $b=(k-c)_+$ otherwise. This removes exactly the extra hypothetical gain. For uncertain clipping take the hull of $0,\dot k$ as the slope of the positive part.

Throughout, the product secant is $\dot a b+a'\dot b=\dot a b'+a\dot b$. For fixed $h$ and signed inputs $s,s'$ the probability and magnitude slopes multiply $\dot s$ by
$$
 \frac{2+t(h^2-s^2-ss'-s'^2)}{4h},\qquad
 \frac{2-t(h^2-h(s+s')-ss')}{D(s,h)D(s',h)} .
$$
Direct subtraction can intersect these enclosures if $\delta$ has positive lower endpoint. The first vote is reflected to plus and the starting magnitude slope is $1/2$.

## Votes six and seven

After four, stop at unanimity. An old copy by the fifth voter makes both later old gains zero and gives zero as a lower bound on their change. Otherwise propagate both fifth signs, skipping a decided election. Cap the new input at $c$, including zero in its slope interval when clipping is possible. A copied fifth ballot then has the correct probabilities and still forces both later gains to vanish.

On a surviving path let $p,p'$ be the masses through five, $v,v'$ the magnitudes, and $m=\pm1$ the favorite's margin. At $v\ge d$ again use zero as a lower bound. For $v<d$ set
$$
 V=v,\quad W=\min(v',x),\quad \omega=(W-V)/\delta,\quad
 U=1-V/d,\quad u=1-W/x .
$$
For possible new copying, $\omega$ lies between $\dot v$ and $-1$, by taking the minimum of the two input and ability functions. The conditional sixth-gain slope is exactly $Uu-(1+\omega)(U+u)$. Apply the product rule with $p,p'$.

Only sixth sign $i=-m$ reaches a tie. Put $k=K(iV,d)$, $j=K(iW,x)$. Its probability slope is
$$
 \frac i4\left[
 \frac{V(2-t(V^2+xd))}{xd}+
 \omega\frac{2+t(x^2-V^2-VW-W^2)}x\right].
$$
The corresponding clipped magnitude slope is
$$
 \gamma=\frac{-1+it\bar k\bar V+i\omega[1-t\bar k(\bar h-i(V+W))]}{\bar D},
$$
where bars denote means of the pairs $(k,j),(V,W),(d,x)$ and the two denominators. This follows by differencing $KD=h+s$. On new copying with $i=-1$ the new path has zero mass. With $i=+1$ the true new magnitude is $v'$ and $(v'-k)/\delta\le\dot v$ since $k\ge V$. In this last case use the larger of $\gamma$ and $\dot v$ as an **upper bound only**.

Let $a,a'$ denote the two path masses including the sixth sign, and $b=(1-k/d)_+$. For $w=(1-k/e)_+\in[0,b]$ convexity of $g(e,\cdot)$ bounds the old minus new weighted seventh gain divided by $\delta$ above by
$$
 (-\dot a)_+d w^2 +2a'\gamma w.
$$
Use the corrected upper slope on copying. The quadratic is convex, so take the larger endpoint value at $0,b$. When available, cap it by $a g(d,k)/\delta$. This argument permits either order of $e,x$. Sum the signed sixth gains less the seventh losses over live paths. At any uncertain old copying switch include zero in the lower bound for the affected remaining gains.
