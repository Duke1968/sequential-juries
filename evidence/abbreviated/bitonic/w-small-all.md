# Second–fourth exchange for fifth abilities below half the third-ranked ability

**Lemma.** For arbitrary physical scale, if $p\le r/2$ then ADO or DADO strictly improves on 12430.

Use the [small-scale proof](halfw.md) for $t\le1/4$ and R and X for $Y\le1/2$. Apply the [triangle](reserve.md) and [large-scale reserve](wider-reserve.md) so that $q\ge.35Y$ and $2q+r\ge1.5Y$. On the [straight exchange path](inactive.md), $W=w/z\le.5$ everywhere. The copying case and [the fourth derivative estimate](four-all.md) leave only $z>K(M,1)$ and positive combined conditional split fifth derivative. The agreement fifth gain is zero, and the split fifth weight changes are nonpositive.

Use $I_+,I_-,m,S,V,p,H$ from [the split fifth bounds](w-small-gains.md), where $p=\min(V,1)$ is now a local variable. Write $D$ for the expression on the right of (1) there, $T_4$ for the split fourth derivative and $R(m)=9m^3(2+m)/16$. As in (4) of the fourth derivative estimate, it suffices to prove
$$
 L=(1-\delta)(T_4+I_++I_-)+1.25\delta <3+E(a,t) .
$$
Since $E(a,t)$ increases in $a$, $E(a,t)\ge E(.175,t)>.043+.24t$.

## Reducing the two magnitudes to one variable

Use $d=V+S$, $m=V-S$. Then
$$
 1/4\le S\le15/16,\quad 2/3<V\le9/8,\quad m\ge1/8 .
$$
Indeed $m\le d/2$, $m\ge b/4$, $d\le2$, and $V\le9/8$ since $K(M,1)<z$ implies $d+M/z<2+tM(1-M)$. The lower bound on $V$ follows from the split fifth lemma. Put
$$
 G(V)=-1+8V-3V^2-4V^3,\qquad
 f(V,S)=(1-t/4)m(1+dm)-R(m)/d .
$$
Use (2) of the fourth derivative estimate, adding $3t(1.25-4d+d^3)_+/8$ when $d>1.8$ for the omitted weight term. Indeed $4-cd\le0$ there and $\delta\le3t/8$. Expanding gives
$$
 L\le 1.25+G(V)-(1+4S)(S-.5)^2+tf(V,S)+D+
       3t(1.25-4d+d^3)_+/8 . \tag{1}
$$

For $V>1$ the right side decreases at fixed $S$. In fact $G'\le-10$, $(tf)_V\le.75(1+2dm+m^2)<4$ by $d\le2,m\le.875$, and the last term costs at most $3$ in derivative. The confirming part in $D$ is constant and the dissenting derivative is at most $.3(7/8)5$ since $S+.3tm\le1$. Hence we may set $V=1$ there.

Now $2/3<V\le1$, so $H=1-V$. We show that all terms on the right of (1), other than $1.25+G(V)$ and the confirming expression in $D$, are at most
$$
 t f(V,.5)+t^2(1.44-.47t)^2/7. \tag{2}
$$

* If $S\ge.5$, then $-f_S\ge.75$. Indeed $m\le.5$, $d\ge1+m$, and
$$
 -f_S=(1-t/4)(1+2dm-m^2)-R'(m)/d-R(m)/d^2 .
$$
Here $R'/d\le1.5m$ and $R/d^2\le.5m^2$ by $m/(1+m)\le1/3$. Write $x=S-.5$ and $k=S+.3t(1-S)$. It suffices that
$$
 \tfrac78 k^2(3k-2)_++\tfrac38t[1.25-4(1+S)+(1+S)^3]_+
 \le(3+4x)x^2+.75tx.
$$
By convexity check $t=0,1$. At $0$ the relevant difference is $1.375x^3+.8125x^2-.21875x+.109375>0$ when the first term is active. At $1$, when that term is active but the second is zero, the cubic has positive coefficients. When the second is active both are active and the difference is at least $.534-1.018x-.339x^2>0$ by $x\le7/16$. This proves the stronger bound $t f(V,.5)$.
* If $S\le.5$, both the dissenting fifth term in $D$ and the final positive part of (1) vanish. Write $x=.5-S$, $m_0=V-.5\in[1/6,.5]$. The function $f$ as a function of $x$ has second derivative at most $.5$, since
$$
 f_{xx}=2(1-t/4)(d-2m)-R''(m)/d-2R'(m)/d^2-2R(m)/d^3
 \le 2(1-m_0)-6.75m_0-\frac{9m_0^2(6+4m_0)}{8(1+m_0)^2}<.5 .
$$
The derivative at zero satisfies
$$
 (1-t/4)(1+m_0)^2-R'(m_0)/(1+m_0)-R(m_0)/(1+m_0)^2\le1.44-.47t.
$$
For this affine claim check $t=0,1$. Multiply the slack by $(1+m_0)^2$ and expand around $.435,.29$ respectively. With $h$ the displacement, the first quartic is bounded below by $.019-.007|h|+h^2(4.46-5.91|h|)$ and the second by $.005-.003|h|+h^2(4.14-6.15|h|)$. Both are positive. Since $1+4S\ge2$, completing the square in $t(1.44-.47t)x-7x^2/4$ proves (2).

## One quartic

Put $E=1-.266t$ and retain $H=1-V$, $m_0=.5-H$. Since $R(m_0)/(1+m_0)\ge15m_0^3/16$, the resulting bound on $L$ is
$$
 \begin{aligned}
 1.25+G(V)&+V(1-H/E)[(1.25+.30t)(E-3H)-H(E-H)/4]\\
 &+t[(1-t/4)m_0(1+m_0+m_0^2)-15m_0^3/16]+t^2(1.44-.47t)^2/7 .
 \end{aligned}
$$
Subtract it from $3.043+.24t$ and multiply by $E$. Write $x=H-.25$, $u=1-t\in[0,.75]$. The resulting quartic in $x$ is bounded below by
$$
 .024-.326|x|+x^2(2.51-1.95|x|-.25x^2)>0
$$
by $|x|\le.25$ and completion of squares. To check the coefficients, the constant is at least
$$
 .0509-.088u+u^2(.0914+.0136u-.0411u^2-.0084u^3)
 \ge.0509-.088u+.074u^2 .
$$
The linear coefficient is a concave cubic in $u$, with endpoint values above $-.326$ and tangent at zero bounded by $.056+.052u$. The quadratic coefficient has nonnegative coefficients in $u$ and constant above $2.51$. The cubic coefficient decreases from below $1.95$ to a positive value, and the quartic coefficient is $-.25$. This proves the local derivative inequality and integration completes the exchange.
