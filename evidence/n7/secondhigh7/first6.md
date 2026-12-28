# Three increasing openings with the strongest third and rank two first

In units of $M$, with $t=M^2$, let
$$
 A=(x,y,1,w,c,d,e),\qquad
 0<e<c,\quad 1/2<c<x<d<w<1,\quad x<y<1.
$$
A fixed rival beats $A$ strictly. This eliminates $2365140$, $2465130$,
$2564130$ whether the last voter lies above half the maximum or not.

The [proof](first6.cpp) uses three comparisons on boxes with coordinates
$(x,y,w,c,d,e,t)$.

* **Suffix sorting.** Use the [strongest-third conditional sum](third.md)
  with $b=c/d$. The additional bound $w<d$ in that result restricts
  its traversal only. The signed history calculations use no such
  comparison, and all fourth copies remain accounted for. Here each
  box must pass its own weighted sum test before this comparison can
  accept. At a wide box or a failed numerical guard try another test
  or subdivide.
* **Centered rivals.** Use $4(\rho-1/2)/M$ units. At the rounded box
  midpoint sort the roles $y,w,d$ as $a,b,h$ and try
  $$
  (a,b,h,1,x,c,e),\quad (x,b,h,1,a,c,e),\quad
  (x,a,h,1,b,c,e),\quad (a,b,h,1,c,x,e).
  $$
  These correspond to the four strongest-fourth candidates when
  sorted at the actual profile. Hold a single permutation fixed
  throughout the box even if the relative ranks change. Evaluate the
  [actual final vote and the gain recursion](../q1open/README.md#centered-comparisons)
  for each midpoint advantage. For the largest positive lower bound
  use the [strongest-third derivative](../q2open/old.hpp) for the
  incumbent and the [strongest-fourth derivative](../u7xy/verify.cpp)
  for the rival. Both second votes stay active since all five of the
  nonmaximal abilities in the first six exceed half. The third vote
  can copy in the rival. The fourth can copy in $A$, in which case the
  recursion preserves the true magnitude, advances the tally and
  continues with any remaining gains. Use the derivative hull across
  all threshold crossings, where the two limiting scores agree.
  Match each derivative by voter, including $e$, and by scale. If
  $F$ denotes the chosen score difference, require
  $$
  \inf F(p)+\sum_i\inf[\partial_i F(B)(B_i-p_i)]>0
  $$
  for the midpoint $p$ and box $B$. Integration along the segment
  proves strict improvement.
* **First–sixth exchange.** Put $x+s$ first and $d-s$ sixth for
  $0\le s\le d-x$. Enclose both moving abilities by $[x_L,d_U]$.
  The second still receives at most $1/2$ and the third is strongest.
  Use the same strongest-third derivative with a true fourth-copy
  continuation on this larger box. If the first derivative's lower
  endpoint exceeds the sixth derivative's upper endpoint, integrate
  their difference along the path to get a strict gain. The exchange
  endpoint is a permutation. Intermediate points are used only to
  bound the score difference.

## Replay

Run `sh n7/secondhigh7/first6.sh` at the repository root, optionally
appending $j$ for a single panel. Initialize the five high coordinates
in $[1/2,1]$ and $e,t$ in $[0,1]$. Use the stated order inequalities
and $j\le8w\le j+1$. Try the centered test from depth 6, suffix sorting
from depth 8 and the exchange from depth 9. Bisect on the largest
positive centered penalty where possible, otherwise a longest side
weighted by $(5,6,7,4,6,2,3)$. Closed children share the midpoint.
The verifier uses outward rounding on the $2^{-26}$ grid and signed
overflow traps. Resource limits abort the run if exhausted.

| Panel | Visits | Depth | Exchange | Sorting | Centered |
|---:|---:|---:|---:|---:|---:|
| 4 | 54,181 | 20 | 463 | 1,190 | 25,438 |
| 5 | 158,913 | 22 | 1,156 | 4,990 | 73,311 |
| 6 | 833,575 | 27 | 3,794 | 70,010 | 342,984 |
| 7 | 11,070,565 | 39 | 948,931 | 1,976,558 | 2,609,794 |
| Total | 12,117,234 | 39 | 954,344 | 2,052,748 | 3,051,527 |

The [diagnostic](first6_check.py) compares 252 exact likelihood
calculations against the midpoint advantage, derivative intervals by
secants, the first–sixth rate bound and positive suffix tests. These
include nearly equal exchanging voters and copied fourth votes. The
proof depends on the interval traversal.
