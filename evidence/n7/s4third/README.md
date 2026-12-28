# The first voter when the strongest votes third, four weak abilities

Use units of $M=a_7$ and put $t=M^2$. Assume
$$
 0<x<b<c\le1/2,\qquad 0<a<b,\qquad
 2/3<y<1,\quad 13/16<w<1 .
$$
The abilities are distinct. The [position bounds](../r4third/README.md)
give these high-voter restrictions in the strongest-third case with
exactly four weak abilities. The condition $x<b$ selects opening digits
0 and 1. No comparison between $x$ and $a$ is required.

**Claim.** Neither $(x,y,1,w,c,b,a)$ nor $(x,y,1,w,b,c,a)$
maximizes. We compare each incumbent to a promotion of its sixth voter
and to $(x,\min(y,w),\max(y,w),1,c,b,a)$. The latter comparison uses
the [same two through-four bounds and stopped continuations](../r4third/README.md#the-fourth-voter).
Their derivation uses $x\le1/2$ and $y,w\in[1/2,1]$ and extends to the
present $w$ range. In [common.hpp](common.hpp) the seventh ability
ranges over $[0,\sup b]$ for this bound, and all input endpoints are
converted exactly from grid $2^{-24}$ to $2^{-26}$.

## Active prefixes and the sorting reduction

Use the notation
$$
 D(v,d)=2+tv(d-v),\quad K(v,d)=\frac{d+v}{D(v,d)},\quad
 P(v,d)=\frac{(d+v)D(v,d)}{4d}.
$$
As in the [opening proof](../opening/README.md), on an active ballot
with signed prior $v$ toward its outcome, $K$ gives the resulting
magnitude and $P$ the outcome probability. At magnitude at least $d$
the voter copies. We measure score by $4w(\rho-1/2)/M$.

Write $d$ for the incumbent sixth ability and $f$ for the fifth. For
either first voter $x,d$, the second ballot is active and its output
$v$ satisfies $v\le K(c/2,1)\le1/2+c/4$. The third ballot is active
and leaves $u\le3/4+c/8\le13/16<w$. Hence the score through four
is $w^2+\mathbb E u^2$.

On fourth confirmation all remaining voters copy. In fact
$u\ge u_*=K(-5/8,1)$ and $K(u_*,13/16)\ge1/2$, since
$2u_*-3/8=(65/64)tu_*\ge tu_*(13/16-u_*)$.
Fourth dissent leaves
$$
 k=K(-u,w)\ge1/32-c/16 .
$$
When $c\le1/64$ even this forces copying. The [moment lemma](../moment/README.md)
then gives strict improvement by the promotion through four. In detail,
for $\alpha_h=(3-th^2+t^2h^4/4)/4$ the increase in $\mathbb E u^2$
is at least $\alpha_y\alpha_1(d^2-x^2)/4$. This is the
[even convexity argument](../half_firstd/README.md#gain-through-five)
at two active voters.

For the $bca$ suffix define
$$
 m=K(-x/2,y),\qquad s=K(m,1),\qquad r_0=K(-s,w).
$$
After four, any tie followed by a possibly informative vote must
involve fourth dissent, hence an opening split. The two third
outcomes give tied magnitudes at least $r_0$, since $s\ge K(-m,1)$.
Also $r_0\ge1/32$ by $s\le3/4$. If $b\le r_0$, apply
[suffix sorting](../suffix/README.md) on every 3–1 and 2–2 history.
The $cba$ incumbent is at least as good. Thus after excluding $cba$
it suffices to exclude $bca$ with $r_0<b$.

## Gain through five for both promotions

We apply the [descending exchange bounds](../r4first/descending.md)
with third ability 1 and fourth ability $w$. Let $X=x/d$ and divide
the score difference by $d(d-x)$. Given a third magnitude $u$, the
fourth dissent weight in the scaled fifth gain is
$$
 W=wP(-u,w)=kD(-u,w)^2/4 .
$$
Thus the expected fifth gain given the second magnitude $v$ is
$$
 F(v)=\sum_{j=\pm1}P(jv,1)J(K(jv,1)),\qquad
 J(u)=W(f-k)_+^2/f=k E_+^2/(4f),\qquad E=fD(-u,w)-w+u.
$$
On the active branch use
$$
 k''=\frac{2t(k+(w+2u)k')}{D(-u,w)},\qquad
 J''=\frac{k(E')^2}{2f}+\frac{k'EE'}{f}-tkE+\frac{k''E^2}{4f}.
$$
This expression has no division by $k$. The contribution to $F''$
at $z=jv$ is
$$
 P''(z,1)J+(1/2-P''(z,1)u)J'+P(z,1)K_v(z,1)^2J''
$$
by $(P K)''(z,1)=1/2$. The [curvature check](curvature.hpp)
includes zero for a possible copying branch and proves $F''\ge-\lambda$
on each smooth piece. Use the following domains.

| Suffix | $f$ | Upper bound on $v$ | $\lambda$ |
|---|---|---|---|
| $cba$ | $[1/64,3/8]$ | $K(f/2,1)$ | $1/4$ |
| $cba$ | $[3/8,1/2]$ | $K(f/2,1)$ | $3/10$ |
| $bca$ | $[1/32,1/2]$ | $5/8$ | $3/10$ |

Since $J$ is continuously differentiable, $B(v)=F(v)+\lambda v^2/2$
is even convex throughout the stated range. With $A=K(x/2,y)$, put
$$
 L=\frac{1+X}{8y},\qquad T=P(d/2,y)\frac{K(d/2,y)-A}{d(d-x)} .
$$
The [moment and tangent bound](../half_firstd/README.md#gain-through-five)
for improvement through five is
$$
 \frac{1+X}{4}\alpha_y(\alpha_1-\lambda/2)
 +\min(L,T)B'(A)+(L-T)_+ B'(m).
$$
The $bca$ check may alternatively use $(1+X)\alpha_y\alpha_1/4$
minus the [signed fifth losses](../r4first/other.md), again
with $W=wP(-u,w)$.

## Final-pair bounds

Apply the [paired histories for $cba$](../half_firstd/README.md#last-two-gains)
and the [clipped fifth vote for $bca$](../r4first/other.md), using
the above $W$. In all formulas vote four dissents, $i,j,l$ are the
confirmation/dissent signs at votes two, three and five, and $p$
is the probability through three given the first vote. The retained
histories have $l=j$ if $i=1$, and either $l$ if $i=-1$. To continue
through seven the sixth sign must equal $i$. The old fifth output
$r$ need only be considered at $k<c$ and $r<d$. At $k\ge c$ all
three copy. At $r\ge d$ both final ballots copy. These checks bound
old losses, so one may omit the corresponding new gains.

Here are the derivative bounds justifying each modified secant cut.
The derivative in the signed prior on the active interval is nonnegative,
with
$$
 K_v(z,h)-1/2=\frac{t(3z^2-h^2)-t^2z^2(h-z)^2/2}{D(z,h)^2}.
$$

* At voter two, $|z|\le y/2$ gives $K_v\le1/2$.
* At voter three, $h=1$ and $|z|\le5/8$ give $K_v\le9/16$.
  For $z\ge0$ the numerator on the right is at most $11/64$ and
  $D\ge2$. For $z<0$ only $z^2\ge1/3$ needs checking. Then
  $11t/64-3t^2/8$ bounds the numerator, and $D\ge63/64$.
* At fourth dissent, $K_v(-u,w)\le1/D(-u,w)\le3/2$.
  For $t\le4/5$ use $u\le13/16$ and $w\le1$.
  Otherwise $u\le K(5/8,1)\le26/35$ and again $D>2/3$.
  The descending code allows the looser upper bound 2.
* At any active weak vote, $K_v\le2/3$. For negative priors use
  $1/D\le2/3$, for positive priors use $(1+th^2)/2\le5/8$.
  Including copying, fifth confirmation is 1-Lipschitz and fifth
  dissent extends by zero when copied. Hence the fifth magnitude
  secant $\gamma$ per $d-x$ has $|\gamma|\le27/128$, including the
  factor $1/2$ from the opening vote.

Thus both [terminal comparisons](../first_b_below/README.md#3-comparing-the-final-pair)
apply. The last ability can range all the way up to $b$ in the
positive loss. The active sixth output rate is at least
$$
 \frac{2(1-td^2)}{(2+td^2/4)^2}-\frac{11}{16}|\gamma|>0
$$
by the derivatives, using $2/3$ instead of $11/16$ in the $bca$
check. The code also takes the maximum with the exact secant. On
sixth copying by the new order, the retained probability is zero if
$i=-1$. If $i=1$, then $l=j$ makes the new fifth magnitude no larger
than the old one, so use zero as a lower bound on the rate.

## Coordinates and exhaustive checks

[descending.cpp](descending.cpp) uses $(X,y,c,b/c,t,w)$ with weights
$(3,6,8,5,2,4)$. The inner partition of the old fifth magnitude
divided by $b$ follows the [descending proof](../r4first/descending.md).
In particular the code uses $W=kD(-u,w)^2/4$ rather than dividing
by a possibly vanishing $k$.

[other.cpp](other.cpp) uses
$(X,y,\beta,c,t,\eta)$ with weights $(3,4,5,5,1,5)$,
$\beta=b/c$, $\eta=r_0/c$. Intersect with $X,\eta\le\beta$.
Compute a range for $r_0$ from $s$ and $13/16\le w\le1$.
Use $c\beta>r_0=c\eta$ to tighten the lower bounds and discard
incompatible intervals. Reconstruct $w$ exactly by
$$
 w=s+\frac{2\eta c(1-ts^2)}{1+ts\eta c}.
$$
Indeed $K(-s,w)=\eta c$. For $j=1$ one has $k\le r_0<b$.
When $i=-1$, $k/c=\eta$. When $i=1$, with $A=K(x/2,y)$
and $S_h$ the secant of $K(\cdot,h)$,
$$
 \frac{k}{c}=\eta-X S_y(x/2,-x/2)S_1(A,m)S_w(-u,-s)
$$
by three substitutions. The new fourth magnitude is also no larger
in this last case. These tightenings enter both $k$ and the old
weight $p(k/c)D(-u,w)^2P(l\min(k,b),b)/4$. In all other respects
use the [paired fifth costs and terminal bounds](../r4first/other.md).

Curvature covers $(v,t,w,f)$ by longest-side bisection starting
at $v\in[0,5/8]$ with the indicated upper restriction for $cba$.
Split $f$ initially at $3/8$ in both checks. For the promotions take
$y\in[2/3,1]$, $w\in[13/16,1]$ and $t$ and all ratios in $[0,1]$.
For $c$ use consecutive closed slabs of width $1/64$ through $1/2$,
starting at $1/64$ for $cba$ and $2/64$ for $bca$. Bisect a widest
weighted side on unresolved boxes, sharing the midpoint. All comparisons
use outward integer intervals and signed overflow traps. Search limits
cause failure. A box requires strict improvement by at least one rival.

Run `sh n7/s4third/run.sh` from the project root for the
[exact diagnostics](check.py) and both certificates.
The diagnostics check direct joint probabilities against the gain
recursion, including $b=r_0$. They serve as a separate consistency check.

The exact tests passed for 15 profiles with $b<r_0$, 6 with
$b=r_0$ and 69 with $b>r_0$. The interval replays gave the following
counts after discarding empty boxes.

| Check | Visits | Accepted | Maximum depth |
|---|---:|---:|---:|
| $cba$ curvature | 11,728 | 5,865 | 33 |
| $cba$ comparisons | 12,989,015 | 6,494,523 | 39 |
| $bca$ curvature | 14,630 | 7,316 | 25 |
| $bca$ comparisons | 54,792,115 | 27,208,940 | 36 |
