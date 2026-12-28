# Two strong voters immediately after the strongest

**Theorem.** Let $M$ be the strongest ability, divide all abilities by $M$ and use the [six-vote score](../single/README.md) with quota four. If $z,w\ge3/4$, at least one of
$$
 (x,z,1,w,c,d),\qquad (x,1,z,w,d,c)
$$
strictly improves $(x,1,z,w,c,d)$. The first suffices when $c\ge d$. This computer-assisted comparison allows arbitrary positive $x,c,d<1$.

## Analytical reduction through four

Use [notation](../six_front/README.md#1-opening-secants) $K,P,D$, $t=M^2$ and the expected normalized posterior magnitude. A dot denotes new minus old divided by $\delta=1-z$, for the first exchange. At $a=x/2$, write
$$
 u_i=K(ia,1),\ v_i=K(ia,z),\ p_i=P(ia,1),\ q_i=P(ia,z),\quad i=\pm1.
$$
For squared input $X\le h^2$ the [moment function](../moment/README.md) is convex.
$$
 B_h(X)=(2-tX)^2-t^2h^2X,\qquad
 H_h(X)=X+(h^2-X)(1-tX)^2/B_h(X).
$$
Then $(H_1-H_z)(X)=(1-z^2)L(X)$ with
$L(X)=4(1-tX)^3/(B_1(X)B_z(X))$.
Ballots two and three are active, including limiting equalities. Put
$$
 s_i=H_z'(u_i^2),\quad F_i=(u_i^2-v_i^2)/\delta,\quad
 G=\dot p_+(u_+^2-u_-^2),\quad E=\sum_i q_iL(v_i^2).
$$
For the expected squared magnitude $J$ after three votes, convexity gives
$$
\begin{aligned}
 \dot J&\ge (1+z)E-\sum_i q_i s_i F_i+s_- G\\
 &=(1+z)[E-s_+L(a^2)]+(s_+-s_-)(q_-F_--G).
\end{aligned}
$$
Indeed $v_i\le u_i$, $\dot p_+\ge0$ and $\sum_i q_i F_i-G=(1+z)L(a^2)$ by the second ballot.

The fourth expected magnitude equals
$$
 \frac{w^2+J-\mathbb E[(r-w)_+^2]}{2w},
$$
where $r$ is magnitude after three. Only the unanimous path can require the subtraction. After an opening split the magnitude is at most $1/2$ and after third-ballot dissent it is at most $1/2$, so the other third magnitudes are at most $3/4$.

## Alternative final reversal

For $c<d$, retain the old prefix. At live magnitude $y$ after four, multiply the conditional improvement from reversal by $8d$. A lower bound is
$$
\begin{cases}
 -(c^2-y^2),&y<c,\\
 4(d-y)_+^2,&y\ge c,\ \text{posterior favorite leads 3–1},\\
 0,&\text{otherwise}.
\end{cases}
$$
Indeed for $y<c$, ignoring the tally stop bounds the old expectation by $(d^2+H_c(y^2))/(2d)$, while observing $d$ alone guarantees $(d^2+y^2)/(2d)$. Use $B_c(y^2)\ge4(1-ty^2)^2$. For $y\ge c$, ballot $c$ copies and can preclude observing $d$.

The [interval proof](interval.md) checks strict improvement by one of these tests on every box. The [weak-fourth obstruction](../six_front/active.md) shows the first exchange need not work outside the hypotheses.
