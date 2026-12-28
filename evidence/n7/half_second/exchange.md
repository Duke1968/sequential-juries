# Exchange on the large-second interval

In the [theorem](README.md), write $y=y_0+l,\ d=d_0-l$ for $0\le l\le d_0-y_0$, and differentiate along this path. The order is $(x,y,H,1,b,d,a)$. In units of $M$ use
$$
 D(v,h)=2+tv(h-v),\quad K(v,h)=(v+h)/D(v,h),\quad
 P(v,h)=(v+h)D(v,h)/(4h)
$$
on active votes. A copy preserves bias. The first four voters always observe, since $x<y$, the magnitude before $H$ is at most $3/8$, and that before $1$ is at most $11/16$.

## Moment and costs

Use $F=4[(\rho-1/2)/M-1/4]$. Through four it equals the second moment of bias before the fourth voter. Put $v=x/2,\ s=tH^2$. Its derivative is at least
$$
 \frac{12-4s+s^2}{32}(1-tv^2)y .
$$
Indeed the [one-vote second moment](../moment/README.md) for $H$ as a function of squared input has increasing slope at least $(12-4s+s^2)/16$. Subtract that multiple of the squared bias. The remainder is even convex in signed bias and its expectation increases weakly as $y$ spreads the two posterior endpoints at fixed mean. The second moment after vote two has $y$ derivative at least $(1-tv^2)y/2$ by the same formula.

A confirmation by the fourth voter leaves magnitude at least $1/2$, so all subsequent gains vanish. For dissent apply the [signed-cost calculation](../second_d_below/README.md#1-signed-costs-at-vote-four) on four branches. In those formulas replace the ability at three by $H$, at four by $1$, and at five by $b$. In particular with confirmation and dissent signs $i,j$ at two and three, take
$$
 r=K(iv,y),\quad u=K(jr,H),\quad
 B=4P(iv,y)P(jr,H)P(-u,1),\quad k=K(-u,1).
$$
The [driver](exchange.cpp) bounds minus the derivative of all subsequent gains weighted by $B$. It uses the [same sixth and seventh costs](../second_d_below/README.md#2-remaining-costs) and shared routine `last`. The needed signs follow as below.

## Signs at the last two votes

Write $X$ for magnitude entering vote six and $L=-\dot X$. For an active vote,
$$
 K_v(v,h)=\frac{2+2tv^2-t(h-v)^2}{D(v,h)^2},\qquad
 K_h(v,h)=\frac{2(1-tv^2)}{D(v,h)^2}.
$$

* At two, $K_h\le2/(2-3/16)^2$. At three, $K_v\le64/95$ since positive inputs give $K_v\le(1+v^2)/2$ (here $|v|\le3/8$) and negative inputs give $K_v\le1/D\le64/95$.
* At four $K_v(-u,1)\le1$. Indeed the denominator minus numerator is $2+t(1-2u-5u^2)+t^2u^2(1+u)^2$. Since $2u+5u^2-1\le5u(1+u)/2$ on $[0,11/16]$, this is positive.
* At five $K_v\le2/3$ if active, and the copy slope is one. Thus $|L|<1/2$. At active vote six $K_h\ge(3/5)K_v$ since $|X|\le1/2$. Hence $K_h+mLK_v>0$ for either required sign $m$. This permits bounding the positive seventh cost by raising $a$ to $b$.
* If six copies, gain at seven is possible only on a 3–1 input to vote five. The fifth sign needed to keep six live is $j$. Since $\dot k$ has sign $-j$, this implies $L\ge0$, also when vote five copies, which then requires $j=1$.

## Coverage

Use $(w,y,d,t,H,b)$ with $w=x/(2y)\in[0,1/2]$, $y,d\in[1/8,1/2]$ and $b\in[3/16,1/2]$. Contract boxes by
$$
 \max(1/8,2wy)\le y_0\le\min(y,d),\quad
 b\le y+d-y_0,\quad b\ge 1/2-H/4-\min(y,d)/8 .
$$
The interval scale is $2^{24}$ and weights are $(2,5,6,1,3,6)$. Each accepted box gives
$$
 \dot F>\frac5{16}(y-d).
$$
The right side integrates to zero. Continuity and piecewise rationality allow integration through all copying thresholds, giving strict improvement.
