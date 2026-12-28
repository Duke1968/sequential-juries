# Maximal fifth ability after a split and dissent

**Lemma.** In the notation of [the two split histories](endpoint-confirm.md), at $W=1$,
$$
 (1-\delta)F_++1.25\delta\le1.47.
$$

Take $\sigma=+1$ there. Write $b=-B$, $c=-C$, so
$$
 A=[2-tm(1+m)]^2/4,\quad
 b=[2-t(1+2m-m^2)]/8,\quad c=[2+t(1-3m^2)]/8 .
$$
Recall $1/16\le m=M\le.46$, $k=(1-m)/(2-tm(1+m))$, $l=tk^2$, $L=2(1-l)$. Thus
$$
 0\le h\le H=1-k\le(1+m)/2,\qquad l\le1/4,\quad E\ge5/4.
$$

## Two opening weights

We need only prove
$$
 X+\mu Y\le1.47+.33itm,\qquad \mu=1+3itm,\qquad i=0,1. \tag{1}
$$
Indeed the expression to be bounded is $(1-\delta)X+(1+txm/2)Y+1.25\delta$. When $Y\le0$ this is at most $\max(X+Y,1.25)$. Otherwise replace $txm/2$ by $\delta$, since $m\le y/2$. From the definition of $m$,
$$
 \frac{\delta}{1-\delta}=\frac{txm(1+x/(2y))}{2(1-x/(2y))}\le1.5tm.
$$
Divide by $1-\delta$ and check the two endpoints in this quotient, giving (1).

For $X+\mu Y$ the constant and linear terms in the expansion from the preceding proof are
$$
 P=2(1-l)(A-\mu b),\qquad Q=2Al+2\mu(c-b)-2\mu l(2b+c).
$$
We bound the factor of $h^2$ by
$$
 R=A[-2.5+H^2/2+l]+\mu[b(2.5+1.5H-3l)+c(2+.8H-l)]. \tag{2}
$$
To verify this, $n/E=n^2/[(2-l)n-l]$ is convex on $[k,1]$. Its secant slope there equals
$$
 \frac{2-tk(1+2k)}{L[2-tk(1+k)]}\ge1/2
$$
since $tk(1+k)\le1$. Hence $n/E\le1/L-h/2\le n/2+2l/3$. Its multiplier $(3-h)A-3\mu b$ is positive since $b\le A/4$ and $\mu\le2.38$. Combine
$$
 -\mu l(b+c)/n+\mu lhb(1+2n)/(nE^2)\le-\mu l(b+c)
$$
using $c\ge b$ and $E^2\ge1.5$. Finally use $1/E\le.8$, discard the negative term $-(2/3-.64)Alh$ and increase $h$ to $H$ in the resulting factor.

Thus with
$$
 U_i=1.47+.33itm-P,\quad V_i=2U_i-QH,\quad Z_i=U_i-QH-RH^2,
$$
the slack in (1) is at least
$$
 U_i(1-p)^2+V_i p(1-p)+Z_i p^2,\qquad p=h/H .
$$
We prove the following sufficient bounds. In each row the square of the negative lower bound is less than four times the product of the other two.
$$
\begin{array}{c|ccc}
 i&U_i\ge& V_i\ge&Z_i\ge\\ \hline
 0&.017&-.058&.06\\
 1&.030&-.046&.02
\end{array}
$$

## Constant and mixed terms

We have
$$
 U_0\ge-.03+t(.125+.75m+1.5m^2)+t^2 D,\qquad
 D=\begin{cases}.049,&m\le.1,\\0,&m>.1.\end{cases}
$$
Indeed expand using $Al=t(1-m)^2/4$ and
$$
 1/4-b/A\ge t(1-3m^2)/8.
$$
This gives $2.625m^2$ in place of $1.5m^2$ before subtracting $t m^2(1+m)^2/2$ from the linear coefficient. The stated $D$ is bounded by $(1-m)^2(1-3m^2)/16$. When $i=0$, since $2b+c\ge5A/8$,
$$
 Q/t\le (1+m-2m^2)/2+3(1-m)^2/16\le.694 .
$$
Thus
$$
 V_0\ge-.06+t(-.097+1.153m+3m^2)+2t^2D .
$$
Furthermore
$$
 U_1-U_0=tm[.33+6(1-l)b]\ge tm[.33+.5625(1-m)^2],
$$
$$
 V_1-V_0\ge tm[.66+9b-6H(c-b)]\ge tm(.99-3.2m).
$$
For the latter insert $b\ge(1-m)^2/8$, $c-b\le(1+m-2m^2)/4$ and complete the square. All four bounds in the table follow by taking $m=1/16,.1$ with the respective choices $D=.049,0$ and then $t=1/4$, since each lower bound increases on these pieces.

## A chord at fixed posterior magnitude

Set $d_0=.06,d_1=.02$. Write $W_i(t,x)$ for $Z_i$ with $H=1-x$ and $l=tx^2$, keeping $m$ fixed. This is cubic in $t$ at fixed $x$. We need its value at $x=k$. Put
$$
 k_*=\frac1{2+m},\qquad
 k_*-k=(1-t)\frac{m(1+m)k}{(1-m)(2+m)}\le1.1(1-t)mk .
