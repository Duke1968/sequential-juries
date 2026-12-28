# Loss at a tied history where the first voter copies

Use the [main notation](README.md). On active inputs define
$$
 D_d(v)=2+tv(d-v),\quad K_d(v)=(d+v)/D_d(v),\quad
 P_d(v)=(d+v)D_d(v)/(4d),\quad g(d,v)=(d-v)_+^2/(4d).
$$
If $R\ge1$ all copy. Suppose $a\le R<1$. Put $q=P_1(-R),\ s=K_1(-R)$. We claim
$$
 V(B)-V(A)\ge-q[g(b,s)-g(a,s)],\qquad
 V(E)-V(A)\ge qP_b(-s)g(a,K_b(-s))
$$
with the latter lower bound interpreted as zero for $s\ge b$. The second inequality follows by conditioning on unit dissent as in the [tied comparison](../suffix/README.md#the-tied-case). Indeed in $E$ the unit voter acts first and a dissent gains at least the same subsequent $g(b,s)$ as in $A$, plus the extra observation after dissent by $b$.

For the first inequality one may force $b$ to copy for a lower bound. The remaining continuation after that vote, up to an additive constant, is
$$
 f(v)=\frac{1+v^2}{4}+P_1(-v)g(a,K_1(-v)).
$$
It is convex on $[0,1]$. Use $g(a,s)=\max_{0\le z\le1}[az(2-z)/4-zs/2]$. Each resulting support has second derivative at least $1/2-z/4$ since $P_1(-v)K_1(-v)=(1-v)^2/4$ and $P_1(-v)$ is convex. For $v\ge a$ its derivative is at least $v/2-3a/16>0$. Apply Jensen at the mean magnitude, which is at least $R$. The claimed difference follows by comparing the forced order with $A$.

## A common bound independent of $R$

It suffices to consider $s<b$. Let $u=s/b$, and partition at $s_j=j(1-a)/12,\ j=0,\ldots,5$, using the largest $j$ with $s\ge s_j$. Then
$$
 q\le\min(s,(1-a)/2)\le(j+1)(1-a)/12,\qquad
 \frac{g(b,s)-g(a,s)}{b-a}\le\frac{1-u^2}{4}.
$$
The latter bound uses the increasing derivative in ability. Write $D=D_b(-s)$, $e=\max(1/2,1-2tab)$. As $tb^2\le1/4$, we have $aD-b+s\ge 2a-b+es_j$ and
$$
 P_b(-s)g(a,K_b(-s))
 =\frac{(b-s)(aD-b+s)_+^2}{16abD}
 \ge\frac{(1-u)(2a-b+es_j)_+^2}{32a}.
$$
Define
$$
 p_j=\min\left(1,\frac{\lambda_r(2a-b+es_j)_+^2}{16a(1-a)}\right),\qquad
 l_j=\max(p_j,\min(1,s_j/b)).
$$
The negative of $S(R)$ is at most $q(1-u)(1+u-2p_j)/4$. The quadratic in $u$ attains its constrained maximum at $l_j$, giving the loss allowance
$$
 L(r)=\frac{1-a}{48}\max_{0\le j\le5}(j+1)(1-l_j)(1+l_j-2p_j).
$$
The maximum for each bin decreases in both $p_j$ and its lower constraint on $u$. Thus the [verifier](verify.cpp) uses lower endpoints for these two inputs.
