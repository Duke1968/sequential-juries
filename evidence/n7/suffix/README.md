# The last three voters

All abilities here are physical. The signed bias toward a designated side is twice its public posterior probability minus one. Statements about histories concern only histories of positive probability.

**Suffix theorem.** Fix a common ordered prefix. Write $0<a<b<c<1$ for the three remaining abilities.

* The last pair can always be put in decreasing order. Thus the only suffixes needed for the maximum are $cba,bca,acb$. This cuts the original 5,040 permutations to 2,520.
* On every 3–1 history, $cba$ weakly dominates all six suffixes, even if the public posterior favors the trailing side.
* On a 2–2 history with absolute bias $u$, $cba$ weakly dominates $acb$ whenever $u\ge a$, and $bca$ whenever $u\ge b$.
* Consequently, if every live tied history has $u\ge b$, the descending suffix suffices. If all have $u\ge a$, only the first two suffixes are needed. These reductions are valid also when there are no live tied histories. The prefix is held fixed and one order is chosen before any votes occur.

The comparison below gives all equalities for the individual reductions. Strict improvement requires positive mass on at least one strict history when a weak inequality is used throughout.

## Two consecutive votes against the leader

With bias $r$ toward the trailing side and voter ability $x>|r|$, the probability of supporting this side and its posterior bias on that event are
$$
 D_x=2+r(x-r),\quad p(r,x)=\frac{(x+r)D_x}{4x},\qquad k(r,x)=\frac{x+r}{D_x}.
$$
Indeed the signal cutoff is $-r/x$. Integrating the two densities gives conditional probabilities $(1+r/x)/2\pm x(1-r^2/x^2)/4$. Weight these by $(1\pm r)/2$ and apply Bayes' rule. For $r\ge x$ or $r\le -x$ the voter copies the favorite, leaving the prior unchanged. At equality this convention agrees with the positive-mass formula. We use only positive-mass branches.

For two successive voters $x,y$, write $P_{xy}$ for the probability both support the trailing side and $Q_{xy}$ for this mass times the resulting posterior bias toward that side. Take $Q_{xy}=0$ if $P_{xy}=0$. These quantities concern the event of consecutive votes so both votes can occur on that event.

**Lemma.** For $x>y$,
$$
 P_{xy}\ge P_{yx},\qquad Q_{xy}\ge Q_{yx}.
$$
Both inequalities are strict exactly for $-x<r<y$.

If $r\le-x$ both masses vanish. If $-x<r\le-y$ only $xy$ admits the event with positive mass. If $r\ge y$, the weaker vote copies whether it acts first or follows a favorable vote by the stronger. This gives equality.

Assume $|r|<y$. Put $h_x=k(r,x)$ and $h_y=k(r,y)$. Then $r<h_y<y$ and $h_y<h_x$, since $k(r,z)-r=(z-r)(1-r^2)/D_z$ and $k_z=2(1-r^2)/D_z^2$. The second voter of $yx$ is always informative. When $h_x\le y$, use
$$
 P_{xy}=p(r,x)p(h_x,y),\qquad Q_{xy}=p(r,x)\frac{(y+h_x)^2}{4y}.
$$
When $h_x\ge y$, these expressions become $p(r,x)$ and $(x+r)^2/(4x)$ respectively. At $h_x=y$ both forms agree.

**Comparison of $Q$.** If $h_x\le y$, expansion gives
$$
 Q_{xy}-Q_{yx}
 =\frac{(x-y)(1-r^2)^2}{16xyD_xD_y}K(r),
$$
$$
 K(r)=(x^2+y^2)(2-r^2)+2xy(1-r^2)
 -(x+y)r(2-r^2-xy)-2r^2 .
$$
Writing $u=|r|$ gives
$$
 K(r)\ge K(u)
 =[x(x-u)+y(y-u)](2-u^2)+2(1-u^2)(xy-u^2)
 +u[xy(x+y)-2u^3]>0.
$$
If $h_x>y$, let $A=[y(2-r^2)-r]/(1-ry)$. Then $y<A<x$ since $A-y=(y-r)(1+ry)/(1-ry)>0$, and $k(r,A)=y$. For $A\le z\le x$ put
$$
 E(z)=\frac{16zyD_y}{y-r}\left[\frac{(z+r)^2}{4z}-Q_{yz}\right].
$$
We just proved $E(A)>0$. Differentiation gives
$$
 E'(z)=2D_y[z(2-r^2-yr)-y+r]>0,