$$
Both $k,k_*$ are in $[.27,.5]$. Write $W_i=\sum_{j=0}^3 a_j t^j$ and $G_i=-a_2-(1+t)a_3$. Thus
$$
 W_i(t,x)=tW_i(1,x)+(1-t)[W_i(0,x)+tG_i].
$$
The three estimates needed, with $L_0=.66,L_1=1.66$, are
$$
 W_i(1,k_*)\ge d_i,\qquad
 x\,\partial_x W_i(1,x)\le L_i,\qquad
 W_i(0,x)+G_i\ge d_i+1.1m L_i. \tag{3}
$$
Indeed the first two imply $W_i(1,k)\ge d_i-1.1(1-t)mL_i$ by the mean value theorem. Also
$$
 200W_i(0,x)=54+195x-670x^2+515x^3-100x^4>12
$$
since $195-670x+515x^2-100x^3$ decreases to $-23.75$. Interpolation between this and the third estimate in (3) proves $W_i(t,k)\ge d_i$.

## The two endpoint values

At $t=1$, multiply $W_i(1,k_*)-d_i$ by $800(2+m)^4$. For $i=0$ the result is
$$
 68+4166m+31692m^2+45004m^3+m^4(18148-3450m-3660m^2-600m^3)>0.
$$
For $i=1$ it is
$$
 580+2274m-15282m^2-9244m^3+47232m^4+60474m^5+25590m^6+3720m^7 .
$$
Put $y=m-1/3$. The constant and linear terms become $121312/729+(97816/243)y$. The remaining factor of $y^2$ is at least
$$
 34420+(3820184/27)y+162000 y^2>0 .
$$
Indeed the factor at $y^4$ before lowering it is $1759448/9+120334y+34270y^2+3720y^3$, and $y\ge-13/48$. The stated lower bound follows by completing the square. The constant and linear terms together are positive.

## Slope and chord bounds

For short multiplication, with $h=1-x$ and $l=tx^2$ write
$$
\begin{aligned}
 W_i={}&1.47+.33itm-A[2-2lx+(-2.5+l)h^2+h^4/2]\\
 &+\mu b[2+2h-(2.5+1.5h)h^2+l(-2+4h+3h^2)]\\
 &-\mu c[2h+(2+.8h)h^2-l(2h+h^2)] .
\end{aligned}
$$
Put $z=.5-x\in[0,.23]$. First write $80x\,\partial_x W_i(1,x)=\sum_{j=0}^4 u_jz^j$. Differentiating the preceding display gives
$$
 8u_0=397-60m^4+
 \begin{cases}
 190m-407m^2-120m^3,&i=0,\\
 2101m-557m^2-1881m^3,&i=1 .
 \end{cases}
$$
This is below $640L_i$ by completing the square in the first case and increasing $m$ to $.46$ in the second. The remaining terms sum to a nonpositive number. Here are upper bounds obtained by $0\le m\le.46$ in the higher powers.
$$
\begin{array}{c|ll}
 & i=0&i=1\\ \hline
 u_1 &-275.75+167.5m+378.25m^2&-275.75+420.25m-132m^2\\
 u_2 &621.5-715m-462m^2&621.5-2450.5m+1118m^2\\
 u_3 &-417+450m+327m^2&-417+639m+237m^2\\
 u_4 &-240+240m+360m^2&-240+960m
\end{array}
$$
In both columns $u_1,u_1+.23u_2,u_3,u_3+.23u_4$ are negative by substitution or convexity.

Finally let $80(W_i(0,x)+G_i)=\sum_{j=0}^4 v_jz^j$. This is affine in $t$. Using $t=0,1$ and $m\le.46$ gives the following lower bounds.
$$
\begin{array}{c|ll}
 & i=0&i=1\\ \hline
 v_0&15.6+18.75m+43m^2+41m^3&15.6+94.8m+189m^2-139m^3\\
 v_1&70.5-100m-178m^2&70.5-424m^2\\
 v_2&-59+130m&-59-415m^2\\
 v_3&-160&-291\\
 v_4&-45&-112
\end{array}
$$
For example, for $i=0$ the two expressions for $(v_2+59)/m$ are
$170+185m-210m^2-105m^3$ and $170+115m-350m^2-175m^3$.
For $i=1$ the corresponding expressions are
$423.5-430m-325.5m^2-105m^3$ and $303.5-830m-435.5m^2-175m^3$.
In the last case add $415m$ before checking the sign. In each case the endpoint values suffice by concavity.

The terms beyond $v_0$ therefore total at least $z(47.7-70.1m-178m^2)$ and $z(39.8-520m^2)$ respectively. For the first use $-99+130m<0$ as a lower bound on $v_2+zv_3+z^2v_4$, and for the second use $-132-415m^2$. Subtract $80(d_i+1.1m L_i)$ and take $z=0,.23$. At zero the two lower bounds are positive by completing squares, using $m^3\le.46m^2$ in the negative cubic term. At $.23$ both cubics decrease up to $m=.46$, where both exceed $.68$. This proves (3), the endpoint bounds and the lemma.
