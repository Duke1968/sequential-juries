# One derivative bound for both first–fifth exchanges

Along the [first–fifth path](../exchange/small-z.md) let $z\ge1/2$, $y\ge z/2$. The baseline $F$ includes the value through vote three and the fourth gains after third-vote dissent. With $P,Q,U,M$ as there, it is $P f(U)+Q f(M)$, where
$$
 D=2-tv(1+v),\quad q=(1-v)D/4,\quad k=(1-v)/D,\quad
 G=qk^2,\quad f(v)=(1+v)^2/8+zq/4+G/(4z).
$$
Indeed $k\le1/2\le z$. Put $\mu=\min(1,y/z)$. For $z\ge.59$, both orders of $y,z$ satisfy
$$
 F_X\ge X[.0725-.014t+(.012-.005t)(1-\mu)]. \tag{1}
$$
All decimals are rational. Write $R=2z-1$ and
$$
 c=.48-.09(1-t)R,\qquad d=[.036t-.014(1-t)]R,\qquad
 m=.75-.27t+.025t^2.
$$

## Two slope bounds

We show $f'(v)\ge cv-d$ and $G''(v)\ge m(1-v)$ for $0\le v\le3/4$. For the first, concavity in $z$ reduces to $z=1/2$ and $z=1$. The first is the existing $f'(v)\ge.48v$. At $z=1$ put $u=v-2/5$, $D=2-tv(1+v)$. By $G=(1-v)^3/(4D)$, the quantity $80D^2(f'(v)-cv+d)$ is the average with binomial weights $\binom3i t^i(1-t)^{3-i}$ of
$$
\begin{aligned}
 &2(69+190v-375v^2)/25,\\
 &(1199-2714u+2480u^2+7850u^3+625u^4)/375,\\
 &4(3-5u)(906-1553u+14090u^2+14475u^3+1750u^4)/9375,\\
 &(3-5u)^2(387+720u+39750u^2+41000u^3+9375u^4)/15625.
\end{aligned}
$$
The first is concave and positive at both endpoints. For the second use $u\le.35$ when $u\ge0$ and $2480u^2+7850u^3\ge-660u^2$ otherwise. For the other two use $u^3\ge-.4u^2$.

For the curvature bound use
$$
 \frac{2D^3G''}{1-v}=12+t(2v^2-22v-4)+t^2(7v^2+4v+1).
$$
The expression $4D^3[G''/(1-v)-m]/t$ is the average with binomial weights of degree four of
$$
\begin{aligned}
 &8(125v^2-25v+2)/25,\\
 &(47-462v+1788v^2-450v^3-225v^4)/50,\\
 &(62-514v+1640v^2-767v^3-321v^4+75v^5+25v^6)/50,\\
 &(1-v)(154-958v+2139v^2+180v^3-492v^4-123v^5)/100,\\
 &(1-v)^2(92-404v+606v^2+505v^3+101v^4)/50 .
\end{aligned}
$$
In the second and fourth use $v\le3/4$ to retain at least $1320v^2$ and $1810v^2$ inside the brackets. The resulting quadratics and those in the first and last lines are positive by their discriminants. In the third bracket the coefficient multiplying $v^2$ after grouping higher powers is at least $1170$ for $v\le1/2$ and $880$ above. Use the discriminant and monotonicity from $1/2$, respectively. The case $t=0$ follows directly.

## Averaging

With $a=X/(2y)$ and $i=ty^2$, adding fractions gives
$$
 \frac{U+M}{y}=1+\frac{a^2(1-a^2)i^2}{[2+ia(1-a)][2-ia(1+a)]}
 \le 1+t/10
$$
since the denominator is at least $5/2$. Thus $f'(U)-f'(M)\ge B(U-M)$ with $B$ below, by averaging $f''(v)\ge1/4+3tzv/8+m(1-v)/(4z)$. Apply the argument of I to $f(v)+dv$, using $(PU+QM)_X=X/(4y)$, $PU_X+QM_X\ge0$ and $Q|M_X|(U-M)\le X/16$. This gives
$$
 16F_X/X\ge c(2-i+i^2/4)-4d/y+\min(c,B),\qquad
 B=1/4+\frac{m[1-y(.5+.05t)]}{4z}+3tyz/16 .
$$
If $y\ge z$, increase $z$ to $y$ at fixed $y$. Both alternatives decrease, since their derivatives are bounded above by
$$
 (1-t)[-.18(2-i+i^2/4)+.112/y]+t[-.288/y+3y/16]<0
$$
by $y\ge.59$ and $i\le1$. This reaches the diagonal without changing $\mu$.

For $y\le z$ increase $z$ to one with $\mu$ fixed. The bound decreases. Indeed the terms proportional to $1-t$ in the derivative are nonpositive by
$$
 .18(2-i+i^2/4)\mu z^2\ge.056
$$
since $i\le\mu z^2\in[.174,1]$ and $v(2-v+v^2/4)$ increases there. The remaining terms have upper bound
$$
 t[3\mu z/8-.144/(\mu z^2)-.39\mu^2z(2-i)]\le0
$$
by completing the square.

Set $z=1$, so $y=\mu$. In the positive term $.056(1-t)/y$ use $1/y\ge5/2-25y/16$. The resulting expression lies above the chord between $y=1/2$ and $1$, for each alternative of the minimum. In fact the chord excess divided by $t(1-y)(y-1/2)$ is
$$
 c\left[1-\frac t4(y^2+3y/2+7/4)\right]+.288/y>0
$$
by $c\le.48$. At the two endpoints, subtracting 16 times the bracket in (1), the respective differences with $B$ and $c$ are
$$
 \begin{array}{c|cc}
 y&B&c\\ \hline
 1/2&(348+22t-321t^2+40t^3)/32000&
 (328+1672t-525t^2+45t^3)/32000\\
 1&(260-610t+224t^2+355t^3)/16000&
 (1-t)(25-12t-9t^2)/400
 \end{array}
$$
All are nonnegative. In the lower left use $t^3\ge3t/4-1/4$ and complete the square. This proves (1).


## Fourth gain after split and confirmation

The fourth gain missing from $F$ is $C=Qp(z-r)_+^2/(4z)$, with $p=P(M,1)$, $r=K(M,1)$. For $r<z$, differentiation using $pr=(1+M)^2/4$ gives
$$
 -4C_X/z=(1-r/z)\left[P_X p(1-r/z)+Q|M_X|\{p_M(1+r/z)-(1+M)/z\}\right].
$$
