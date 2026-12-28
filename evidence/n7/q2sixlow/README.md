# Two weak voters at five and seven, strongest third, $w\le7/8$

Let $M=a_7$, $t=M^2$, and normalize abilities by $M$. Consider
$$
 A=(x,y,1,w,a,c,e),\qquad
 1/2<x,y,w,c<1,\quad 0<a,e\le1/2,\quad w\le7/8.
$$
**If ballot five observes its signal on a live history, $A$ is
strictly suboptimal.** If it always copies in an optimum, use
[the six-list theorem](../six_positions/seven.md).

## Necessary restrictions

The [position theorem](../third_halves/README.md) requires
$\max(x,y,w,c)>2/3$. If $a<e$, [suffix necessity](../suffix_all/README.md)
requires $15e<7a+8c$ and a live tie of magnitude below $a$. For
$e<a$ the same tie condition holds. Otherwise
[sorting to $c,a,e$](../suffix/README.md) weakly improves every tie
and every $3$–$1$ history, strictly on a $3$–$1$ history where $a$
observes.

Let $K(v,h)=(h+v)/(2+tv(h-v))$ on activity. After an opening
split write $m=K(-x/2,y)$, $s=K(m,1)$ and $d=K(-m,1)$. Since
$0<d<1/2<s$, tied paths yield magnitudes $K(-d,w)$ and, if $s<w$,
$K(-s,w)$. After opening agreement a tie requires fourth confirmation,
leaving at least $w/2$. Hence $a$ must exceed
$$
 \begin{cases}
 K(-s,w)&s<w,\\
 K(-d,w)&s\ge w.
 \end{cases}
$$
Use the corresponding weak cut when a box proves $s\le w$ or $s\ge w$.
The first bound is zero at equality, where the dissent has zero
probability. Use no such cut on straddling boxes.

## Direct comparison

Apply [the stopped bound](../third_pair/README.md#remaining-boxes).
Raise $e$ on $A$ to its upper endpoint by monotonicity of the last
gain. Use the unstopped upper bound less a lower bound on unused
gains from stopping. For rivals sort the original interval endpoints
separately and lower-bound rank prefixes
$3456,345621,245631,235641,346521$. Additional ballots give
nonnegative gains. This test alone covers $a<1/16$ after the cuts.

## Centered comparison

On boxes with $a\ge1/16$, let $u,v,z,h$ be $x,y,w,c$ ordered by
midpoint, ties broken by original position. Put $L=\max(a,e)$,
$D=\min(a,e)$. Test these fixed permutations throughout the box
$$
\begin{array}{lll}
 (v,z,h,1,u,L,D), & (u,v,h,1,z,L,D), & (u,z,h,1,v,L,D),\\
 (x,y,w,1,a,c,e), & (u,v,z,1,h,L,D),\\
 (v,z,1,h,u,L,D), & (u,v,1,h,z,L,D), & (u,z,1,h,v,L,D),\\
 (x,y,1,w,c,L,D).
\end{array}
$$
Use the last four only if their fourth voter is at least $7/8$
throughout the box.

At the rounded midpoint evaluate $4(\rho-1/2)/M$ directly by
[the stopped gain recursion](../core/README.md). The first ballot
contributes its ability. Each further live vote of ability $b$ at
magnitude $v$ adds $(b-v)_+^2/b$ weighted by its history probability.
For derivatives use the [strongest-fourth tree](../u7xy/README.md)
or the [strongest-third tree](../q2open/old.hpp), both through seven.
The derivative computations omit the additive constant one.
Ballot two is active since every second voter exceeds half. With
strongest fourth, take the hull at possible third copying.

When the strongest is third let $Z$ be the resulting magnitude
and $W$ the fourth ability. The through-four expression is
$$
 W-1+\mathbb E[Z^2]/W-\mathbb E[(Z-W)_+^2]/W.
$$
Use [the second-moment derivatives](../v3third/acb.md#changes-of-prefix).
At a fourth copy, propagate $Z$ with the favorite's lead increased
by one before evaluating any remaining gains. This continuation
has derivative in $Z$ but no direct dependence on $W$. Add the
copying correction $-(Z-W)^2/W$ with derivatives $-2p$ and $p(2+p)$
in $Z,W$, where $p=(Z-W)/W$. In $A$ a copy can only follow third
confirmation since third dissent leaves at most $1/2<w$. Thus if
the path remains live, voter five also copies and settles the
majority. Later gains vanish on the copying branch, consistently
with the full recursion.

For a score difference $F$ of rival minus incumbent on box $Q$ with
rounded midpoint $p$, require
$$
 \inf F(p)+\sum_i\inf[(Q_i-p_i)\partial_iF(Q)]>0 .
$$
Use the original voter coordinates and the separate scale derivative
in $t$. Integration of the continuous piecewise rational scores
along segments from $p$ proves this bound. Intervals enclose the
one-sided derivatives on each piece. In these tests only the last
voter can approach zero, where its gain has bounded slopes.

## Reproduction

Run `sh n7/q2sixlow/run.sh` from the repository root. Optional
arguments $j,m,p$ select a single product.

* $j=4,5,6$ uses $j\le8w\le j+1$.
* $m=0,1$ imposes $e\le a$ or $a\le e$, respectively.
* $p=0,1$ uses $a\in[0,1/16]$ or $a\in[1/16,1/2]$ respectively.

Start $x,y,c\in[1/2,1]$, $e\in[0,1/2]$ and $t\in[0,1]$.
The [driver](verify.cpp) contracts the order, spacing and history
restrictions, rounding outwards. From depth six try the direct and,
when applicable, centered comparisons. Bisect a longest side weighted
by $(6,6,7,5,5,1,2)$ in $(x,y,w,a,c,e,t)$. If the best adjusted
centered margin has a positive midpoint bound, prefer its largest
adverse term among bisectable coordinates. Children share the rounded
midpoint. Arithmetic uses outward intervals on the $2^{-26}$ grid
and signed overflow traps. Resource guards fail explicitly.

| Fifth ability | Visits | Maximum depth |
|---|---:|---:|
| $[0,1/16]$ | 2,272,895 | 26 |
| $[1/16,1/2]$ | 6,082,256 | 30 |

[Exact joint-likelihood diagnostics](check.py) checked 196 boxes
including fourth copying thresholds and 308 directional secants.
