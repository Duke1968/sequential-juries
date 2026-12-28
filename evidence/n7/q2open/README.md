# Two weak voters, decreasing opening and strongest third

Let $M=a_7$, $t=M^2$ and divide abilities by $M$. Under the strict-domain
hypotheses, no maximizing order has the form
$$
 A=(x,y,1,w,c,d,e),\qquad
 \tfrac12<y<x<1,\quad \tfrac12<w,c<1,\quad 0<e<d\le\tfrac12.
$$
This excludes `3264510`, `3265410`, `4263510`, `4265310`, `4362510`, `4365210`, `5263410`, `5264310`, `5362410`, `5364210`, `5462310`, `5463210`.
By the [position theorem](../third_halves/README.md) assume
$\max(x,w,c)>2/3$. The remaining comparison is computer assisted.

## Opening reversal

For $r=y/x$, use the [opening estimate](../v3third/README.md)
on $x,r,w,c,d,e,t$. It bounds
$$
 \frac{2[\rho(y,x,1,w,c,d,e)-\rho(A)]}{M(1-r)}
$$
from below. Both second voters are active since $r>1/2$, and
the strongest is active in either order. The estimate through four
uses only these ballots. Its [remaining path terms](../seven_first/paths.md)
use $0<h\le1$ for each subsequent ability $h$ and the two third-vote
mass-to-magnitude bounds. They apply unchanged to $c>1/2$. In particular,
a copied fourth need not preclude fifth-vote gains. The secant recursion
continues on confirmation with unchanged magnitude until the majority
is reached. Use the interval test even on boxes meeting $r=1$, claiming
the strict win only for $r<1$.

## Centered comparisons

Sort $x,y,w,c$ at the midpoint as $a,b,f,h$, breaking ties by their
position in this list. Try the following orders, each fixed throughout
the box.
$$
 (b,f,h,1,a,d,e),\quad (a,f,h,1,b,d,e),\quad
 (a,b,h,1,f,d,e),\quad (a,b,f,1,h,d,e).
$$
For $d\le1/16$, first raise both final abilities of $A$ to $1/16$ by
[final-pair monotonicity](../sorted_three/pair.md). Set both final
abilities of the rivals to zero by dropping their nonnegative gains.
These substitutions apply only in the centered test.

Use $F=4(\rho-1/2)/M$. At the midpoint, evaluate $F$ by adding to the
opening ability the expected gain $(z-u)_+^2/z$ at all later live
votes of ability $z$ facing magnitude $u$. A zero ability gives zero
gain. For derivatives, work with $F-1$.

* The [rival tree](../u7xy/README.md#accounting-for-third-vote-copying)
  permits a third copy, including when the midpoint sorting does not
  hold elsewhere in the box. The second is active since the opening
  magnitude is at most $1/2$. The strongest is active.
* For the incumbent [old.hpp](old.hpp) uses the
  [through-four calculation](../v3third/acb.md) with an extra continuation.
  Given magnitude $u$ after the third, the conditional through-four
  score in these units is
  $w-1+u^2/w-(u-w)_+^2/w$. Compute $\mathbb E u^2$ by adding the
  expected second and third moment increments to $x^2/4$. Differentiate
  including every occurrence of $w$.
* Apply the [remaining gains](../u3weak/README.md#remaining-gains-and-clipping)
  from vote four on $u\le w$, using only votes five through seven as gain
  terms. On $u\ge w$ the correction $-(u-w)^2/w$ contributes derivatives
  $-2p$ and $p(2+p)$ in $u,w$, respectively, with $p=(u-w)/w$.
  **Also add** the continuation from the fifth voter at unchanged $u$
  and margin $m+1$ toward the favorite if its incoming margin was $m$.
  Include its derivative in $u$ and all other variable arguments.
  The continuation has no further $w$ dependence at fixed $u$. Stop
  when either side reaches four. The branch values agree at $u=w$,
  so the hull of the two derivative bounds covers crossings.

In the coordinate order $x,y,w,c,d,e,t$, let $B$ be the box and $p$
its midpoint rounded down. Match each partial derivative to its original
coordinate. For the rival minus incumbent difference $D$ require
$$
 D(p)_L+\sum_j\inf\bigl((\partial_j D)(B)(B_j-p_j)\bigr)>0 .
$$
Use zero displacements for fixed $d,e$. Continuity and piecewise smoothness
justify integration along the segment from the midpoint to each profile.

## Verification

The [driver](verify.cpp) covers $x,w$ in closed eighths indexed $i,j=4,\ldots,7$,
with $y,c\in[1/2,1]$, $t\in[0,1]$ and $d,e\in[0,1/2]$. Split at
$d=1/16$. Intersect each box with the endpoint consequences of
$x\ge y$ and $d\ge e$, and discard it when $\max(x,w,c)\le2/3$
throughout. After three subdivisions try reversal first and then
the four centered comparisons. Unresolved boxes split in a coordinate
of large derivative loss when available, otherwise by weighted widths
with weights $(8,8,8,6,3,2,4)$. Both children include the midpoint.
Use outward-rounded fixed-point arithmetic, converting the centered
grid $2^{-26}$ to the reversal grid $2^{-24}$ with outward rounding,
and trap signed overflow. Resource limits abort on unresolved boxes.

| $i$ | $j=4$ | $j=5$ | $j=6$ | $j=7$ |
|---:|---:|---:|---:|---:|
| 4 | 24533 | 29086 | 86278 | 336860 |
| 5 | 229415 | 127135 | 260822 | 1028140 |
| 6 | 348140 | 172932 | 378702 | 1038734 |
| 7 | 319716 | 153762 | 242594 | 673214 |

All 16 panels passed in 5450063 visits with maximum depth 27.
Reversal accepted 1160293 boxes and centered comparisons accepted 1562448.

Replay with `sh n7/q2open/run.sh` from the workspace root. Append
`i j` for one slab. The [independent diagnostics](check.py) compare
the score enclosures and opening secants against exact likelihoods
on 64 boxes. They also compare 128 directional slopes with derivative
enclosures, including eight boxes touching a fourth-vote threshold
where the fifth voter can still be informative. The interval proof uses
exhaustive subdivision, independently of these diagnostic samples.
