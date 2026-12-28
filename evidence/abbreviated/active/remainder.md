# A Taylor remainder after an opening split

Use $1/2\le h\le1$, $0\le p\le h/2$, $0\le t\le1$. Write
$$
 a=(h-p)/2,\quad b=(1-p)/2,\quad u=p(a+p),\quad v=p(b+p),\quad
 M=a/(1-ut),\quad J=b/(1-vt),
$$
$$
 m=1+h-4p+tp(h+p^2),\qquad \eta=M(1+M),\qquad r=(1-M)/(2-t\eta).
$$
With $w_S$ from the [two moment estimates](../rotation/moments.md), write
$$
 R=\frac14\left[\frac{m(1-M)^2\eta}{2(2-t\eta)}-w_S(1-r^2)\right].
$$
For $[F]_i$ the coefficient at degree $i$ in its expansion about zero, put $\operatorname{rem} F=F-[F]_0-t[F]_1-t^2[F]_2$. We prove
$$
 \operatorname{rem} R\ge -t^3[.00065+.00138(2p/h)^2].
$$

## 1. The first summand

Set $y=t/(1-ut)$, $\sigma=a(1+a)/2$, $\rho=a^2u/2$. Since $M=a(1+uy)$,
$$
 r=\frac{1-a-auy}{2(1-\sigma y-\rho y^2)} .
$$
All $y$ coefficients are nonnegative since $1-a^2\ge2u$ by $a\le1/2$, $u\le3/8$, and the denominator gives a positive recurrence. The expansions converge throughout the range by $2-t\eta>0$. Write
$$
 H=(M-M^3)r=\sum_{i\ge0} H_i y^i.
$$
The first summand inside the brackets of $R$ is $mH/2$. We have
$$
 H_1\ge a u(1-3a^2)(1-a)/2\ge0,
 \qquad H_2\ge-\frac{auH_1}{2(1+a)}. \tag{1}
$$
For the second inequality multiply the difference by $8(1+a)/a^2$. This is quadratic in $u$ with leading coefficient $2(16a^3+3a^2-10a-1)<0$. At zero the assertion is immediate. It remains to check the upper bound $u\le\min(6a^2,(1-2a)(1-a))$ following from $p\le2a$ and $p\le1-2a$.

* At $u=6a^2$, $a\le1/4$, the scaled difference divided by $a$ is
$$
 1219a^6+278a^5-805a^4-148a^3+17a^2+14a+1
 \ge1+14a-71a^2>0 .
$$
* At $u=(1-2a)(1-a)$ and $a\ge1/4$, the scaled difference divided by $a(1-a)^2$ is
$$
 151a^4-69a^3-73a^2+65a-10.
$$
Setting $z=a-1/4$ and multiplying by 256 gives $38656z^4+20992z^3-17440z^2+6400z+307>0$ by $z\le1/4$.

The recurrence yields
$$
 H_3=\sigma H_2+\rho H_1+a^3u^3(4a-1)/2\ge3\rho H_1/10.
$$
Indeed $\sigma H_2\ge-\rho H_1/2$ by (1). For $a<1/4$ the last term costs at most $\rho H_1/5$ since
$$
 2u(1-4a)\le12a^2(1-4a)\le1/9<(3/4)(13/16)/5 .
$$
Also $H_4=\sigma H_3+\rho H_2+a^4u^4/2\ge0$ since $u/(1+a)^2\le(3/8)/(9/8)^2<3/10$. All later coefficients are nonnegative by the homogeneous recurrence. Returning to $t$, only $H_2 y^2$ can have negative coefficients. At degree $i\ge2$ its sum with $H_1 y$ contributes
$$
 u^{i-2}[uH_1+(i-1)H_2] .
$$
For the tail as a whole,
$$
 \operatorname{rem} H\ge
 \frac{t^3u}{(1-ut)^2}[uH_1(1-ut)+(2-ut)H_2]\ge0
$$
by (1), $1-ut\ge5/8$ and $a/(2+2a)\le1/6$. As $[H]_2\ge0$ and $m$ is affine with nonnegative coefficients, $\operatorname{rem}(mH)\ge0$.

## 2. The correction weights

The weight is nonnegative throughout this domain. Indeed, with $\kappa=(1-tp^2)/(2(1-ut)(1-vt))\ge1/2$,
$$
 w_S=(1-p)(2-2vt)(h-J)[\kappa(h+J+M)-M]\ge0
