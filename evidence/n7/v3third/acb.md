# Excluding the weakest-first suffix with three high voters before the tail

Let $M=a_7$, $t=M^2$, and use units of $M$. Consider
$$
 A=(x,y,1,w,a,c,b),\qquad 1/2<x<y<1,\quad 1/2<w<1,\quad
 0<a<b<c\le1/2 .
$$
**If the fifth voter is informative on a live history, $A$ cannot maximize.**
When that voter always copies, [the copier theorem](../six_positions/seven.md)
retains a representative. With exactly three weak voters, all in the tail
after strongest third, the [opening comparison](README.md) and this proof
leave prefixes $3465,3564,4563$ followed by $210$ or $120$.

## History restrictions

By the [position bound](../third_halves/README.md) and
[suffix necessity](../suffix_all/README.md) assume
$\max(y,w)>2/3$, $15b<7a+8c$, and a live tie below magnitude $a$.
Otherwise use the cited exclusions, including [conditional sorting](../suffix/README.md)
if $a$ copies at every tie. Put $K_h(v)=(h+v)/(2+tv(h-v))$ on activity and
$$
 v=K_y(x/2),\quad m=K_y(-x/2),\quad u=K_1(v),\quad
 s=K_1(m),\quad d=K_1(-m),\quad z=K_1(-v).
$$
Then $u>s>d>z$. Up to reflection the tied histories are $+--+$ at
$r=K_w(-s)$ if $s<w$, $+-+-$ at $R=K_w(-d)$, and $++--$ at $J=K_w(z)$.
Since $J\ge w/2\ge R$, the least tied magnitude is $r$ when $s<w$ and
$R$ otherwise. Use this as a lower bound on $a$, or zero if the box
straddles $s=w$. The only 3–1 history favoring the trailer is $+++-$
at $h=K_w(-u)$, present exactly for $u<w$.

Apply [the mass result](mass.md) when $w\ge7/8$ and either $y\le w$
or $u\le w-1/16$. The two further conditional tests require $J\ge c$.

* If $u\ge w$ there is no trailer. If $R<a$, all present split ties are
  informative for $a$. If $R\ge c$, the tie below $a$ must occur at $r$,
  and all copy at $R$. In either case $b,c,a$ strictly improves by
  [tie and leader dominance](../suffix_all/README.md).
