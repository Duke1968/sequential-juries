# Split opening when the fourth and fifth normalized abilities are at least one half

The old suffix is $(x,1,w)$, the new $(1,x,w)$, with $1/2\le x<1$. The incoming magnitude $u$ is at most $1/2$. We prove that the old minus new value is bounded above by $(1-x)(1+x+x^2)/(32x)$ for $1/2\le w\le1$, using the endpoint $w=1/2$ from the companion small-$w$ argument.

After vote three take half the posterior magnitude as baseline. The new minus old baseline is $(1-x)(1-u^2/x)/4$. A mixed third and fourth vote has probability $P$ and probability times final magnitude $Q$. Its contribution beyond baseline, including the fourth vote's information gain, is
$$
 Q+P g(w,Q/P)=Q/2+wP/4+Q^2/(4wP).
$$
Indeed a mixed vote reverses the third vote and leaves the fifth pivotal, and the reversed magnitude is at most $1/2$. Missing branches count as zero. Summing the old minus new contributions gives a function $C+D w+E/w$. If $E\ge0$ it is convex. If $E<0$ and $D\ge0$ it increases. In the remaining case it is bounded by $C$, half the mixed contribution difference without a fifth vote. The baseline and the $w=0$ comparison therefore suffice in that case, by averaging. Only $w=1$ needs a new argument.

## Directional differences

Index the third direction by $v=\pm u$. For third and fourth abilities $p,q$ with $pq=x$, put $A=2+tv(p-v)$, $k=(p+v)/A$, $D=2-tk(q+k)$. The mixed expressions are
$$
 16xP=(p+v)A(q-k)D,\qquad 16xQ=(p+v)A(q-k)^2.
$$
Use these formulas even for the new order at $k>q$, with signed $P$. Denote $16x/(1-x)$ times the old minus new expressions by $m_v,s_v$ respectively. Write $a_v$ for the old reversed magnitude $(1-k)/(2-tk(1+k))$ with $p=x$. It satisfies $0\le a_u\le a_{-u}\le1/2$.

At $w=1$ the function $(P+Q)^2/(4P)$ has a supporting plane $[(1-a_v^2)P+2(1+a_v)Q]/4$ exact at the old pair. For a missing new branch the plane evaluated on the signed expressions is nonpositive. Indeed $k\le3/4$, $q=x\ge1/2$, so $D\ge 2-2k^2$ and more precisely
$$
 \frac{k-q}D\le \frac{3/4-1/2}{2-(3/4)(1/2+3/4)}=4/17< (1-a_v)/2
$$
by monotonicity in $q,k$ (the $q$ derivative has numerator $2tk^2-2$). Thus the plane still gives a lower bound. It suffices to show
$$
 J=\sum_{v=\pm u}\{(1-a_v^2)m_v+2(1+a_v)s_v\}
 \le 16(x-u^2)+2(1+x+x^2).
$$
The indexing counts both votes even when $u=0$.

## Changes with scale

Use a superscript $0$ for $t=0$ and $\Delta$ for a change from zero. Direct subtraction gives
$$
 m_v^0=2(1+x)+8v,\quad
 2s_v^0=-7v^2+(1+x)v-x^2+7x-1,\quad a_v^0=(2-x-v)/4.
$$
We claim
$$
\begin{aligned}
 \Delta m_u&\le0, &
 \sum\Delta m_v &\le-t[(1+x)(1+x^2)/2+2(1+x)u^2],\\
 \Delta s_u&\ge0, &
 \sum\Delta s_v &\le tu^2(1+x+x^2).
\end{aligned}
$$

For mass, expand $16x P=2q(p+v)A-(p+v)^2[2+t(q^2-k^2)]$. With $f_v(p)=(p+v)^4/A^2$ this gives
$$
 \Delta m_v=-t\left[v(4x+(1+x)v+2v^2)+\frac{f_v(1)-f_v(x)}{1-x}\right].
$$
Here $f'_v(p)=2k^3[4+tv(p-3v)]\ge0$. In fact $f'_u+f'_{-u}\ge2p^3$. To see this, set $S=k_u+k_{-u}$ and $T=k_u-k_{-u}$ at this $p$. With $i=tu^2$, $j=tp^2$,
$$
 S=\frac{4p(1-i)}{(2-i)^2-ij}\ge p,\qquad
 T=\frac{2u(2-i-j)}{(2-i)^2-ij}\ge u/2.
