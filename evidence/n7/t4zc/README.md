# The second-highest ability in fifth place

Let $M=a_7$, $t=M^2$, divide abilities and posterior magnitudes by $M$, and consider
$$
 (x,y,z,1,c,d,e),\qquad 0<e\le d\le x<y\le1/2<z<c<1,\quad c\ge8/13.
$$
**Claim.** This order is strictly suboptimal. When $x\ge9/64$ at least one of these fixed orders wins strictly.
$$
 (y,z,c,1,x,d,e),\qquad (x,z,c,1,y,d,e),\qquad (x,y,c,1,z,d,e).
$$
For four weak voters these are $3456210,2456310,2356410$ against $2346510$. The third–fifth exchange by itself [can fail](../sixty/reversal.md).

Use [the small-opening bounds](../r4small/bounds.md) if $x\le9/64$. In its first two panels the rival may start with $x,y$ or $d$. Consequently, below that cutoff the conclusion needed here is strict exclusion, allowing the additional rival $(d,z,c,1,y,x,e)$. The three displayed alternatives alone suffice for the verification region $9/64\le x$.

## Normalization

Use $4(\rho-1/2)/M$. At a live observation of ability $h$, signed input $v$ gives
$$
 D(v,h)=2+tv(h-v),\qquad K(v,h)=\frac{h+v}{D(v,h)},\qquad P(v,h)=\frac{(h+v)D(v,h)}{4h}.
$$
At magnitude $u<h$ use $v=iu$ for sign $i=1$ on confirmation, $i=-1$ on dissent. At $u\ge h$ the vote confirms with certainty and preserves $u$. The posterior favorite's lead changes from $m$ to $1+i m$. The election stops at four votes for either side. The value gain of a live observation is $g(h,u)=(h-u)_+^2/h$, with gain zero at $h=0$. The strongest voter in fourth position therefore gives value $1+u^2$ through four from magnitude $u$ after three.

## Direct comparison and centered bound

For the first two rivals keep votes through six. Completing them only adds nonnegative gains. For the incumbent raise $e$ to $d$. The final ballot gains weakly more, and its input distribution is fixed. This leaves a six-dimensional comparison in $(x,y,z,c,d,t)$.

