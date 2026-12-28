# The agreement branch

Use the coefficients of the [theorem](README.md). A third-vote confirmation at input $u$ produces magnitude $v$ and margin 3. Dissent gives margin $-1$, with magnitude at most $1/2$, so the lower bound $-C/1000$ suffices for that branch.

After the first three votes agree, a fourth confirmation ends voting. Write $q=P(-v,1)$ and $s=K(-v,1)$. If $v\ge b$, the incumbent stops by copying. The rival gains at least $G_1(v)+qG_b(s)$ before division by $1-b$.

## Removing both tail abilities

For $v\le b$ put $r=K(-v,b)$, $p_0=P(-v,b)$, $k=K(r,1)$. On fourth dissent the incumbent gains $G_1(r)$, but only a subsequent confirmation by the strongest leaves a live tally. At that point the favorite trails by one. Voter $d$ acts only after confirmation by $c$. For $c>k$ the remaining gain is
$$
 G_c(k)+P(k,c)G_d(K(k,c))\le
 \left(1+(1+tk)^2/4\right)G_c(k).
$$
Indeed $d\le c$ and $(c-K(k,c))/(c-k)=(1+tck)/D(k,c)\le(1+tk)/2$. For $c\le k$ the gain is zero. With
$$
 h=p_0P(r,1)\left(1+(1+tk)^2/4\right),
$$
the net tail contribution, counting from after the strongest in either order, is bounded below by
$$
 qG_{\max(b,c)}(s)-hG_c(k)\ge qG_b(s)-hG_b(k).
$$
For $c\le b$ this is monotonicity in ability. Above $b$ the derivative is nonnegative up to $c=k$, since $s\le1/2\le k$. Beyond $k$ twice the derivative is $q(1-s^2/c^2)-h(1-k^2/c^2)$. It is affine in $1/c^2$, nonnegative at $k$, and the verifier checks nonnegativity at $1$.

Consequently a lower bound on $(1-b)\Delta_3(v)$ is
$$
 G_1(v)-G_b(v)+qG_b(s)-p_0G_1(r)-hG_b(k).
$$
For interval tightness the verifier evaluates the same expression divided by $1-b$ in two forms. For the second use
$$
 \frac{q-p_0}{1-b}=\frac{v(2-t(b+v^2))}{4b},\qquad
 \frac{s-r}{1-b}=\frac{2(1-tv^2)}{D(-v,b)D(-v,1)}
$$
and $(G_1(w)-G_b(w))/(1-b)=(1-w^2/b)/2$ for $w=v,s$. Expand $G_1(s)-G_1(r)=-(s-r)(1-(r+s)/2)$.

## Verification

The [combination check](combine.cpp) takes $(u,z,b,t)$ over $[1/4,3/4]\times[3/8,1]$ times each row's $b$ interval and $[0,1]$. At an active third vote use the confirmation probability $P(u,z)$ and output $K(u,z)$. At a copy use probability one and output $u$. Check the weighted lower bound against the agreement threshold in the theorem. A box straddling $v=b$ uses both restrictions at their common endpoint. A failed derivative check forces subdivision.

The conditional traversal starts with $(v,b,c,d,t)$ in $[0,3/4]$ times the row's interval times the unit cube. Intersect with $v\le b$, $d\le c$. Both verifiers use outward rounding at $2^{24}$ and split a longest weighted side with shared midpoint. Weights are $(4,4,6,4,1)$ for the conditional calculation and $(4,3,4,1)$ for combination. Conditional visits total 10,208,928, depth at most 34. The combination visits are 2,077, 4,903 and 86,351, depth at most 24. Both calculations use signed overflow traps.
