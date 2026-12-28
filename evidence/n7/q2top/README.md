# A fixed third–fourth exchange for three increasing high voters

Divide abilities by the strongest ability $M$ and put $t=M^2$.
If
$$
 0<e\le d\le 1/2\le x\le y\le w<1,\qquad x\le c\le1 ,
$$
then
$$
 \rho(x,y,w,1,c,d,e)>\rho(x,y,1,w,c,d,e).
$$
The normalized arguments denote the corresponding physical profiles.
This removes $2364510$, $2365410$, $2465310$ when exactly two strengths
are at most half the maximum. The proof allows copying and uses interval
subdivision. The rival is fixed for the entire profile class.

## Conditioning and margins

Use the [posterior formulas](../seven_twohigh/exchange.md)
$D(v,h)=2+tv(h-v)$, $K(v,h)=(h+v)/D(v,h)$ and
$P(v,h)=(h+v)D(v,h)/(4h)$. Set $u=x/2$. After two votes the
favorite's lead $m$ and normalized magnitude $a$ satisfy

* $m=2$, $a=K(u,y)\ge4/11$ and $a\le K(\min(c,w)/2,w)\le 3w/4$.
  Also $a\le w/2+c/4$.
* $m=0$, $1/8\le a=K(-u,y)\le K(-1/4,w)\le4/9$.

These follow from $1/4\le u\le y/2$, monotonicity of the active
updates in signed input and ability, and the signs of their $t$
derivatives. Thus vote three is always active, with no restriction on
the behavior of vote four. The agreement probability satisfies
$$
 p=P(u,y)\le\tfrac34(1+tw^2/8).
$$
Indeed $u/y\le1/2$ and $u(y-u)\le y^2/4$.

Let $\Delta_m$ be the conditional difference, new minus old, in
$4(\rho-1/2)/M$ units, divided by $1-w$. The certified strict lower
bounds are as follows. All intervals are closed.

| $w$ | extra conditions | $\Delta_2$ | $\Delta_0$ | visits for both |
|---|---|---:|---:|---:|
| $[1/2,5/8]$ | $t\le1/4,\ c\le11/16$ | $-3/128$ | $5/64$ | 33,796 |
| $[1/2,5/8]$ | $t\le1/4,\ c\ge11/16$ | $-3/256$ | $3/64$ | 18,668 |
| $[1/2,5/8]$ | $t\ge1/4$ | $-3/256$ | $3/64$ | 101,060 |
| $[5/8,3/4]$ | all | $-3/256$ | $13/256$ | 398,636 |
| $[3/4,7/8]$ | all | $0$ | $0$ | 503,516 |
| $[7/8,1]$ | all | $0$ | $0$ | 5,330,352 |

The first four rows have $p$ below $10/13,4/5,4/5,13/16$ respectively.
Thus $p\Delta_2+(1-p)\Delta_0>0$ throughout. At $w=1$ the last row
refers only to the continuous secant calculation, with the theorem
requiring $w<1$.

## Through $7/8$

[low.cpp](low.cpp) works in coordinates $(a,w,c,d,e,t)$. Write $h,W$
for votes three and four, and $v$ for the output magnitude of vote three.
With $X=a^2$, $V=tX$ and $k_h=t(h^2-X)/(1-V)$, the [moment identity](../moment/README.md)
gives
$$
 H_h=E[v^2]=X+\frac{(h^2-X)(1-V)}{4-k_hV}.
$$
The exact conditional score is
$$
 W+H_h/W-E[(v-W)_+^2/W]+\text{expected later gains}.
$$
For $v\le W$ the fourth vote gives $W+v^2/W$. A copy gives $2v$,
which explains the correction. Later gains use the actual fourth output
and stop at a decided majority. Each future active voter of ability $r$
adds $(r-z)^2/r$ to the current expected score at magnitude $z$.
At every copy keep $z$ and advance the favorite's tally.

