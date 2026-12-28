# Strongest third with a sole weak voter in first place

Normalize by $M=a_7$, put $t=M^2$ and use $F=4(\rho-1/2)/M$.
No maximizing order has
$$
 A=(x,y,1,w,c,d,e),\qquad
 0<x\le1/2<\min(y,w,c,d,e),\qquad d>e .
$$
The claim includes all 60 such words. It requires no assumption of
informativeness. The other 60 orders with $d<e$ follow by
[last-pair sorting](../suffix/README.md), since even a maximizing tie
would force a maximizer among the first 60.

## Fixed rivals and score enclosures

By the [position theorem](../third_halves/README.md), optimality requires
$\max(y,w,c,d)>2/3$ as $d>e$. On this region use
[centered comparisons](../q2open/README.md#centered-comparisons)
with a different list of rivals. Sort $y,w,c,d,e$ at the rounded
midpoint as $a,b,f,g,h$, breaking ties by their position in this list.
Try the full seven-vote orders
$$
 (f,g,h,1,b,a,x),\quad (b,g,h,1,f,a,x),\quad
 (b,f,h,1,g,a,x),\quad (f,g,h,1,a,b,x).
$$
The indices of these permutations stay fixed over the entire box.
They need not retain the midpoint ranking. In particular the fourth
rival already has an increasing fifth–sixth pair at the midpoint.

At the midpoint evaluate $F$ by adding to the opening ability the
expected gain $(z-u)_+^2/z$ of each later live vote at magnitude $u$
and ability $z$, with zero gain at $z=0$. For derivative enclosures
apply the following recursions to $F-1$.

* In the [incumbent tree](../q2open/old.hpp), $x/2\le1/4<y$ and the
  strongest always acts at three. For magnitude $u$ after three,
  the conditional score through four is
  $w-1+u^2/w-(u-w)_+^2/w$. Compute $\mathbb E u^2$ from $x^2/4$
  and the expected second and third moment increments. A fourth copy
  leaves magnitude $u$ unchanged. Add the continuation at that
  magnitude on confirmation unless the majority is decided.
* In the [rival tree](../u7xy/README.md#accounting-for-third-vote-copying)
  the first two positions always have high abilities. The second
  is active since the first magnitude is at most $1/2$. The third
  can copy away from the midpoint. Both active and copied branches
  are retained where needed. The fourth is strongest.
* Both trees use the [full stopped continuation](../u3weak/README.md#remaining-gains-and-clipping),
  allowing activity after a fifth or sixth copy and retaining all
  seventh gains. No ordering or upper bound of $1/2$ on the old
  last ability enters the calculation. At switches take the hull
  over feasible branches. Their continuous values and piecewise
  derivatives give the required segment bounds.

Write $D$ for the rival minus incumbent score. In coordinates
$(x,y,w,c,d,e,t)$ match each partial derivative to the original voter.
The seventh partial of the rival belongs to $x$, and the seventh
partial of the incumbent belongs to $e$. For box $B$ with rounded
midpoint $p$, require
$$
 D(p)_L+\sum_i \inf\big((\partial_i D)(B)(B_i-p_i)\big)>0.
$$
Each success certifies a fixed rival for every strict profile in $B$.

## Exchange near the boundary

When $x\ge3/8$ and $w\ge7/8$, the verifier also tests
$B=(x,y,w,1,c,d,e)$. Interpolate the third and fourth abilities
linearly from $A$ to $B$, keeping the scale $M$ fixed. Both moving
abilities lie in $[w,1]$. The first three posterior magnitudes are at
most $1/4,5/8,13/16$, respectively. Indeed a confirmation leaves at
most half the sum of the input magnitude and the acting ability, and a
dissent at most half that ability. Thus the third and fourth voters
are active throughout the segment. The [same tree](../q2open/old.hpp)
encloses position partials of the interpolated score since its formula
uses the actual third and fourth abilities. On the box with both
coordinates in $[w_L,1]$ find bounds for $F_3,F_4$. Integration gives
$
 F(B)-F(A)\ge(1-w)\big[(F_4)_L-(F_3)_U\big].
$
Accept a strictly positive bracket. This also covers boxes meeting
$w=1$ because the theorem concerns strict profiles.

## Traversal

The [verifier](verify.cpp) takes $x,w$ in closed eighths with lower
endpoints $i/8,j/8$, $0\le i\le3,\ 4\le j\le7$. Start the four other
high coordinates in $[1/2,1]$ and $t$ in $[0,1]$. Intersect the
endpoints of $d,e$ with $d\ge e$ and apply the position cutoff.
Try the centered tests from depth three. Unresolved boxes split in a
coordinate of largest adverse derivative term when available, otherwise
a longest side weighted by $(5,7,7,6,6,5,3)$. Both children include
the midpoint. The calculations use integer outward rounding on the
$2^{-26}$ grid with signed overflow traps. Unresolved resource limits abort.

| $i$ | $j=4$ | $j=5$ | $j=6$ | $j=7$ |
|---:|---:|---:|---:|---:|
| 0 | 38907 | 45402 | 95887 | 213299 |
| 1 | 54637 | 58177 | 126087 | 299815 |
| 2 | 96670 | 92900 | 209225 | 589403 |
| 3 | 267649 | 204786 | 522399 | 3231179 |

All 16 panels passed in 6146422 visits with maximum depth 43.
The two tests accepted 3071855 boxes.

Run `sh n7/q1third/run.sh` at the workspace root. Append `i j` to
check one panel. The [independent diagnostics](check.py) use exact
conditional likelihoods for all 60 rank words, 16 fourth or fifth
copying thresholds and eight near-boundary samples. They check 168
directional slopes and 36 third–fourth exchange bounds. The theorem
uses exhaustive interval coverage.
