# The middle coefficient for the active rotation with $h<x$

Use $U=K(x/2,1)$, $e=1-h$, $l=(x-h)/e$, $q=th/2$ and $C$ from [the agreement argument](agreement.md). We have $h\ge7/12$, since $h\ge(4+2h)/(8+h(2-h))$ and $6h+2h^2-h^3$ increases to a value below 4 at $7/12$. Also $h/x\ge2/3$. Define
$$
 I_x=(1+x/2)[2h-1-x/2+thx(1-x/2)/2],\quad
 J_x=(1-x/2)[2h-1+x/2-thx(1+x/2)/2].
$$
Use $I=I_h,J=J_h$. Set
$$
 N=h[4(1-x)+x^2-h^2/x]/e,\qquad
 m_0=e+qh(1+h/4),\quad u_0=1-h/4-2qh^2/5 .
$$
For $S$ (opening split followed by dissent from vote two) write
$$
 V=K(-h/2,x),\quad W=K(-x/2,1),\quad
 k=(W-V)/e,\quad u=1-V,\quad H=2-tV(1+V),
$$
$$
 L=(x+h+h^2/x)/2,\qquad
 m=m_0+l\left[\frac hx-1+\frac L2-
 \frac{th}2\left(\frac L2-e+\frac{x^2-e(x+h)}4\right)\right]
 -\frac{tJ_x}H [V-k(h+W+V)]_+ .
$$
We prove
$$
 N-C+3I_x/20-mu\le
 P_0-lh(3/2-t/4),\quad
 P_0=1+h+3h^2/4-\frac{th^2}4[9/16+h(1+h)/2]+3I/20-m_0u_0 . \tag{1}
$$

## The change in $mu$

Both $V,W$ are at most $7/16$ since $K(-2/7,1)\le7/16$. Write $k=(1-l)k_b+l k_a$, using first the ability increment $x\to1$ at input $-h/2$, then the input decrement $-h/2\to-x/2$ at ability 1. Thus
$$
 k_b\ge\frac{2(1-th^2/4)}{(2-3th^2/4)^2}\ge\frac12+th^2/4,
 \qquad k_a\ge-1/4.
$$
The second follows from $0\le K_v(-a,1)\le1/2$ for $0\le a\le1/2$ by differentiation. Since $(h+W+V)/2\ge V$,
$$
 \frac{[V-k(h+W+V)]_+}H
 \le l\frac{7/16+(1+14/16)/4}{2-(7/16)(23/16)}<2l/3.
$$
Also $J_x\le j=J+e^2/9$ since $J_x-J\le(x-h)(1-3h/2)-(x-h)^2/4$ and $(1-3h/2)_+\le e/3$.

The function $h/x-1+L/2$ decreases in $x\le1$. Evaluate at $\min(3h/2,1)$ and take the tangent to the resulting quadratic on the right at $h=2/3$. The result is a lower bound
$$
 b=\begin{cases}19h/24-1/3& h\le2/3,\\19h/12-31/36&h\ge2/3.\end{cases}
$$
Since $L$ and $x^2-e(x+h)$ increase in $x$, we conclude that
$$
 m\ge m_0+l d,\qquad d=b-th(2h^2+5h-3)/8-2tj/3 .
$$
This lower bound is positive. Indeed $e+b\ge19/36$, $j\le3/4+e^2/9$ by monotonicity of $J|_{t=0}$ in $h$, and $m_0-th(2h^2+5h-3)/8\ge e$.

Since $2-th(x+h/2)/2\ge5/4$,
$$
 u=1-\frac{x-h/2}2-\frac{th(x^2-h^2/4)}{4[2-th(x+h/2)/2]}
 \ge u_0+\gamma-l\delta ,
 \quad \gamma=th^3/20,\quad \delta=e[1/2+th(1+h)/5].
$$
Consequently
$$
 (mu-m_0u_0)/l\ge m_0(\gamma-\delta)+
 d(u_0+\gamma-r\delta)
$$
for at least one $r\in\{0,1\}$, by affinity in $l$ of the second term before choosing the endpoint.

## The remaining terms

Subtract the terms independent of $t$ in $N-C$ from their value at $x=h$ and divide by $l$. The result is
$$
 h(4-h/x)-3(x+h)/4=3h/2+(x-h)(h/x-3/4)\ge3h/2-e/12 .
$$
The coefficient of $t$ in $C$ is at least its contribution used in $P_0$ plus
$$
 l(x+h)\big\{e[9/16+h(1+h)/2]/4-h(x^2+h^2)/16\big\}\ge l c,
 \quad c=e(1+h)[9/16+h(1+h)/2]/4-h(1+h)(1+h^2)/16 .
$$
Indeed the expression divided by $l$ is concave in $x$, and at $h$ exceeds $c$ by $e(20h^3+8h^2+5h-9)/64\ge0$.
Finally $3(I-I_x)/20\ge l Q$ by integrating the derivative in $x$, where
$$
 Q=3e[2-h-th(1-3h^2/4)]/40 .
$$
Hence (1) follows if for $r=0,1$
$$
 F_r=-e/12+th/4+tc+Q+m_0(\gamma-\delta)+d(u_0+\gamma-r\delta)\ge0 .
$$

## One-variable concavity and endpoints

For each affine piece of $b$ write $(F_r)_{hh}=g_0+g_1t+g_2t^2+g_3t^3$. In the following pairs the left piece comes first.

* For $r=0$, $g_0=(-109/240,-7/120)$ and $g_3=-h(21h^4-80h^2+48)/120\le11/120$. Also
$$
 \begin{aligned}
 -1440g_1&=(7848h^2-1712h+1479,\ 7164h^2-1484h+1935),\\
 4320(g_1+g_2)&=2430h^4+9580h^3+
 (-28236h^2+4776h-445,\ -26184h^2+4092h-1813).
 \end{aligned}
$$
Both $g_1$ and $g_1+g_2$ are below $-1/4$ using $h^4,h^3\le h^2$.
* For $r=1$, $g_0=(-299/240,-197/120)$ and $g_3=h^3(21h^2-40)/40<0$. Also
$$
 \begin{aligned}
 -1440g_1&=(8424h^2-628h-1297,\ 10476h^2-1312h-1297),\\
 1440(g_1+g_2)&=2970h^4+3620h^3+2257+
 (-6468h^2-1724h,\ -8520h^2-1040h).
 \end{aligned}
$$
Here $g_1<0$ and $g_1+g_2<1$ by $h^4,h^3\le h^2$ and the piece endpoints.

Thus both $F_r$ are concave on each piece. At $h=1$ they equal $(2-t)(18t^2-141t+130)/480>0$. At $h=7/12,2/3$ the following table gives the coefficients of positive multiples of $F_r$, in descending order. Replacing $t^3$ by $t^2$ gives a lower bound with positive leading term and negative discriminant in each row.

| $h$ | $r$ | Multiplier | Cubic | Quadratic | Linear | Constant |
|---|---|---|---|---|---|---|
| $7/12$ | 0 | 8599633920 | $-95261047$ | 714425278 | $-297945792$ | 49144320 |
| $7/12$ | 1 | 2866544640 | $-8857289$ | 239919386 | $-233911104$ | 93104640 |
| $2/3$ | 0 | 2099520 | $-32768$ | 253184 | $-307359$ | 167184 |
| $2/3$ | 1 | 699840 | $-4096$ | 78688 | $-139773$ | 78408 |

This proves (1).