Specifically [the shared recursion](../q2open/old.hpp) at index 2
returns $(H_h-X)/W$, the negative correction and all later gains,
with their derivatives. Add $W+X/W$ and its derivatives.
The [gain recursion](../u3weak/verify.cpp) differentiates active laws
and includes both one-sided derivatives across copying thresholds.
Path scores are continuous there since the dissent mass vanishes.
The common lead $m$ is passed unchanged to both evaluations.

For a row target $\lambda$ test $F=(1-w)(\Delta_m-\lambda)$.
In $F_w$ use the new derivative in slot 2 minus the old derivative
in slot 3 plus $\lambda$. For a box $B$ and its rounded center $b$
accept only if
$$
 \inf F(b)+\sum_j\inf\big[\partial_jF(B)(B_j-b_j)\big]>0 .
$$
The segment integral proves this test even across copying thresholds.
The box restrictions imply $a<w$ for this argument. In particular
$a_U\le3w_U/4<w_L$ on each slab. For $d\le1/128$ set both final
abilities to $1/128$ in the old score and to zero in the new score.
[Final-pair monotonicity](../sorted_three/pair.md) makes the resulting
difference a lower bound. Here both coordinates are constant, so
their derivative fees are zero.

## At and above $7/8$

[high.cpp](high.cpp) uses coordinates $(a,w,c,d,t)$, bounding over
all $0<e\le d$. Now $K(a,1)\le(1+a)/2\le7/8$, so both orders
are active through vote four, allowing a zero-mass dissent at equality.
Use the [through-four exchange](../t4bca/README.md#prefix-and-gain-through-four)
in the present score units,
$$
 G=1-H_1/w-(1+w)L,\qquad
 L=\frac{4(1-V)}{(4-k_1V)(4-k_wV)} .
$$
For a lower bound evaluate $H_1$ at the largest $X$ and $L$ at the
smallest $X$, using the smallest $t$ for each. The cited monotonicity
proof uses $X\le w^2\le1$, valid on these boxes. Evaluate the resulting
bound at both endpoints of $w$. Its minimum is there by concavity,
since $(1+w)/(4-k_wV)$ is increasing convex and $-H_1/w$ is concave.

For every live history, couple the two signs $i,j$ as in the
[high-fifth secant](../third_high5/README.md#a-single-exchange-above-1316).
The lead is $1+j(1+im)$, so only lead 4 stops. The probability and
magnitude secants use the active laws through four and both product
rules for the path probability. Intersect with direct endpoint
differences if $1-w$ is bounded away from zero. The wider range of
$a$ here still ensures precisely the activity required for those
identities.

Add [the same continuation](../third_high5/high.cpp) starting at
vote five. The input is clipped to $c$ since $c\ge d\ge e$ and a
fifth copy leaves no gain. On each live fifth sign let $p,v$ be the
old path mass and magnitude, $p',v'$ their new values and $J(v)$
the remaining pair gain. With dots denoting secants per unit $1-w$,
the [terminal calculation](../third_high5/README.md#eliminating-the-last-ability)
uses
$$
 \dot{(pJ)}\ge\dot p J(v)+p'\dot v J'(v).
$$
This follows from convexity and uses zero on the copying side $v\ge d$.
The formula and minimization over $e/d$ apply unchanged for both
possible leads since $d\le1/2$ and $e\le d$. The sum must exceed zero
separately for each opening lead.

## Replay

Run `sh n7/q2top/run.sh` from the repository root. The programs
use outward fixed-point arithmetic at scales $2^{26}$ and $2^{24}$
with signed overflow traps. Both trim only by necessary conditions,
including the bounds after the opening, and split closed intervals
with a common integer midpoint. Visit and depth guards fail the run
if exhausted. Total visits were 6,386,028 with maximum depth 33.
The independent [diagnostic](check.py) uses rational state likelihoods,
checking 192 lower-band conditional score differences and derivative
enclosures by secants, and 192 upper-band exchange lower bounds. The
exhaustive interval traversals establish the inequalities.