$$
since the bracket increases and equals $(y+r)(1-yr)>0$ at $z=y$.

**Comparison of $P$.** For $r\le0$, $p(r,x)\ge p(r,y)$ since $p_z(r,z)=-r(2-z^2-r^2)/(4z^2)$. On the second vote the larger incoming bias $h_x$ and weaker ability $y$ strictly increase support relative to $p(h_y,x)$. Indeed $p_r(r,z)=(2+z^2-3r^2)/(4z)>0$ on the informative range, $p_z\le0$ for positive incoming bias, and support becomes certain on copying.

For $r\ge0$ and $h_x\ge y$, the final bias for $yx$ is $k(h_y,x)>k(r,x)=h_x$ by monotonicity in the bias. Therefore $Q_{xy}>Q_{yx}$ implies $P_{xy}>P_{yx}$. For $r\ge0$ and $h_x\le y$, substitution gives
$$
 P_{xy}-P_{yx}
 =\frac{(x-y)(1-r^2)^2[2(x+y)+r(x-r)(y-r)]}{16xyD_x^2D_y^2}\,B,
$$
$$
 B=16-2(x^2+y^2)-12r^2+2r^4
 +r(x+y)(8-3r^2-xy)+r^2(x^2+4xy+y^2)>0.
$$
The first three terms already have positive sum. This proves the lemma.

## Sorting whenever the leader needs one more vote

With a 3–2 tally, the trailing side must win both votes. Compared with choosing the current leader, the conditional gain in correctness is exactly $Q_{xy}$. Thus sorting the last pair $x>y$ improves strictly iff the signed bias **toward the trailer** lies in $(-x,y)$.

The same argument sorts a suffix of any length if the trailer needs every remaining vote, including both 3–1 and 3–0 tallies for seven voters. An adjacent swap matters only when every earlier vote of the suffix went to the trailer. At such a history take $P,Q$ from the lemma. Each subsequent voter of ability $w$ updates these two quantities along the path of unanimous support for the trailer. For $s=Q/P$ the update is
$$
 (P',Q')=
 \begin{cases}
 \left(P\,p(s,w),\,P(w+s)^2/(4w)\right),& s<w,\\
 (P,Q),&s\ge w .
 \end{cases}
$$
The zero-mass pair stays zero. On the active piece the Jacobian is
$$
 \begin{pmatrix}
 (w+s^3)/(2w)&(2+w^2-3s^2)/(4w)\\
 (w^2-s^2)/(4w)&(w+s)/(2w)
 \end{pmatrix}.
$$
All entries are nonnegative and the lower right one is positive. The map is continuous through $s=w$ and at the origin, hence preserves coordinatewise order and strict improvement in $Q$ by integration on the line joining the two input pairs. The terminal $Q$ is precisely the gain over choosing the original leader. Therefore each adjacent inversion $yx$ with $y<x$ can be reversed. The improvement is strict iff the necessary earlier votes for the trailer occur with positive mass and $-x<r<y$ just before the pair. Summing the nonnegative gains along any sorting sequence gives the equality test for that sequence.

For 3–1, this reads particularly simply. With last ability $w$ the conditional gain over choosing the leader is
$$
 Q+P g(w,Q/P)=Q+\frac{(wP-Q)_+^2}{4wP},
$$
taken as zero for $P=0$. Here $g(w,s)=(w-s)_+^2/(4w)$ is the expected gain from a decisive vote above choosing its incoming favorite, obtained by subtracting $s$ from $Q^\prime$ at $P=1,Q=s$.

## The tied case

Suppose a 2–2 history has bias $u\ge0$ toward its public favorite and $u\ge s$ for $s\in\{a,b\}$. Compare $sct$ to $cba$ with $t$ the other small ability. If $u\ge c$ all copy. Otherwise let $q=p(-u,c)$ and $v=k(-u,c)$. In $sct$ the first vote copies. The next voter $c$ faces the same public bias as in $cba$. If $c$ supports the original favorite, the verdict in $sct$ is settled. In $cba$ the side favored by $c$ leads 3–2 and the remaining voters can add a nonnegative gain. Call that gain $H_+$. It is zero when $k(u,c)\ge b$ and strictly positive otherwise. On a dissent by $c$, order $sct$ leaves a tie for $t$. Order $cba$ gives the dissenter's side the one-vote lead. Its remaining value above the immediate favorite's correctness is $g(b,v)+H_-$, where
$$
 H_-=
 \begin{cases}
 p(-v,b)\,g(a,k(-v,b)),& v<b,\\
 0,& v\ge b.
 \end{cases}
