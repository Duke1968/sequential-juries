# Split costs when the last ability is at most half the fourth

Use the [joint gain notation](../exchange/joint.md) with $z\ge.59$, $b=y/z\in[1/2,1]$, $z/4\le X,W\le y$ and $A=W/z\le1/2$. Assume $(X+W)/z\ge S$, where
$$
\begin{array}{c|ccc}
 t&S&u&\text{extra hypothesis}\\ \hline
 [0,1/4]&.48(2-b)&.046&X/z\ge1.3-1.6b\text{ if } b\le5/8\\
 [1/4,1]&.86&.097& \text{none}
\end{array}
$$
Either set of hypotheses suffices at the common endpoint. Assume $v=0$ or that the ratio $r$ on confirmation is at most one. We show that the cost, minus the derivative of all gains outside $F$ divided by $W$, is less than the [baseline bound](marginal.md)
$$
 T=.0725-.014t+(.012-.005t)(1-b).
$$
The fifth gain after agreement vanishes since its final threshold is at least $z/2$. Only the two split histories remain.

## Parameters

Write $B=1/A$, $a=X/(2y)$, and
$$
 d=b(1-a)/2,\quad C=2b-S+1/4,\quad j=(b^2-u)/8,\quad J=1/4+jt .
$$
Then $bq\le d$, $bqB\le C$, $bzP'\le J$. For the second bound use $B\le4$ in $dB\le(b/2-S/4)B+1/4$. For the third use $bzP'=[2+ty^2(1-3a^2)]/8$ with $X/z\ge.25$ or $.36$, respectively. We have $d\le d_0$ with the following choices. The last column will be used in the quadratic comparison.
$$
\begin{array}{c|c|cc}
 t&b&d_0&\lambda\\ \hline
 [0,1/4]&[1/2,5/8]&.9b-.325&.020\\
 [0,1/4]&[5/8,1]&b/2-.0625&0\\
 [1/4,1]&[1/2,1]&b/2-.09&.027
\end{array}
$$
Since $z/8\le zd\le M\le y/2$, the ratios satisfy
$$
 0\le s\le3/4,\qquad 0\le v\le7/15,\qquad
 s\ge v+(1-t/2)d\quad(v>0).
$$
Indeed $1/4\le K(-M,1)\le1/2$, $K(M,1)\ge1/(2-M)$, and $K(M,1)-K(-M,1)\ge(1-t/2)M$ by the difference identity used in the joint gain calculation.

For confirmation ($v>0$) and dissent respectively the common factors there satisfy
$$
 \alpha^2\beta\le1-t(.184+.16v/(1-v)),\qquad
 \alpha^2\beta\le1-t(.29+.08s/(1-s)).
$$
Indeed the lower bounds for $(1-\alpha^2\beta)/t$ in that calculation are
$$
 .234375-M/2+5M^2/4+L(1+M)^2/8,\qquad
 1/4+M/2+11M^2/16+L(1-M)^2/8
$$
with $L=v/(1-v)$ or $s/(1-s)$. By affinity use $L=0,7/8$ or $L=0,3$ respectively. Complete the square in $M$, using $M\ge.59/8$ for dissent at $L=0$.

## Two quadratic bounds

Multiply the costs by $b$. The [confirmation comparison](confirm.md) and (2) of the joint calculation bound the first by
$$
 K=H[(1-.184t)v-(1-.024t)v^2],\qquad
 H=\max_{0\le r\le1}\frac{C(1-r^2)+J(1+r)^2}{8}
 =\begin{cases}J/2&C\le2J,\\ C^2/[8(C-J)]&C>2J.\end{cases}
$$
For dissent put $h=1-.29t$, $c=1-.21t$, $P_0=.181/8$, $Q_0=.225/8$. By (3) of the joint calculation with $J/b$ in place of its derivative bound, the cost times $b$ is at most
$$
 D(s)=.09625d(h-cs)+Jh(P_0-Q_0s)+\frac{d_0h}{64}(1-4s/3)^2 .
$$
In fact $l=Bs/2\ge s$. The cost vanishes if $l>1$. Otherwise use $l(1-l^2)\le.385$ and
$$
\begin{aligned}
 s(1-s)^3&\le.181-.225s,\\
 1-3l+ts(3-2s)(1+l)/2&\le1-23s/16,\\
 (1-s)^2(1-23s/16)_+&\le(1-4s/3)^2 .
