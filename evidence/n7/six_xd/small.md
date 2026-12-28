# A quadratic comparison for two weak endpoints

Work in [normalized units](README.md) with score twice expected magnitude. Consider $x<d\le y<z<1$, $d<c<z$, and the original $(x,y,z,1,c,d)$. Compare it with $(d,y,z,1,c,x)$. Assume the last voter in the original is informative. Write $\Delta=d-x$.

For opener $a\in[x,d]$ set
$$
 V_\pm(a)=K(K(K(\pm a/2,y),z),1).
$$
Denote the path probabilities by $P_\pm(a)$, the products of the three corresponding $P$ factors. On the plus path the first four agree. On the minus path the opener faces three opposing votes. Suppose
$$
 K(K(-K(-d/2,y),z),1)+2d\le c. \tag{1}
$$
All other fourth-ballot magnitudes are at most the first term in (1). Dissent by the strongest yields at most $1/2$. If the strongest confirms after dissent at $z$, the largest intervening bias comes from the smallest magnitude at ballot two. Thus all other paths leave a final voter of ability at most $d$ unable to gain. Confirmation at $c$ leaves magnitude at least $c/2$, dissent leaves at least half the gap.

Consequently $V_-(x)<c$ and $c-V_-(x)<2d$. Indeed a gain at $d$ needs dissent at $c$ following the minus path. Since $V_-$ decreases, it stays below $c$.

## Through five

Let $J(a)$ be the expected squared magnitude through four. Before adding the sixth ballot, the score is
$$
 c+\frac{J(a)-P_+(a)(V_+(a)-c)^2}{c}.
$$
On the plus path there is no fifth ballot, so the square is deducted in full. All other paths admit the fifth ballot actively. By the [moment lemma](moment.md),
$$
 J(d)-J(x)\ge m_y m_z m_1(d^2-x^2)/4,\qquad
 m_h=(12-4th^2+t^2h^4)/16 .
$$

Suppose $|V_\pm'|\le H\le1$, $|P_\pm'|\le A$ and $P_\pm\le Q_\pm$. We have $|V_+(x)-c|\le2d$, using $V_+(x)-V_-(x)\le2Hx$ with the same derivative bound extended to $[0,d]$. Also
$$
 V_+(d)+V_+(x)-2c\le H(d+3x)\le 2H(d+x).
$$
First difference the masses at the old square, then the squares at the new mass. The deduction can thus increase by at most $(4Ad+2Q_+H^2)(d^2-x^2)$.

## The final gain

Put $b_a=K(-V_-(a),c)$ and $p_a=P(-V_-(a),c)$. Both increase with $a$, $p_a\le b_a/c$, and $0\le b_a'\le H/(2-2tc^2)$. The only possible last gain is $P_-(a)p_a g(h,b_a)$, where $h$ is the final ability and $g(h,b)=(h-b)_+^2/h$.

Bound its loss in three parts, multiplied by $c/(d^2-x^2)$.

1. Change $P_-$ first. The cost is at most $4Ad/27$ since $b g(d,b)\le4d^2/27$.
2. At fixed $b_x$, reduce the last ability from $d$ to $x$. Since $b\,\partial_h g(h,b)\le 2h/(3\sqrt3)$, integration costs at most $Q_-/(3\sqrt3)$.
3. Increase $b_x$ to $b_d$, ignoring the beneficial increase in $p_a$. Use $2b_x(1-b_x/x)_+\le x/2$ and $x/(x+d)\le1/2$. This costs at most $Q_-H/[4(2-2tc^2)]$.

## Explicit sufficient test

Write $u=K(d/2,y),\ v=K(u,z)$ and $q=P(d/2,y),\ p=P(u,z),\ r=P(v,1)$. Use
$$
 E=\frac{1}{2[2-t(d/2)(y+d/2)]},\quad
 G=E[1+tz(2u-z)_+]/2,\quad H=G[1+t(2v-1)_+]/2.
$$
The derivative $K_v(v,h)=[1-tK(v,h)(h-2v)]/D(v,h)$ gives these upper bounds successively for the three absolute derivatives on $[0,d]$. Only the first input can be negative, and $d\le y$. The probability derivative is bounded by $(2+th^2)/(4h)$. Thus $Q_+=qpr,\ Q_-=pr/2$ and
$$
 A=pr\frac{2+ty^2}{8y}+Eqr\frac{2+tz^2}{4z}+Gqp\frac{2+t}{4}
$$
suffice. Accept if (1), $H\le1$ and
$$
 \frac{m_y m_z m_1}{4}>
 4Ad+2Q_+H^2+\frac{4Ad}{27}
 +Q_-\left(\frac{193}{1000}+\frac H{4(2-2tc^2)}\right).
$$
Here $193/1000>1/(3\sqrt3)$. This strict comparison needs no positive lower bound on either endpoint ability or their separation. It is used only for $d\le1/4$, $t\le3/4$ and $y\ge1/8$.
