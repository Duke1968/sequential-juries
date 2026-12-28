# The exchange cost with confirmation and no fifth gain

Consider the first–fifth exchange in 02431 with $x<w\le y\le z\le1$, $z\ge.59$, $b=y/z\ge1/2$. At an intermediate point $X,W$ write $a=X/z$, $c=W/z$. As in the [combined cost argument](../exchange/joint.md), put
$$
 M=K(-X/2,y),\quad k=K(M,1),\quad v=1-k/z,\quad
 \beta=1-tk(z+k)/2,\quad r=v/(2c\beta).
$$
Assume $v>0$ and $r>1$. Then neither split history yields any fifth gain since $v/[1-tz^2(1-v)(2-v)/2]$ is increasing in $v$. Nor can the agreement history do so since $2\beta\ge v(3-v)$ implies $c<1/(3-v)<1/2$. Thus only the fourth gain after confirmation is excluded from the [partial derivative](marginal.md).

Let $C$ be minus its derivative in $X$ divided by $z$. We show $bC<.0088$. For $t\le1/4$ outside the [direct ADO cases](outer.md) we prove $bC<.006$.

In particular, for $a+c\ge.86$,
$$
 C\le.012a+.0465c.
$$
Indeed the right side is minimized at $a=\min(b,.86)$, $c=.86-a$ if the other constraints are dropped. Multiply by $b$ and check $b=1/2,.86,1$ by concavity on the two pieces. For $t\le1/4$ outside the direct cases, $a+c\ge.48(2-b)$ and $b>24/37$ as shown below, so $C\le .015(a+c)$ by $.015\cdot.48 b(2-b)>.006$.

## The fourth-gain formula

Write
$$
 u=X/(2y),\quad j=ty^2,\quad m=M/z=b(1-u)/(2-ju(1+u)),\quad d=1/z .
$$
Then $0\le u\le1/2$, $1/8\le b/4\le m\le b/2$. Use the opening probabilities $P,Q$ and put $p=P(M,1)$. Differentiating the fourth gain $Qp z v^2/4$ as in the [four-vote calculation](marginal.md) gives
$$
 4b C=v[I(p/z)v-b Z L],\qquad
 L=d+m-p_M(1+k/z),
$$
$$
 I=yP'=[2+j(1-3u^2)]/8,\qquad
 b Z=bQ|M'|=m[2-j(1+2u-u^2)]/8 .
$$
These last two identities follow by differentiating $P$ and $QM=y(1-u)^2/4$.

Fix $m,I,bZ$ and set $T=1$ or $T=1/4$ with $t\le T$. In $v$, $(p/z)v$ and $L$ alone, increase $t$ to $T$ and then decrease $d$ to one. This gives an upper bound on $C$ whenever $C>0$.

* The quantity $n=k/z=(d+m)/(2+tM(1-M))$ decreases in these changes since $M=m/d\le1/2$. Hence $v$ increases. Also $4(p/z)v=(d+m)[2+tM(1-M)-d-m]$ increases since $2(d+m)\ge2+tM(1-M)$.
* The function $L$ decreases. At fixed $d$, the logarithmic derivative of $p_M$ in $t$ is at least $1/9$, whereas that of $1+n$ has magnitude at most $1/16$ by $n\le1$. At fixed $T$, $\partial_d n\le1/2+3T/16$ by differentiation. This suffices at $T=1/4$, since $\partial_d p_M=3T m^2/(2d^3)\le3/32$ and $p_M\le9/16$. At $T=1$ use $n=d^2/(2d-m)\le2d/3$ and $\partial_d n\le1/2$, yielding
$$
 \partial_d L\ge1-5m^2/(2d^2)-3(1-m^2/d^2)/8>0.
$$

## The smaller scale

Take $T=1/4$. Then $n\ge(1+1/8)/(2+1/16)=6/11$ even before the changes. Thus $c<v/(2\beta)\le(5/11)/[2-(6/11)(17/11)/4]<.255$. If $b\le24/37$ outside the direct cases, the whole path has $c\ge x/z>1.3-1.6b>.26$, impossible.

We have $m>6/37$. Since $j\le b^2/4$ and $b\le2m/(1-u)$,
$$
 I\le[2+3m^2/2]/8,\qquad bZ\ge25m/128,
$$
using $1-3u^2\le3(1-u)^2/2$. After the changes,
$$
 v=\frac{(1-m)(1+m/4)}{2+m(1-m)/4}<.43,\qquad
 4p v=(1-m^2)(1+m/4),\qquad
 L\ge(5+23m+9m^2)/32
$$
by $n\le(1+m)/2$. Consequently
$$
 4b C\le v\left[\frac{(2-m^2/2)(1+m/4)}{32}
 -\frac{25m(5+23m+9m^2)}{4096}\right].
$$
The bracket decreases for $m\ge6/37$ and its value there times $.43$ is below $.024$.

## All scales

Take $T=1$. After the changes $n=1/(2-m)$ and $4(2-m)L=(1+m)(8m-3m^2-1)$. Hence
$$
\begin{aligned}
 A&=(1-m^2)(2-m),\quad B=m(8m-3m^2-1),\quad J=(1-m^2)/(2-m)^2,\\
 F&=2(A-B),\qquad H=(1-3u^2)A+(1+2u-u^2)B,\\
 128 bC&\le J(F+jH).
\end{aligned}
$$
Here $H>0$ since $A\ge9/8$, $B\ge-3/128$ by $m\ge1/8$ and $m\le1/2$. Also
$$
 j\le\frac{4m^2}{D},\qquad D=(1-u)^2+3m^2u(1+u).
$$
Indeed $j(1-u)^2\le b^2(1-u)^2=m^2(2-ju(1+u))^2$ and $(2-h)^2\le4-3h$ for $0\le h\le1$.

It suffices to show positivity of
$$
 \frac{625}4 (1-m^2)\{(128\cdot.0088/J-F)D-4m^2 H\}
 =A_2(u-1/3)^2+A_1(u-1/3)+A_0.
$$
Setting $l=4m-1\in[-1/2,1]$, multiplication gives
$$
\begin{aligned}
 8192 A_2={}&2684017+5083321l+2702449l^2-322127l^3\\
 &-56229l^4-88125l^5-8125l^6+1875l^7,\\
 12288 A_1={}&-123716-16829l-312194l^2+1121245l^3\\
 &+132240l^4-121875l^5-6250l^6+1875l^7,\\
 36864 A_0={}&389909+452267l+539273l^2-931129l^3\\
 &-16833l^4+110625l^5+11875l^6-1875l^7.
\end{aligned}
$$
These satisfy $A_2\ge200(1+l)^2$, $|A_1|\le70(1+l)$, $A_0\ge7$.

* Bound the powers in $A_2$ above degree two by their absolute coefficients times $l^2$. This leaves at least $327+620.53l+271l^2$ for $l\le0$, and $327+620l+271l^2$ for $l\ge0$.
* For $l\le0$, absolute values in $A_1$ sum to below 30 using $|l|\le1/2$. For $l\ge0$, dropping positive or negative powers as needed gives $-48<A_1\le-10+77l^2$.
* For $l\le0$, $A_0\ge10.5+12.27l+13l^2>7$ by bounding the losses from degrees four and five. For $l\ge0$, grouping powers from degree two on gives $A_0\ge10+12l-12l^2$.

The quadratic is positive since $70^2<4\cdot200\cdot7$. This proves the all-scale bound.
