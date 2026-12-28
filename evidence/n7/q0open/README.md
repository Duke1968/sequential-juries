# The opening increases when the strongest voter is fourth and all are high

Divide abilities by the maximum $M$ and write $t=M^2$.
Consider a fixed order
$$
 (x,y,z,1,c,d,e),\qquad
 1/2< y<x<1,\quad 1/2<z<1,\quad 1/2<e<\min(c,d)<\max(c,d)<1 .
$$

**Claim.** A fixed rival strictly improves the probability of a correct
majority. This excludes $6!/(2\cdot3)=120$ words. Combined with
[the fixed-prefix restriction](../positions/final_three.md), a fully
informative optimum with strongest fourth therefore has $x<y$. The
comparison itself allows copying on any branch.

## Extension to a high seventh voter

Use the [one-weak comparison](../q1open/README.md), retaining the true
seventh ability. Its two tests require the following checks.

1. The reversal $(y,x,z,1,c,d,e)$ uses $r=y/x\in[1/2,1)$. The
   through-four lower bound on the gain divided by $1-r$ depends
   only on $x,r,z,t$. In the [weighted recursion](../seven_first/paths.md)
   the final vote, when reached at a live tie, contributes
   $g_e(v)=(e-v)_+^2/(2e)$ in posterior magnitude units. Its secant
   between $u,v$ uses
   $-[(e-u)_++(e-v)_+]/(2e)$ if both inputs are active. For $u<e<v$ it is
   $-(e-u)^2/[2e(v-u)]$, and it vanishes if both copy. The slope
   becomes less negative as either magnitude increases, and more
   negative as $e$ increases. Thus [the endpoint bounds](../six_front/verify.cpp)
   and the product rule for path masses hold through $e=1$. The lower bound imposes no upper
   cutoff at $1/2$.
2. At the rounded box center, sort just $(x,y,z,c,d)$ as
   $a,b,f,g,h$. Try
   $$
   (f,g,h,1,b,a,e),\quad (b,g,h,1,f,a,e),\quad
   (b,f,h,1,g,a,e),\quad (f,g,h,1,a,b,e).
   $$
   Hold the candidate with largest positive lower bound at the
   center fixed throughout the box. The second vote is active in
   every ordering and the third vote may copy. At votes five and six
   the new order may have a voter weaker than $e$. The
   [derivative recursion](../u3weak/verify.cpp) passes the unchanged
   magnitude to the next vote on copying. It discards all remaining
   gains only at quota or when the magnitude is at least every
   remaining ability. Thus the final voter can still observe after a
   sixth copy. In score units $4(\rho-1/2)/M$ the live terminal gain
   is $2g_e(v)$ with derivatives $-2b$ in $v$ and $b(2-b)$ in $e$,
   where $b=(1-v/e)_+$. These remain valid over the enlarged range.
   Use both derivatives, including the seventh coordinate of each
   score. All other terms and the segment bound are exactly those of
   [the centered comparison](../q1open/README.md#centered-comparisons).

Only a strictly positive lower bound accepts a box. The two comparisons
allow different rivals for different profiles. None uses future votes
in selecting an order.

## Verification

The [driver](verify.cpp) imports the tests from
[the original code](../q1open/verify.cpp). Use coordinates
$(x,y,z,t,c,d,e)$ with $t\in[0,1]$ and all abilities in $[1/2,1]$.
Panel $(m,j)$ imposes $j\le8x\le j+1$, with $j=4,5,6,7$. Intersect
with $y\le x$ and $e\le c,d$, restricting $c\ge d$ in mode 0 or
$c\le d$ in mode 1. Start centered tests at depth 5 and opening
reversals at depth 12. Split on the largest positive centered cost if
available, otherwise on a longest side weighted by $(7,8,6,3,7,7,3)$.
Closed children share their midpoint. Arithmetic rounds outward on
the $2^{-26}$ grid and the reversal uses the $2^{-24}$ grid after
outward conversion. Excessive visits, depth and signed overflow all
fail the run.

Run `sh n7/q0open/run.sh` from the repository root, optionally
appending `m j` for a single panel. The [rational diagnostics](check.py)
use joint likelihoods for 252 score differences, gradient secants and
reversal lower bounds. They include a third-voter copying switch and
rivals with a stronger seventh voter than either predecessor. The
interval traversals supply the proof.

| Mode | Panel | Visits | Depth | Centered | Reversal |
|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 1,293,639 | 27 | 480,134 | 166,686 |
| 0 | 5 | 4,470,109 | 29 | 1,189,695 | 1,045,360 |
| 0 | 6 | 4,321,879 | 29 | 984,886 | 1,176,054 |
| 0 | 7 | 3,179,279 | 34 | 699,131 | 890,509 |
| 1 | 4 | 352,713 | 25 | 136,773 | 39,584 |
| 1 | 5 | 1,730,389 | 28 | 576,509 | 288,686 |
| 1 | 6 | 2,853,697 | 30 | 864,956 | 561,893 |
| 1 | 7 | 2,616,849 | 31 | 784,536 | 523,889 |
| all | all | 20,818,554 | 34 | 5,716,620 | 4,692,661 |
