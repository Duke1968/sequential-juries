# Exchanging the second and fifth voters in a descending suffix

**Theorem.** Normalize by $p=a_6$, write $C=a_7/p\ge2$, $t=p^2<1/C^2$, and suppose
$$
 0<e<d\le x<y_0<c_0\le1.
$$
Then
$$
 \rho(x,c_0,1,C,y_0,d,e)>\rho(x,y_0,1,C,c_0,d,e).
$$
Here $\rho$ uses the displayed abilities multiplied by $p$. In particular $2456310$ strictly beats $2356410$ in zero-based ranks. The proof allows information at every position, and uses a six-variable integer interval certificate.

## 1. Comparison along the exchange

Increase $y$ from $y_0$ to $c_0$ and decrease $c$ from $c_0$ to $y_0$ at unit speed. A dot denotes differentiation along this path. Use the [normalized posterior notation](../sixsecond/README.md)
$$
 D(v,b)=2+tv(b-v),\qquad P(v,b)=(b+v)D(v,b)/(4b),\qquad K(v,b)=(b+v)/D(v,b)
$$
when $|v|<b$. Otherwise the voter copies at unchanged magnitude. Subscripts 1 and 2 denote partial derivatives in prior and ability. The normalized gain at magnitude $w$ is $g(b,w)=(b-w)_+^2/(4b)$.

As in the [six-vote exchange](../sixsecond/README.md), write
$$
 4C[(\rho-1/2)/p-C/4]=M+R,\qquad M=\mathbb E u^2,\qquad
 \dot M\ge A_*y,\qquad A_*=(3-t)(1-tX^2)/8,\qquad X=x/2.
$$
Here $u$ is the magnitude before $C$. The moment bound follows from the [one-step moment and secant calculation](../topfive/second.md). Only dissent by $C$ permits additional gains $R$, since confirmation leaves magnitude at least one.

Set $\lambda=.402$ if $y_0\ge1/4$, otherwise $\lambda=11/32$. All finite decimals denote exact rationals. We prove
$$
 -\dot R<\lambda c+(A_*-\lambda)y. \tag{1}
$$
The right side is positive. In the first case $c\ge1/4$ and $A_*\ge(11/32)(15/16)$. In the second $A_*\ge(11/32)(1-c^2/16)$. Thus (1) is immediate for $C\ge23/8$ or $c\le9/16$, where all later voters copy since $u\le7/8$. Elsewhere we verify (1) below. The score derivative then strictly exceeds $\lambda(y-c)$, whose integral is zero. The score is continuous and piecewise rational, including at copying thresholds. On a segment following a copying boundary use the copying formula.

## 2. Conditional costs

A **cost** is the negative derivative of a weighted contribution to $R$. For $i=\pm1$ denoting agreement or a split on vote two, and $j=\pm1$ denoting confirmation or dissent on vote three, put
$$
 p_i=P(iX,y),\qquad v=K(iX,y),\quad \dot v=K_2(iX,y),
 \qquad q_j=P(jv,1),\quad u=K(jv,1),\quad \dot u=j\dot v K_1(jv,1).
$$
Both observations are informative throughout. After dissent by $C$ write
$$
 k=K(-u,C),\quad J=-\dot k=\dot u K_1(-u,C),\qquad B=(C-u)D(-u,C)=kD(-u,C)^2.
$$
Divide all costs on this history by $p_iq_j$ before averaging. Thus the negative derivative of its weight $p_iq_j B$, divided by $p_iq_j$, is
$$
 A=\dot u[2+t(C^2-3u^2)]+B\left[
 \frac{i(X/y)[2-t(y^2+X^2)]}{y(1+iX/y)D(iX,y)}-\frac{j\dot v P_1(v,1)}{q_j}\right]. \tag{2}
$$

If $k\ge c$ all gains vanish. Otherwise with $m=(c-k)/(2c)$ the fifth cost is
$$
 m[A(c-k)/2-BJ]+B[1-(k/c)^2]/4.
$$
After vote five of sign $h=\pm1$ relative to the current favorite, use
$$
 w=K(hk,c),\quad r=-\dot w=K_2(hk,c)+hJ K_1(hk,c),
$$
$$
 B_6=BP(hk,c),\qquad A_6=A P(hk,c)+B[P_2(hk,c)+hJ P_1(hk,c)] .
$$
For $i=1$ retain only $h=j$, since at 3–1 the trailer must win every remaining ballot. For $i=-1$ the tally is 2–2 and both branches are retained. Here $r>0$. Indeed $K_2$ for weak abilities is between $.35$ and $.89$, and $0<K_1\le.75$ by the [one-vote derivatives](../dmove/README.md). For $K_1(-u,C)$ the upper bound improves to $1/2$ since $3u^2<C^2$. Thus $|J|\le.89\cdot.75/2$.

