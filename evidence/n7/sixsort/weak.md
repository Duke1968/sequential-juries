# When the small third voter copies after agreement

Take $13/20\le x<y$, $z<13/20$ and $z\le K(x/2,y)$, with the conventions of the [sorting theorem](README.md). We prove directly that $z,x,y$ strictly improves on $x,y,z$. No coefficient signs beyond the [tail estimates](tails.md) are required.

## Cost of adding the small voter after the others

Write $v=x/2$, $r=K(v,y)$, $s=K(-v,y)$, $P=P(v,y)$, $Q=1-P$ and $F_i(u)=u^2+H_i(u)$. Use as a common baseline
$$
 W(v)=P F_0(r)+Q F_2(s).
$$
After agreement $z$ copies. After a split the excess above this baseline is $Q(T_z F_2(s)-F_2(s))$. This vanishes if $z\le s$.

Otherwise $K(-s,z)\le s$. To see this, $z\le r\le(y+v)/2\le3(y-v)/2$ since $2v\le y$. Thus $z\le 3s-(3/2)tsv(y+v)$. As $s\le y/2$, $z\le3y/4$, $v\ge.325y$, we have $s(s+z)\le5y^2/8<3v(y+v)/2$. Hence $z\le3s-ts^2(s+z)$ as needed. By the [moment increment](../moment/README.md), the second-moment gain is at most $(z^2-s^2)/4$. The slope bounds on $H_2$ allow a gain only on confirmation, of at most $.27 P(s,z)(K(s,z)-s)\le.27(z^2-s^2)/(4z)$ in expectation.

Put $q=v/y$, $w=(y-v)/(2z)$. Since $Q\le(1-q)/2$, $s\ge wz$ and $qy\ge.325$, the total excess divided by $z^2$ is at most
$$
 (1-w^2)[1-q+(108/65)qw]/8<.091.
$$
Indeed $q\in[(1-w)/(1+w),1/2]$ by $z\le(y+v)/2$. For $w\ge65/108$ set $q=1/2$ and use decrease in $w$. Otherwise set $q=(1-w)/(1+w)$, giving $w(1-w)[2+(108/65)(1-w)]/8$. Writing $b=1-2w$, this equals $(1-b^2)(A+Bb)/32$ with $B=54/65$, $A=2+B$. It is bounded by $(A+B^2/(4A))/32<.091$ by completing a square for $b\ge0$ and using $A/32$ otherwise.

## Benefit of adding the small voter first

Let $V$ be the magnitude after $z,x$. Its possible values are $R=K(z/2,x)$ and $S=K(-z/2,x)$, both below $x<y$ and at most $3/4$. The new objective is at least $\mathbb E W(V)$. We justify this claim below. First we prove
$$
 W'(v)\ge1.09v,\qquad W''(w)\ge1.09\quad(0<w<y,\ w\le3/4).
$$
For $W'(v)$ the moment term gives at least $11v/8$ by the [moment slope bound](../moment/README.md). The only possible losses are $P' H_2(s)+Q |s'|H_2'(s)$, bounded above by
$$
 (25/384+.27/4)(1-v/y)
$$
using $P'\le(2+t)/(4y)$, $s\le(y-v)/(2-2t)$, $(2+t)(1-2t)\le2-2t$ and the [tail bounds](tails.md). Use $v\ge.325$ and $v/y\ge.325$.

For curvature, $F_0,F_2$ are convex with second derivatives at least one on the relevant range. For $F_2$ use the [support formula](../sixstrong/README.md) on the unstopped value after $C$ with continuation $T_c T_d f_0$, $f_0(u)=|u|/2$. On confirmation the continuation is $u/2$. On dissent its tangent slope and intercept are nonnegative by convexity and equality to $u/2$ above $c$. The factor $4C$ converting to $F_2$ gives the stated lower bound. For $F_0$ apply the same support calculation to the dissent contribution $4C P(-w,C)B(K(-w,C))$ of the 3–0 continuation in that reference. At magnitude $j=K(-w,C)\ge9/16$, $B(j)=j$ for $j\ge c$, and otherwise
$$
 B(j)=P(j,c)[K(j,c)+g(d,K(j,c))].