* For $u<w$ require $h/c\ge1/32$ and $8r(1-575tc^2/256)\ge c$.
  Then $h<r<a$, and the [extended trailer](mass.md) and
  [informative-tie](../q4thirda/bounds.md) bounds apply in units of $c$.
  Apply the [weighted argument](../q4thirda/README.md#weighted-comparison)
  when the following inequality holds for the [path probabilities](../q4thirda/README.md#histories).
$$
 p_h(1-h/c)C(h/c)\ge p_r(1-r/c)D(r/c)+(p_R-p_r)_+(1-R/c)_+/8 .
$$
Evaluate the step heights $C,D$ at the upper and lower ratio endpoints
respectively. Use $1000C=120$ down to $1/32$. If $D=0$ and $R\ge c$
the right side vanishes.

## Changes of prefix

The [obstruction](mass.md) shows why this step matters. For $i<j<k$ the
sorted values of $x,y,w$, use $3456210,2456310,2356410$ in zero-based ranks,
$$
 (i,j,k,1,c,b,a),\quad(c,j,k,1,i,b,a),\quad(c,i,k,1,j,b,a).
$$
Use score $4(\rho-1/2)/M-1$. For rivals take the
[through-four moments](../u7xy/README.md#accounting-for-third-vote-copying)
and expected remaining gains. For the incumbent, writing $Z$ for magnitude
after three, the through-four score is
$$
 w-1+\mathbb E[Z^2]/w-\mathbb E[(Z-w)_+^2]/w .
$$
Compute $\mathbb E[Z^2]$ as $x^2/4$ plus expected moment increments
at votes two and three. Use the cited active derivatives and differentiate
every factor $1/w$ in $w$. At ballot four use the
[remaining-gain recursion](../u3weak/README.md#remaining-gains-and-clipping)
on $Z\le w$. On $Z\ge w$ there are no further gains since $w>c$.
There the correction $-(Z-w)^2/w$ has derivatives $-2p,p(2+p)$ in $Z,w$
at $p=(Z-w)/w$. Take the interval hull at crossings. All values join
continuously so the derivative bounds integrate over segments.

### Small fifth ability

For $a\le1/32$ the incumbent is bounded above by its value with a forced
copy at five plus $a^2$. Let $l$ be magnitude after four. If $l\ge a$
nothing changes. At $l<a$ ballot four must have dissented, with probability
at most $l/w\le2l$ conditional on the first three votes. No 3–1 leader
history has $l<a$. A fourth confirmation leaves at least $w/2$. In the
remaining leader case $++-+$, $v\ge K_{1/2}(1/4)|_{t=1}=4/11>1/3$
gives $z\le K_1(-1/3)|_{t=1}=3/7$ and $K_w(-z)\ge1/28$.

Write $J_-,J_+$ for remaining gains at six and seven with the favorite
[leading](../sorted_three/slopes.md) or [trailing](../sorted_three/positive.md).
They are convex and nonincreasing, vanishing above $c$, with
$J_-'\ge-35/16$ since the conditional score before the constant shift
is $2l+J_-(l)$. On the trailer history only confirmation keeps the vote
live and increases magnitude. On a tie, confirmation cannot increase
$J_-$, while dissent can add at most $35l/16$ with probability bounded
by $(a-l)/(2a)$. Including the fifth gain, conditional on the first
three ballots the excess over a copy is at most
$$
 2l\left[\frac{(a-l)^2}{a}+\frac{35l(a-l)}{32a}\right]
 \le\frac{35}{16}l(a-l)\le\frac{35}{64}a^2.
$$
Set the auxiliary fifth ability to zero. If $c_L<1/32$, also fix its
sixth ability at $\max(c_U,1/32)$ by [last-pair monotonicity](../sorted_three/pair.md).
If $b_L<1/64$, truncate the rivals through five by setting the last two
abilities to zero. These replacements are constant for midpoint and
derivative evaluations. Truncation lowers the rival by omitting
nonnegative gains.

## Coverage

Use modes $0,1,2$ when $w$ is smallest, middle or largest among $x,y,w$.
Start with $x,y\in[1/2,1]$, $w$ in closed sixteenths $8$ through $15$,
$a,c,b\in[0,1/2]$, $t\in[0,1]$. Intersect with the ordering and history
bounds. Propagate the large-$w$ exclusion at every depth. From depth
nine apply the conditional tests and then the centered comparison.
On $a_U\le1/32$ use the preceding small-ability estimate. Otherwise
require $a_L\ge1/64$ before centering.

For each rival let $F$ be its score minus the incumbent with any indicated
replacements. In the original voter coordinates $(x,y,w,a,c,b,t)$, certify
$$
 \underline F(p)+\sum_i\inf([\partial_i F](B)(B_i-p_i))>\eta
$$
at the downward rounded midpoint $p$ of box $B$, with $\eta=a_U^2$ for
the small-ability estimate and zero otherwise. The order constraints hold
along segments, and the derivative hulls permit threshold crossings.
When unresolved use the largest penalty coordinate of the closest test
having positive adjusted midpoint advantage. Split on $a$ if its lower
endpoint blocks centering. Otherwise bisect a longest weighted side
with weights $(4,4,5,6,5,4,2)$.

Run `sh n7/v3third/acb.sh` in addition to the [mass checks](mass.md).
Append a mode and slab index to replay a single slab. The [verifier](acb.cpp)
uses shared midpoints, the outward grid $2^{-26}$, signed overflow traps
and fatal guards. The [diagnostic](acb_check.py) passed 210 rational
likelihood boxes and 840 directional secants including fourth-vote
thresholds. These checks are separate from the coverage proof.

| Mode | Visits | Depth | Accepted | Conditional | Small fifth |
|---|---:|---:|---:|---:|---:|
| 0 | 2,992,446 | 31 | 1,484,880 | 115,583 | 78,811 |
| 1 | 2,330,950 | 30 | 1,157,139 | 175,046 | 30,818 |
| 2 | 712,356 | 27 | 355,905 | 113,572 | 0 |
| Total | 6,035,752 | 31 | 2,997,924 | 404,201 | 109,629 |