$$
For the latter inequality $4(2-i-j)-(2-i)^2+ij=4(1-j)+i(j-i)\ge0$. Therefore
$$
 f'_u+f'_{-u}=\tfrac12(4-3i)(S^3+3ST^2)+\tfrac12 tup(3S^2T+T^3)
 \ge2p^3-\tfrac32 i p^3+\tfrac{39}{32}pu^2+\tfrac34 i p^3\ge2p^3 .
$$
Integration from $x$ to $1$ gives the claimed mass bound.

For the moment, differentiation gives $16x\,\partial_t Q=v(p^2-v^2)(q^2-k^2)$. For $v=u$ the old minus new derivative is nonnegative because $k_1\ge k_x\ge u$ and
$$
 (1-u^2)(k_1^2-u^2)\ge(x^2-u^2)(k_x^2-u^2),
$$
where the subscripts here denote third abilities. For the sum, the public magnitude after vote three has second moment
$$
 u^2+\frac{(p^2-u^2)(1-tu^2)^2}{(2-tu^2)^2-t^2u^2p^2}.
$$
This follows by substituting the two probabilities. The summed mixed moment is the expectation of $(q-k)^2/(4q)$, including the signed extension. The mean of $k$ is independent of $t$. Set $H_p=1-4(1-i)^2/[(2-i)^2-ij]$. Then $0\le H_1\le H_x\le i$ because $4(1-i)^2\le(2-i)^2-ij\le4(1-i)$. Thus
$$
 \sum\Delta s_v=\frac{(1-u^2)H_1-x(x^2-u^2)H_x}{1-x}
 \le i(1+x+x^2-u^2).
$$
This proves the claims.

## The tangent slopes

At the new slopes $a_v$, the contribution to $J-J^0$ from changing $m_v,s_v$ is at most
$$
 \tfrac34\sum\Delta m_v+3t u^2(1+x+x^2).
$$
Indeed the larger mass coefficient multiplies $\Delta m_u\le0$ and the smaller moment coefficient multiplies $\Delta s_u\ge0$. Apply the sum bounds after equalizing the coefficients in each pair.

It remains to change $a_v$ while keeping $m_v^0,s_v^0$. Put $e_v=a_v-a_v^0$. For $k=K(v,x)$,
$$
 e_v=\tfrac12 t k[v(x-v)/2+a_v(1+k)],\qquad
 0\le e_u\le t(x+u)/4,\quad 0\le e_{-u}\le t(x-u)/6.
$$
For the first estimate use $a_v(1+k)\le(1+k)/(2+k)\le2/3$ and $u(x-u)\le1/4$. For the second put $j=u(x+u)\le3/4$. Since $k\le1/2$, $3/8\le a_{-u}(1+k)\le2/3$. Therefore $0\le a_{-u}(1+k)-j/2\le2/3-j/2\le(2-j)/3$.

Now $2s_v^0-2a_v^0m_v^0=3[2x-1-2(1-x)v-v^2]$. The slope change in $J$ is
$$
 \sum[(2s_v^0-2a_v^0m_v^0)e_v-m_v^0 e_v^2]
 \le t\left[\frac{(2x-1)(5x+1/2)}4+\frac15\right].
$$
Indeed the constant part uses $e_u+e_{-u}\le t(5x+u)/12$. The linear part costs at most $t(1-x)u(x-u)\le t/27$. The quadratic part costs at most $tu^2(x-u)/2\le t/8$. Finally $m_u^0\ge0$ and $m_{-u}^0\ge-1$ give at most $t/36$ more. These three fractions sum to less than $1/5$.

## Final sign

At scale zero the slack in the proposed upper bound for $J$ is
$$
 A(x)+(7-3x)u^2/4,\qquad A(x)=(-x^3+31x^2-30x+8)/4>0,
$$
using $30x^2-30x+8>0$. Subtracting the preceding bounds leaves an affine expression in $t$. At $t=1$ its coefficient of $u^2$ is $(7-3x)/4+3(1+x)/2-3(1+x+x^2)<0$. Substituting $u=1/2$ gives
$$
 \frac{2x^3+78x^2-107x+41}{16}-\frac15>0
$$
by the negative discriminant of $78x^2-107x+41-16/5$. This completes the endpoint $w=1$.