$$
Its tangent intercept is nonnegative and its slope is at least $[(1+j/c)/2]^2>1/2$ for $j<c$. For $j\ge c$ the slope is one by copying. Indeed use the slope of $u+g(d,u)$ at $K(j,c)\ge j$, its nonnegative tangent intercept and $(P(j,c)K(j,c))'=(1+j/c)/2$. The support calculation is unchanged by normalization except that $3v$ in the intercept term becomes $3tv$.

At a variable input $w$ write $r,s,P,Q$ as above with $w$ in place of $v$. Use tangents $\alpha u+\gamma,\beta u+\delta$ to $F_0,F_2$ at $r,s$. We have $\alpha\ge2r$, $\beta\ge2s$, $\gamma\le0$ and $\delta\ge-s^2-.27s$. Differentiating the two terms of $W$ gives
$$
 W''\ge\frac{\alpha+\beta+3tw(\delta-\gamma)}{2y}
      +P(r')^2+Q(s')^2
 \ge1-.77/16+(3/8)^2>1.09 .
$$
Indeed $r+s\ge y$, $ws\le2w(y-w)/3\le y^2/6$, $s\le1/2$, and both posterior derivatives have absolute value at least $3/8$ by direct differentiation. Nonnegative derivative jumps follow from the same support formula. Use right slopes at any switches in the estimate at $v$.

Since $\mathbb E V\ge v$, the supporting quadratic at $v$ now gives
$$
 \mathbb E W(V)-W(v)\ge(1.09/2)(\mathbb E V^2-v^2)
 \ge (1.09/2)(11/16)z^2/4>.091z^2
$$
by the moment slope lower bound through voter $x$. This suffices.

## Comparing the new value to the baseline

The branches where the new value differs from $\mathbb E W(V)$ are agreement then dissent, of mass $q_D$ and magnitude $u_D=K(-R,y)$, and split then confirmation, of mass $q_B$ and magnitude $u_B=K(S,y)$. On the first the loss is $H_2-H_1$ at $u_D$. On the second the gain is $H_2-H_0$ at $u_B$.

First $q_D/q_B<1.8$. With $j=z/(2x)\le1/2$ the ratio is at most
$$
 \frac{1+j}{1-j}\frac{33}{29}\frac{1-R/y}{1+S/y}.
$$
Use $R\ge x(1+j)16/33$, $S\ge x/4$ and $x/y\ge.65$, splitting at $j=.4$.

If the loss is positive, $k_D=K(-u_D,C)<c$ and $d>K(k_D,c)$. Also $u_D\le K(-.325,1)<.36$ since $R\ge x/2$. Write $\delta_i=1-k_i/c$ and $D_i=2-tu_i(C+u_i)$ for $i=D,B$. Then $0<\delta_D<.18$, $\delta_D\le\delta_B\le3/8$, since $u_B\le3/4$ and $u_B>u_D$. In units of $c$, the confirmation after $k_D$ leaves at least $1-5\delta_D/8$ and the dissent after $k_B$ leaves at most $2\delta_B/3$. The ratio of last-observation gains is smallest at $d=c$, by the positive-part square formula. The dissent probability after $k_B$ is at least $3\delta_B/8$. Therefore
$$
 \frac{(H_2-H_0)(u_B)}{(H_2-H_1)(u_D)}
 \ge \frac{(C-u_B)D_B}{(C-u_D)D_D}\,
 \frac{3\delta_B(1-2\delta_B/3)^2}{8(5\delta_D/8)^2}>1.8 .
$$
Indeed the first factor is at least $(5/8)(95/128)$ by $u_B/C\le3/8$ and $tC^2<1$. Lower $\delta_B$ to $\delta_D$ by monotonicity, then raise $\delta_D$ to $.18$. This proves the required expectation comparison.