\end{aligned}
$$
For the first use the tangent at $.4$ up to $1/2$ and convexity above. For the second set $l=s$, $t=1$ and use $s/2-s^2\le1/16$. For the third remove the positive part, subtract the left side from the right and divide by $s$. The resulting quadratic has negative discriminant. The bound on $k'$ in (3) still holds since $|M'|\le1/4$ and $K_1'(-M,1)\le1/2$ in the first argument.

When $v=0$, $D(s)/b\le D(0)/b<.063h<T$ by $d_0/b\le.4375$, $J/b\le.5625$. Otherwise $D$ decreases up to $3/4$, so set $s_0=v+(1-t/2)d$ and prove
$$
 R=bT-K-D(s_0)-\lambda(d_0-d)>0. \tag{1}
$$

## Chords in $t$ and $b$

Let $t_0,t_1$ be the endpoints of the applicable row and put
$$
 E=.048j+.0011d_0+.017d_0^2,\qquad e=E(t_1-t_0)^2/4.
$$
With $b,v,d$ fixed, $R$ lies above its chord in $t$ minus $e$. To verify this, first replace $H$ by its chord since it is convex and the multiplying factor is nonnegative. Its chord slope is at most $j/2$ by the maximum formula. The resulting $K$ exceeds its own chord by at most
$$
 .0405j(t-t_0)(t_1-t)
$$
since $.184v-.024v^2\le.081$. For $D(s_0)$ divide the excess over its chord by $(t-t_0)(t_1-t)$. A cubic with coefficients $a_2,a_3$ at degrees two and three contributes $-a_2-(t+t_0+t_1)a_3$. In order, the three terms contribute at most
$$
\begin{aligned}
 &.09625\cdot .105d^2,\\
 &.29jP_0+.0725 Q_0d/2,\\
 &\frac{d_0}{64}\cdot .58\cdot 2d/3.
\end{aligned}
$$
For the second and third use $1-.29(t+t_0+t_1)\ge0$ to discard the terms in $jQ_0d/2$ and $(2d/3)^2$, respectively. Their sum together with $.0405j$ is at most $E$.

It therefore suffices to show $R-e>0$ at both endpoints in $t$. At either endpoint this expression is concave in $b$ for fixed $v,d$. Indeed $H$ is convex by its maximum formula, $d_0$ is affine, and $e$ is convex. The quadratic coefficient in $bT-Jh(P_0-Q_0s_0)$ is negative by $s_0\le7/15+.4375<1$ even at the substituted endpoints. Thus only the endpoints in $b$ remain. No restriction on $v,d$ is needed for these last comparisons.

## Completing the square

For direct arithmetic write $m=1-t/2$, $G=d_0h/64$, $Z=JhQ_0+8G/3$. The coefficients of $R=A_1v^2+B_1vd+D_1d^2+Lv+Nd+Y$ are
$$
\begin{aligned}
 A_1&=H(1-.024t)-16G/9,& B_1&=.09625c-32mG/9,\\
 D_1&=.09625cm-16m^2G/9,& L&=Z-H(1-.184t),\\
 N&=mZ+\lambda-.09625h,& Y&=bT-\lambda d_0-JhP_0-G.
\end{aligned}
$$
Here $A_1>0$ since $H\ge J/2\ge1/8$. Put $\Delta=4A_1D_1-B_1^2$. Substitution gives the following strict lower bounds, each valid at both indicated $t$ endpoints. The last column bounds the minimum of $R-e$ on the entire plane.
$$
\begin{array}{ccr|cc}
 \{t_0,t_1\}&b&\lambda&\Delta&
 Y-e-(D_1L^2-B_1LN+A_1N^2)/\Delta\\ \hline
 \{0,.25\}&.5&.020&.031&.0009\\
 \{0,.25\}&.625&.020&.037&.0016\\
 \{0,.25\}&.625&0&.037&.0018\\
 \{0,.25\}&1&0&.066&.0005\\
 \{.25,1\}&.5&.027&.013&.0001\\
 \{.25,1\}&1&.027&.027&.0020
\end{array}
$$
This proves (1) and the required cost bound.