$$
Thus
$$
 \rho(cba\mid h)-\rho(sct\mid h)=(1-q)H_+
 +q\,[g(b,v)-g(t,v)+H_-]\ge0
$$
by monotonicity of $g$ in ability. Equality holds exactly when $H_+=H_-=0$ and either $t=b$ or $v\ge b$.

## A sufficient comparison from the first four votes

Let $\mu_h$ be the probability of history $h$ of the fixed prefix. Take $(x,t)=(a,b)$ or $(b,a)$. On histories with tally 3–1 orient $r_h$ toward the trailer. On histories with tally 2–2 use the absolute bias $u_h$. Put
$$
 F_x(u)=\frac{(x^2-u^2)(1-u^2)^2}{(2-u^2)^2-u^2x^2},\qquad
 E_{xt}=\begin{cases}
 0,&t\le k(-x,c),\\
 t^2/(27c),&t>k(-x,c).
 \end{cases}
$$
Then
$$
 \rho(cba)-\rho(xct)\ \ge\
 \frac12\sum_{h:\,3\!-\!1}\mu_h[Q_{cx}(r_h)-Q_{xc}(r_h)]
 -\sum_{h:\,2\!-\!2,\ u_h<x}\mu_h
 \left[\frac{F_x(u_h)}{4c}+E_{xt}\right].
$$
Thus a nonnegative right side eliminates $xct$ when computing the maximum. A strictly positive first sum makes the inequality strict, even when its right side vanishes.

**Proof.** On 3–1 histories first compare $cxt$ with $xct$ by the two-vote lemma. The last update has partial derivative in $Q$ at least $1/2$, strictly larger at $Q>0$. Sorting $xt$ then gives $cba$. For 2–2 histories only $u<x$ can cause a loss, by the tied case above. With $x$ first, let $J$ be the absolute bias after its vote. Its two values are $k(\pm u,x)$ with probabilities $p(\pm u,x)$. Substitution gives
$$
 \mathbb E J^2=u^2+F_x(u).
$$
Voter $c$ is informative since $J\le x<c$. Until the last vote, the expected correctness of the posterior favorite is $1/2+(c^2+\mathbb E J^2)/(4c)$. For $cba$ the corresponding value after just $c$ is $1/2+(c^2+u^2)/(4c)$, a lower bound on its final correctness. Indeed once a majority forms it agrees with the posterior favorite, and before that each vote adds the nonnegative conditional gain $g$.

In $xct$ the last voter can add a gain only after a dissent by $c$. With $D=2-J(c+J)$ and $v=(c-J)/(tD)$ this gain conditional on $J$ is
$$
 p(-J,c)g(t,k(-J,c))
 =\frac{t^2D^2}{16c}v(1-v)_+^2\le\frac{t^2}{27c}
$$
since $D\le2$ and $\max_{v\ge0}v(1-v)_+^2=4/27$. It vanishes for $t\le k(-x,c)$ by monotonicity of $k$. This proves the comparison.

**Sharpness of the tied threshold.** If $k(-b,c)\ge b$ (in particular if $c\ge3b$) and $u<x$, the excess of $xct$ over $cba$ on that tied history is exactly $F_x(u)/(4c)>0$. Indeed in either order every voter after $c$ copies, since its incoming bias magnitude is at least $k(-b,c)$. Thus lowering the tied cutoff $u\ge x$ fails uniformly, even for $u$ arbitrarily close to $x$.

## Why a universal ordering of the final three fails

For each row the full physical ability sequence is the prefix followed by the indicated remaining set, all divided by the denominator. The gap is a strict lower bound against the best of the other five suffixes. It concerns a **fixed prefix**.

| Prefix | $(a,b,c)$ | Denominator | Unique best suffix | Gap exceeds |
|---|---|---|---|---|
| 1,2,3,4 | 5,6,7 | 8 | $cba$ | $3/1000$ |
| 6,3,7,2 | 1,5,8 | 10 | $bca$ | $2/1000$ |
| 9,12,7,6 | 1,2,3 | 13 | $acb$ | $5/10^8$ |

The accompanying [exact recursion](verify.py) checks the examples independently. Necessity of all three choices for fixed prefixes leaves open which suffixes occur among globally optimal orders.