The first test uses the [stopped upper bound](../seven_deep/README.md#local-comparison) and [prefix lower bounds](../six_positions/bounds.md). For the upper bound raise the incumbent triple to $(c_U,d_U,d_U)$ by [monotonicity of sorted triples](../sorted_three/README.md) before subtracting missed gains. Use both six-vote lower bounds and the first rival's four-vote lower bound. These routines work in one quarter of our units.

The centered test chooses the better of the same two six-vote lower bounds at the coordinate midpoints rounded down on the certificate grid. For that fixed rival, let $F$ be its six-vote value less the incumbent value with $e=d$. At center $b$ in box $B$, use
$$
 F\ \ge\ \underline F(b)+\sum_j\inf\big((B_j-b_j)[\partial_j F](B)\big),
$$
multiplying the center gap by four to recover our units. Linear ordering constraints hold at the rounded center after endpoint propagation and along segments to admissible points.

The [six-voter derivative recursion](../six_zc/README.md#3-comparing-scores-at-a-common-center) applies unchanged to either rival. It also applies through vote five for the incumbent. The first three abilities increase, voter four is strongest and the final segment decreases. If vote five copies, all subsequent gains vanish. Otherwise propagate child values and derivatives through the active update, including zero in the hull where copying is possible. At a threshold use both one-sided bounds. The value is continuous and piecewise smooth along each segment, with common tangential derivatives on a boundary segment.

### Derivative for the two equal final abilities

At six on an undecided history the lead is $m=\pm1$. Only sign $i=-m$ can bring the seventh ballot into play. If incoming magnitude $v\ge d$, the remaining gain is zero. Otherwise define
$$
 u=v/d,\qquad L=td^2,\qquad D_i=2+iLu(1-iu),\qquad
 k=\frac{1+iu}{D_i},\qquad a=1-k=\frac{(1-iu)(1+iLu)}{D_i}.
$$
Then $P_i=(1+iu)D_i/4$, and the total remaining gain is $g(d,v)+dH$ with $H=P_i a^2$. At fixed $u,L$ coordinates,
$$
 \begin{aligned}
 H_u&=a\left[\frac{ia(2+L(1-3u^2))}4-\frac{i(1+iu)}2(1-kL(1-2iu))\right],\\
 H_L&=a\left[\frac{iau(1-u^2)}4+\frac{i(1+iu)ku(1-iu)}2\right].
 \end{aligned}
$$
The derivatives in coordinates $(v,d,t)$ are therefore
$$
 \left(-2(1-u)+H_u,\quad 1-u^2+H-uH_u+2LH_L,\quad d^3H_L\right).
$$
Use $u=1-(1-v/d)_+$ on the clipped interval and include zero derivatives on the copying side. The ratio ranges over $[0,1]$ at an indeterminate endpoint. Since $D_i\ge3/2$ these formulas stay bounded even when $d$ approaches zero. The rival's last voter only needs the derivatives of $g$.

### Recovering the last gain

The [terminal correction](bonus.hpp) strengthens the centered test near a fifth-vote copying threshold. For each order let $G(h)$ be the expected seventh gain with final ability $h$, counting only live ties after six. Its path weights and inputs are independent of $h$. Because $g(h,v)$ is weakly increasing and convex in $h$, the same holds for $G$. Indeed its active second derivative is $2v^2/h^3$, and for $v>0$ its slope at the join is zero. As $G(0)=0$, writing $r=e/d$ gives $G(e)\le rG(d)$.

The actual complete-order gap exceeds or equals the centered test's target $F$ plus
$$
 (1-r)G_{\rm incumbent}(d)+G_{\rm rival}(rd).
$$
For $i/8\le r\le(i+1)/8$, bound this correction below by
$$
 \frac{7-i}{8}\,\underline G_{\rm incumbent}(d)
   +\underline G_{\rm rival}(id/8).
$$
Take the smallest of the eight bounds. For each lower enclosure propagate posterior intervals through five, retaining only the sixth sign needed for a tie. Use the upper magnitude and lower ability for the final gain, and mix children at the adverse endpoint of each probability interval. A discarded subtree contributes zero to this lower bound. This correction holds over the entire box and adds to the centered bound without changing any derivative.

## Promoting the fifth voter

For this comparison retain the actual seventh ability in both orders. Put $\delta=c-z$, with dots denoting rival minus incumbent divided by $\delta$. Conditional on either opening outcome, use the [third and fourth secants](../six_zd/README.md#1-conditional-comparison), replacing the incoming high ability there by $c$. In particular for input magnitude $u$ after two,
$$
 B=1-tu^2,\qquad D_h^*=4B-t^2u^2(h^2-u^2),\qquad
 \dot V_4=\frac{4B^3(z+c)}{D_z^*D_c^*}.
$$
Compute both path weights and output magnitudes through four with their secants. Omit only a decided election. Weight the two opening bounds by the adverse endpoint of $P(x/2,y)$. This compares the same order across all histories.

At five, with old and new magnitudes $v,v'$, the ability drops from $c$ to $z$. Apply the [clipped probability and update secants](../q4zd/README.md#continuation) for a dropping high ability, now at five. Clipping a confirmation to ability on the copying branch preserves all future gains since $d,e\le z$. The gain secant uses [both lower bounds](../six_zd/README.md#2-the-last-two-votes) and the full range of
$$
 w^2-2(1+\dot v)w
$$
between endpoint fractions $(1-v/c)_+,(1-v'/z)_+$. Skip any fifth sign that decides the election. For products use both decompositions $\dot A B+A'\dot B$ and $\dot A B'+A\dot B$, with primes denoting rival values. Intersect a path bound with direct subtraction when $\delta$ has positive lower endpoint.

### Last two votes with fixed abilities

Now $d,e$ stay fixed along the exchange. For magnitude $v<d$ before six use $u,L,D_i,k,P_i$ as above, with $i$ again the sign that reaches a tie. Write $r=e/d$, $w=(1-k/r)_+$. The remaining gain is
$$
 G(v)=g(d,v)+P_i g(e,dk).
$$
Its magnitude derivative is
$$
 G'(v)=-2(1-u)+iw\left[
 (r-k)_+\frac{2+L(1-3u^2)}4
 -\frac{1+iu}2(1-kL(1-2iu))\right].
$$
Indeed $g(e,dk)/d=(r-k)_+w$ and $k_u=i[1-kL(1-2iu)]/D_i$. For copying use zero, including it in the hull at the join. The derivative over the interval between the two inputs, multiplied by their secant, encloses the gain secant. The same ratio $r$ applies on every history. When subdividing it, require the promotion to win on every subinterval.

## Coverage and replay

[verify.cpp](verify.cpp) uses integer enclosures on the $2^{-26}$ grid with signed overflow traps. Put $j=\lfloor8y\rfloor$ and $k=\lfloor8z\rfloor$, assigning boundary points to either adjacent closed slab. Use all $j=1,2,3$ and $k=4,5,6,7$. The initial intervals are
$$
 x\in[9/64,1/2],\quad y\in[\max(9/64,j/8),(j+1)/8],\quad
 z\in[k/8,(k+1)/8],\quad c\in[\lfloor2^{26}8/13\rfloor2^{-26},1],
 \quad d\in[0,1/2],\quad t\in[0,1].
$$
Propagate the inequalities $d\le x\le y$ and $z\le c$ through the endpoints. Only $z<c$ requires a promotion comparison. Boxes meeting $z=c$ enclose divided differences on their strict side.

Try the direct test, then promotion with the full $e/d$ interval if $y_U\ge3/8$, then the centered test. Apply the terminal correction in slab $(3,5)$ when $x_U\ge3/8$, $t_L<1/4$ and $d_U\ge1/4$. On an unresolved box also try promotion on both halves of the ratio interval from depth 26 onward. If $z_L<3/4$, additionally try 4, 8, 16 or 32 equal parts from depths 32, 35, 39 or 45 respectively. Every part must pass before accepting a promotion leaf.

For subdivision choose the bisectable coordinate with largest positive penalty in the centered bound when that computation reaches the gradients. Otherwise use a longest weighted side in $(x,y,z,c,d,t)$ with weights $(2,4,8,8,3,4)$. Children overlap at the rounded midpoint. Both resource guards, 120 million visits per slab and depth 60, fail explicitly on exhaustion.

Run `sh n7/t4zc/run.sh` from the workspace root. Append $j,k$ as two arguments for one slab, for example `sh n7/t4zc/run.sh 3 6`. The [independent check](check.py) uses joint likelihoods on 312 rational profiles, including 72 constructed clipping thresholds. It checks 936 finite directional secants against the derivative enclosures, 312 promotion lower bounds, 624 terminal corrections and the direct score bounds. These diagnostics supplement the interval proof. The 12 slabs took 16,623,060 visits in total.

| $j$ | $k$ | Visits | Direct | Centered | Promotion | Depth |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 1,175 | 92 | 496 | 0 | 14 |
| 1 | 5 | 2,701 | 41 | 1,310 | 0 | 18 |
| 1 | 6 | 4,949 | 12 | 2,463 | 0 | 19 |
| 1 | 7 | 3,561 | 0 | 1,781 | 0 | 16 |
| 2 | 4 | 13,045 | 175 | 6,237 | 111 | 24 |
| 2 | 5 | 45,035 | 76 | 22,034 | 408 | 30 |
| 2 | 6 | 65,717 | 22 | 32,836 | 1 | 30 |
| 2 | 7 | 24,977 | 0 | 12,489 | 0 | 21 |
| 3 | 4 | 134,881 | 61 | 44,834 | 22,546 | 28 |
| 3 | 5 | 3,773,773 | 53 | 1,036,172 | 850,662 | 41 |
| 3 | 6 | 12,220,215 | 3 | 1,260,008 | 4,850,097 | 41 |
| 3 | 7 | 333,031 | 0 | 124,092 | 42,424 | 30 |
