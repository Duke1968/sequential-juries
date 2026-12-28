# Confirmation gain when the second ability is below the fourth

Use the [joint suffix notation](../exchange/joint.md) with $b=y/z\in[1/2,1]$, $z\ge.59$, $0<X,W\le y$. Put $k=K(M,1)$, $p=P(M,1)$, $\beta=1-tk(z+k)/2$, $v=1-k/z>0$ and $r=Bv/(2\beta)\le1$. The combined conditional gain $pE$ decreases in $M$ at fixed $W,z,t$. Consequently the confirmation bound (2) in the joint calculation holds with $J=(2+tb^2)/(8b)$, since $zP'\le J$.

## A derivative comparison

Set
$$
 R=\frac{1-k/z}{2b\beta},\quad L=\frac{tz(z+2k)}2,\quad P_*=2bLR,\qquad
 F=2-(1-P_*)\frac{1-R}{1+R},\quad H=k+\frac{z-k}F .
$$
For $1/2\le k\le z$ we have $R\in[0,1]$ by $\beta\ge1-k/z$, and $P_*\le1$ by $t(z^2+2zk-k^2)\le2$. The exact formula in the joint calculation gives
$$
 -\frac{(z-k)E_k}{E}=2-(1-P_*)\frac{1-r}{1+r}\ge F\ge1
$$
since $r\ge R$. As $(pk)_M=(1+M)/2$, it suffices to prove
$$
 p_M H\le(1+M)/2,\qquad p_M=(2+t-3tM^2)/4 .\tag{1}
$$
The rest of the proof uses only $1/2\le k\le z$ and the stated bounds on $b,z,t$.

We first note $0\le H_k\le1$. Indeed $-R\le(z-k)R_k\le0$ by $P_*\le1$. Thus $-P_*\le(z-k)(P_*)_k\le P_*$ using $2(z-k)\le z+2k$. Differentiating $F$ gives
$$
 F+(z-k)F_k\ge \frac{1+3R}{1+R}-\frac{2R}{(1+R)^2}
 =1+\frac{2R^2}{(1+R)^2},\qquad
 (z-k)F_k\le P_*\frac{1-R}{1+R}\le F-1.
$$
These imply the assertion for $H_k$. As $K_M\le1/2$ and $p_M\le3/4$, the difference of the right and left sides of (1) increases in $M$. Thus set $X=y$, giving
$$
 M=bz/(4-3tb^2z^2/2).
$$

## Reduction to $b=1/2$

We prove the same difference increases in $b$ with this value of $M$. Here $M_b\ge z/4$, and the partial derivative $H_b$ at fixed $k$ equals
$$
 2(z-k)(1-P_*)R/[b F^2(1+R)^2].
$$
The total derivative of the difference in (1) is
$$
 M_b[1/2+3tMH/2-p_M H_k K_M]-p_M H_b.
$$
Write
$$
 D=\frac{1/2+3tz/32}{1/2+t/4}-1/2 .
$$
Since $M\ge z/8$, $H\ge1/2$, multiply the derivative by $F^2(1+R)^2/(p_M M_b)$ and use $K_M\le1/2$. The preceding estimates show that a sufficient condition is
$$
 D(1+3R)^2+\tfrac12(1+2R+3R^2)
 \ \ge\ 16(1-1/(2z))R(1-P_*).
$$
Indeed $F\ge(1+3R)/(1+R)$, $H_k=1-[F+(z-k)F_k]/F^2$ and $z-k\le z-1/2$.

Use the following lower bounds for $D,P_*$ and upper bound for $16(1-1/(2z))$ respectively.
$$
 \begin{array}{c|ccc}
 z& D&P_*&16(1-1/(2z))\\ \hline
 [.59,.85]&.42-.20t&.46tR&6.6\\
 [.85,1]&.44-.17t&.78tR&8
 \end{array}
$$
For $D$, set $z$ at the lower endpoint and clear the denominator. Each difference has a quadratic numerator with negative discriminant and positive constant. For $P_*$ use $2bL\ge tz(z+1)/2$. After these substitutions it suffices to check $t=0,1$ by affinity. In each row the two resulting quadratics in $R$ have positive constant and negative discriminant. This proves the reduction.

## The endpoint

Now $M=z/(8-3tz^2/4)$. Put $d=1-z$, $e=1-t$, $M_0=4/29$ and $k_0=29/54$. We have
$$
 M_0-.17d-.015e\le M\le M_0,\quad
 p_M\le.736+.038d-.23e,\qquad k\le k_0+.035e .
$$
For the first use the partial derivatives at $(z,t)=(1,1)$, where they are largest. The second uses $M^2\ge M_0^2-2M_0(.17d+.015e)$. For the third increase $M$ to $M_0$ in $K$ and bound the absolute $t$ derivative by $(1+M_0)M_0(1-M_0)/4$.

We show
$$
 H\le.772-.2d+.165e .
$$
By the slope bounds on $H_k$ it suffices to bound $H$ at fixed $k_0$ by $.772-.2d+.13e$. Its value at $z=t=1$ is less than $.772$. At this fixed magnitude $L\le1.04$ and
$$
 (z-k_0)R_z/R=k_0/z+tz k_0R/2\le1,
 \qquad (z-k_0)(P_*)_z\le2P_* ,
$$
since $tk_0(2z+k_0)\le2$ and $(z-k_0)L_z\le L$. Hence
$$
 F-(z-k_0)F_z\ge\frac{1+3R}{1+R}
 -1.04R\frac{1-R}{1+R}-\frac{2R}{(1+R)^2}\ge.8 ,
$$
by $R(1-R)/(1+R)<.18$. This gives $H_z\ge.2$ since $F\le2$. Finally $R_t\le.71R$ and $(P_*)_t\le1.82R$ by $\beta\ge1-k_0(1+k_0)/2$. Thus
$$
 -H_t\le .464(1.82+1.42)\frac{R}{(1+3R)^2}\le.13.
$$
This proves the bound on $H$. The comparison (1) now follows by multiplying
$$
 (.736+.038d-.23e)(.772-.2d+.165e)
 <(1+M_0-.17d-.015e)/2
$$
and using $de\le.41e$. Consequently the dependence of the gain on $M$ can only help.