If $w\ge d$ there are no further gains. Otherwise put $l=(d-w)/(2d)$. The sixth cost is
$$
 l[A_6(d-w)/2-B_6r].
$$
Vote seven can occur only on sign $i$ at vote six. Put
$$
 s=K(iw,d),\qquad P_6=P(iw,d),\qquad A_7=A_6 P_6+iB_6 r P_1(iw,d),\qquad
 T=iB_6P_6r K_1(iw,d).
$$
The seventh cost is $m_e[e m_e A_7-T]$, where $m_b=(b-s)_+/(2b)$. It is at most
$$
 m_d[m_d(dA_7)_+-T]_+. \tag{3}
$$
Indeed replacing $A_7$ by its positive part can only increase the cost. Taking the positive part of the bracket now makes both factors nonnegative and nondecreasing in $e\le d$. This eliminates the seventh ability from the certificate.

An additional upper bound for the sum of costs six and seven is $9d(A_6)_+/32$. In fact their joint unweighted gain
$$
 M_i(w)=g(d,w)+P(iw,d)g(e,K(iw,d))
$$
is nonincreasing, with $M_i(0)\le9d/32$. It suffices that $M_i$ be convex since it vanishes for $w\ge d$. For the plus sign it is $B(w)-w$ with $B$ in the [agreement proof](../agreeseven/README.md), and for the minus sign it is $M(w)-w/2$ in the [split proof](../splitseven/README.md). The bound follows from $A_6M_i+B_6 r M_i'$ and $r>0$.

**Small $y$.** For $y\le1/4$ omit the first term inside the brackets in (2). To compensate after averaging add $y/40+27/2048$. Indeed the omitted term is
$$
 \frac{X[2-t(y^2+X^2)]}{4y^2}(G_+-G_-),
$$
where $G_i$ is the expected gain after $C$ on branch $i$, with the weight $B$ included. As in the [six-vote proof](../sixsecond/README.md), the fifth-vote difference is at most $Xy/5$, so it costs at most $y/40$. For the other two votes drop the subtracted gains. On opening agreement and third confirmation the sixth vote cannot learn since $w\ge9/16>d$. Third dissent has probability at most $1/2$ and gives $k\ge3/4$. At $k<c$, $B P(-k,c)\le2k(1-k)\le3/8$. Thus the remaining cost is bounded by $(x/(4y^2))(1/2)(3/8)(9d/32)\le27/2048$.

## 3. Certificate

Run `sh n7/second_c/run.sh` from the project root. The [verifier](verify.cpp) rounds outward to multiples of $2^{-24}$ with signed overflow traps. It propagates $d\le x\le\min(y,c)$ and $tC^2\le1$. It starts with $0\le x,d\le1$, $0\le t\le1/4$, $2\le C\le23/8$ and the following ranges.

| $\lambda$ | $y$ | $c$ | Other constraint |
|---|---|---|---|
| $.402$ | $[12/17,1]$ | $[12/17,1]$ | |
| $.402$ | $[1/4,12/17]$ | $[9/16,1]$ | |
| $.402$ | $[12/17,1]$ | $[9/16,12/17]$ | |
| $11/32$ | $[0,1]$ | $[9/16,1]$ | $x\le1/4$ |

* Use the [monotone update enclosures](../dmove/README.md) on each active branch. Intersect the active ranges with $k\le c$ and $w\le d$. Include zero in the cost if the box also permits copying. A denominator touching zero in $w/d$ or $s/d$ uses the upper endpoint one. Compute $dP_1(iw,d)$ without division. Use (2) with the small-$y$ correction throughout a box with $y\le1/4$, bisecting first if $y$ touches zero and may exceed $1/4$.
* For the fifth cost, $k[1-(k/c)^2]$ decreases in $k$ when $k/c\ge.578$. Thus when this holds throughout a box, use also its upper bound obtained at lower $k$ and upper $c$, multiplying by $D(-u,C)^2/4$. For the weight derivative term $B P_2(-k,c)$ use also $(k/c)^2D(-u,C)^2[2-t(c^2+k^2)]/4$.
* Average the two third-vote bounds and then the two second-vote bounds, maximizing each weighted average at the probability endpoint favoring the larger bound. Accept only if the upper cost is strictly below the lower endpoint in (1). Otherwise bisect a longest edge in $(x,y,c,d,t,C)$ with widths weighted by $(6,7,21,8,20,7)$, including both closed halves.

The first three rectangles take 6,544,122 successful boxes together and the last takes 3,715, maximum depth 44. The [diagnostics](check.py) are independent of the proof. They include 180 rational comparisons, with 12 exact equalities at each of the fifth, sixth and seventh thresholds.
