# Insertion and the fifth ballot

Use units of $M=a_7$, $t=M^2$, and score $(\rho-1/2)/M$. The score is half the expected absolute normalized bias. A live vote of ability $h$ at magnitude $v$ adds $(h-v)_+^2/(4h)$, with value zero for $h=0$. The expected outgoing squared magnitude at squared input $X$ is
$$
 F_h(X)=X+\frac{(h^2-X)_+(1-tX)^2}{(2-tX)^2-t^2h^2X}.
$$
This is convex in $X$ with slope at least $m_h=3/4-th^2/4+t^2h^4/16$ by the [moment lemma](../moment/README.md). At a copying endpoint interpret it as $X$.

## Comparing openings through the strongest voter

For the order $(x,y,1,w,c,d,e)$ the score through three votes is $(1+F_y(x^2/4))/4$. With $a=\min(x,y)$, $b=\max(x,y)$, sorting the opening adds at least $D=3(x^2-y^2)_+/256$ when $2y\ge x$, by the [two-vote inequality](../six_thirdw/gains.md).

Insert $h$ from the last four, sorting $x,y,h$ before $1$. The [insertion lemma](../six_thirdw/gains.md) gives the following lower bound on the score increase through $1$. Put $A=\min(a,h)$ and $Q=\max(a,h)$. The bound is
$$
 D+\frac{m_b}{16}\max\{h^2-(1-m_Q)A^2,m_Qh^2\}.
$$
Use the largest and second largest of the four possible $h$. Follow $1$ by the unused three in descending order, with lower gains from the [suffix lemma](suffix.md).

An additional comparator uses the three largest nonmaximum voters $A<B<H$ followed by $1$ and the decreasing remainder. Here $a\le B,\ b\le H$. Their score increase through $1$ is at least
$$
 D+\frac1{16}\Big[m_H(B^2-a^2+m_B A^2)+(H^2-b^2)(1-ta^2/4)\Big].
$$
Indeed the squared magnitude after $A,B$ has expectation at least $(B^2+m_BA^2)/4$. Apply Jensen to $F_H$ and use its slope from $X=a^2/4$. For $b\le h\le H$,
$$
 \partial_{h^2} F_h(X)=
 \frac{4(1-tX)^3}{[(2-tX)^2-t^2h^2X]^2}
 \ge (1-tX)/4 ,
$$
since the denominator inside the square is at most $4(1-tX)$. Integrating supplies the last term. In intervals clamp the two ordered squared differences below at zero.

## Moving the fourth voter to the front

Apply this test only for $c\ge d\ge e$, $2x\ge w$. Compare $w,x,y,1,c,d,e$ against $x,y,1,w,c,d,e$. Let $Z$ denote magnitude after vote four. In units of $4c$ times score, both orders have value
$$
 c^2+\mathbb E Z^2-\mathbb E L+4c\,\mathbb E G,
 \quad L=\begin{cases}(Z-c)^2&\text{if decided at four},\\(Z-c)_+^2&\text{otherwise}.\end{cases}
$$
Here $G$ denotes the remaining gain from live votes six and seven, in original score units. The identity follows by adding the live fifth gain to $Z/2$.

Use the squared magnitude after $x,y,1$ as a common reference.

* For the new order the [convexity argument for $y,1$](../six_thirdw/convexity.md) adds at least $m_xm_ym_1 w^2/4$ to the reference. Charge an upper bound on $L$ after each fourth confirmation and each fourth dissent. On dissent to magnitude $h$, the cost $(h-c)_+^2$ can be positive when $c<1/2$. Credit a lower bound for $G$.
* In the old order confirmation on vote three forces $w$ to copy because $w\le1/2$. After third dissent to magnitude $z$, the additional moment is at most $(w^2-z^2)_+/4$, since the fraction multiplying the positive part in $F_w$ is at most $1/4$. Credit only the losses on third confirmations, using the squared distance between intervals on unanimity. Charge an upper bound for $G$.
* For $G$ follow both signs of vote five. Given lead $m$ at four, sign $i$ gives $1+im$. Absolute lead three stops. At lead $1$ or $-1$ use respectively $J_-/4$ or $J_+/4$ from the [last-pair formula](suffix.md). Bound these terms at the appropriate endpoints, including zero if already decided. In the old order $m=-2$ cannot occur because third confirmation forces the fourth ballot.

Thus a strictly positive lower bound on the new minus old scaled score certifies improvement. This extension of the [six-vote comparison](../six_thirdw/stopping.md) uses the same moment inequality and accounts for the seventh ballot at every live tie.