$$
since $M\le J\le1/2\le h$. Put $w_i=[w_S]_i$. By the identity $w_S=m\eta-N_{-p}$ in the [moment argument](../rotation/moments.md), for $i\ge1$,
$$
 w_i=(1+h-4p)[a+(i+1)a^2]u^i
 +p(h+p^2)(a+ia^2)u^{i-1}
 -4(i+1)\frac{b^4v^i-a^4u^i}{1-h}. \tag{2}
$$
At $h=1$ take limits. We claim
$$
 w_1\ge-1/32,\quad w_2\ge-49/3072,\quad
 w_3\le.0055(2p/h)^2,\quad w_i\le0\ (i\ge4).
$$

First $w_1=p(1-p)(1+h)[2h(h-p)-(1-p)^2]/4$. Hence the loss is at most $p(1-p)[1/2-p(1-p)]/2\le1/32$. Also
$$
 \begin{aligned}
 \frac{16w_2}{p^2(1-p)}={}&6h^4+3h^3-3h^2-3h-3\\
 &+p[-h^3-8h^2p+5h^2-2hp^2+3h+3]+2p^2(p^2-4p+3).
 \end{aligned}
$$
The first line is convex and its tangent at $2/3$ equals $37h/9-7$. The bracket is at least 4 by $p\le h/2$. Thus the display is at least $12p-7$ and the bound follows by $p(1-p)\le1/4$, $p(7-12p)\le49/48$. For $p=0$ all the weights in (2) vanish.

For the remaining estimates take $p>0$ and set $s=p/a\le2$, $x=(b-a)/a\ge0$, $U=1+s$. Normalize $Z_i=w_i/(p^i a^{i+3}U^{i-1})$. Formula (2), using $1=2b+p$, becomes
$$
 \begin{aligned}
 Z_i={}&2(2+x-s)(3+2x+s+i)U\\
 &+[4(1+x)+2s(2+x)+2s^2](2+2x+s+i)\\
 &-2(i+1)U[(1+x)^4(1+x/U)^i-1]/x .
 \end{aligned}
$$
This decreases with $i$. The first two lines increase by $8+6s+(6+4s)x$, whereas the quantity subtracted increases by at least
$$
 2U[4+(2i+2)/U+(6+4(2i+2)/U)x]
$$
from the first two nonconstant powers of $(1+x)^4(1+x/U)^i(1+(i+2)x/U)$.

For $i=3,4$, all powers above the quadratic have nonpositive coefficients. The quadratic coefficients are negative, since the positive contribution is $4U+2(4+2s)$ and the last line alone subtracts at least $2(i+1)U(4+6i/U)$. The linear coefficients, multiplied by $U$, are respectively
$$
 4(s^3-s^2-26s-30),\qquad
 2(2s^3-6s^2-91s-113),
$$
both negative. Thus $Z_4\le Z_4(0)=2(s-2)(2s+7)\le0$ and $Z_3\le Z_3(0)=4(s-1)(s+3)$. If $s\ge1$, using $a\le1/(s+2)$,
$$
 \frac{w_3}{(2p/h)^2}\le
 \frac{s(s-1)(s+1)^2(s+3)}{(s+2)^7}\le90/16384<.0055 .
$$
The fraction increases up to 2 by its logarithmic derivative, since $1/2+1+2/3+1/5>7/3$.

## 3. Multiplying the series

Put $c_i=[r^2]_i\ge0$. For $r_0=(1-a)/2$, $r_1=a(1-a^2-2u)/4$ we have
$$
 c_1=2r_0r_1\le1/16,\qquad
 c_2=r_1^2+2r_0[(\sigma+u)r_1+\rho r_0]\le1/30 .
$$
For the second bound, $r_1^2\le9/1024$ and $2\rho r_0^2\le3/512$. Also $(\sigma+u)(1-a^2-2u)\le(1+a)^2/8$ by completing the square, giving $2r_0(\sigma+u)r_1\le9/512$.

Expand $r^2$ to order two in the product with $w_S\ge0$ and retain the exact $w_S$ there. Thus
$$
 \operatorname{rem}[-w_S(1-r^2)]
 \ge -(1-c_0-c_1t-c_2t^2)\operatorname{rem}w_S
 +t^3[w_2(c_1+tc_2)+w_1 c_2].
$$
The factor $1-c_0-c_1t-c_2t^2$ is between zero and one. Using the preceding bounds, the loss divided by $4t^3$ is at most
$$
 \frac14\left[.0055(2p/h)^2+\frac{49}{3072}(1/16+1/30)+1/960\right]
 \le.00138(2p/h)^2+.00065 .
$$
This proves the claimed remainder bound.
