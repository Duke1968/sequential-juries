# Unit promotion at the two adjacent ratio ranges

**One incorrect equality in [unit_below §4](../unit_below/README.md)
requires a one-sided reading.** With $\delta=1-q>0$, $s=(x-y)/\delta\ge0$,
$A=(O-N)/\delta$ and $z=e-x>0$, the terminal difference is
$$
 \frac{O g(e,x)-N g(e,y)}{\delta}
 =\frac{A z^2-2Ns z-Ns(x-y)}{4e}.
$$
The original display $z[(A-2Ns)z-Ns(x-y)]/(4e)$ exceeds this by
$Ns(1-z)(2z+x-y)/(4e)\ge0$. For example, $O=N=1$,
$x=q=1/2,\ y=1/4,\ e=3/4$ give $-1/8$ and $-1/32$.
This distinguishes the two algebraic expressions. The **upper bound**
used by [sixth.cpp](../unit_below/sixth.cpp) 54–61 remains valid.
For $e\le x$ the difference is nonpositive. Otherwise apply
$z\le1-x$, $z/e\le1-x$ and take a positive part. [unit_close §2](../unit_close/README.md)
already uses the exact identity.

[Independent checker](unit_cuts.py) passed with
`.venv/bin/python3 -B n7/audit/unit_cuts.py`.
It verifies secant and excess identities, cap assignments, vote
tallies and 3370 exact conditional comparisons against selected
compiled bounds, including copy equality. Probes complement the
required continuum replays.

## Inputs and cases

Use $p=a_6,\ t=p^2,\ C=a_7/p$. In units of $p$ write
$x,y,q,C$ for the prefix, $M=\max(x,y)$.
[Position](../positions/README.md) supplies fourth place where needed.
Use [ordered](../ordered/README.md) for $C\ge2$.
For $7/4\le C\le2$ use [small_open](../small_open/README.md) and
[middle_below/copy](../middle_below/copy.md). For $13/8\le C\le7/4$
use [small_close](../small_close/README.md) and
[middle_close/copy](../middle_close/copy.md).
These give $\max(M,q)>5/8$ and $q>v=K(x/2,y)\ge M/2$ in either
orientation. If $y\le x/2$, $v=x/2$ with certainty. Otherwise the
split magnitude $m\le\min(v,1/2)$. Thus $q>5/16,\ v\le3/4$.
No ordered-pair theorem for the same ratio is needed.

By [suffix](suffix_base.md), sort the final pair, putting an unplaced
unit at five or six. In $c,1,e$ move to fully decreasing order
whenever $c$ copies on every tie. On 3–1 the descending suffix
dominates for either posterior sign. On ties it dominates exactly
as needed for both $c<e$ and $c>e$ by the first-copy test.
A sorted replacement of a maximizer is still maximizing.

* For $C\ge7/4$ every fourth output is at least $(C-7/8)/2\ge7/16$.
* At lower ratios, an agreement tie needs a fourth confirmation,
  giving at least $C/2$. After a split the minimum tied output is
  $K(-K(m,q),C)$. Hence sixth position needs $c$ strictly above
  the cutoff using $\min(v,1/2)$ on agreement and $m$ on split.
  This cutoff is at least $(13/8-3/4)/2=7/16$. On relative signs
  $(+,-)$ the actual old input to $c$ is no larger than this cutoff.
  Replacing $q$ by 1 reduces it further. Both fifth ballots are
  active, justifying the forced case in unit_close/sixth 74,103.
* For $1,d,e$ the lower-ratio fifth exchange uses the floor on $M$
  from small_close. Triple or Low gives $15/32$, Triple or High
  gives $5/8$ when $q\le5/8$ or $t\ge1/5$. Stopped or High gives
  $5/8$ for $q\ge9/10,\ d\ge7/10$, and Sharp gives $3/4$ for
  $q\ge19/20,\ d\ge4/5,\ t\ge3/10$. The inequalities on $M$
  are strict. The asymmetric cut also imposes $y>7/10$ or $x>3/8$
  when $q\ge9/10,\ d\ge7/10$.

## Secants, seams and upper bounds

The same proposed order is used for both opening outcomes.
In $4C[(\rho-1/2)/p-C/4]$ the through-four improvement per $\delta$
is bounded below by $(1+q)(1-tu^2)/4$ for opening magnitude $u$,
by the checked moment derivative. For suffix cost subtract new
from old instead. The script verifies the vote-three and four
probability, weight and magnitude formulas in unit_below §2.
In particular the $K$-secant numerator is
$2(1-tC^2)+t(C+b)(C+b')\ge0$. The magnitude before $C$ is at most
$7/8$, so $3(7/8)^2<C^2$ and $K_1(-u,C)\le1/2$ there.
The third gain in magnitude per $\delta$ is at most
$2/[2-.38(3/4)(7/4)]^2<1$. Thus $[k]\le1$ at the first suffix
input. If $k\ge1$ the entire old suffix contributes zero. At an
uncertain boundary take the maximum with zero.

Starting with the current favorite positive, the positive tally
after signs $i,j$ relative to the successive favorites is
$1+\mathbf1_{\rm agree}+\mathbf1_{i>0}+\mathbf1_{ij>0}$.
Only agreement $++$ stops. Ties retain both fifth outcomes then
sixth dissent. A 3–1 retains fifth confirmation for agreement
$+-$ and fifth dissent otherwise, then sixth confirmation. Direct
tally enumeration checks the masks in all four files.

The implementation of §3 in unit_below/sixth 63–118, unit_close/sixth
29–85 and unit_close/fifth 21–83 uses both factorizations of each
product secant. Taking the smaller upper endpoint is valid. For
old and new incoming magnitudes $x,y$, abilities $b,c$, let
$h=[b]\in\{0,1\},\,s=[x]$. The script verifies the active formulas
for $D,K,P$ and gain. With two copies only the confirming magnitude
changes. With old-only activity the gap secant is in $[0,h-s]$ and
requires $s<h$. With new-only activity it lies in $[h-s,0]$ and
requires $s>h$. Strict activity and closed copying therefore cover
equality, even for zero-mass dissent. Omitting a new-only dissent
can only increase the bound. When $q_{\rm hi}<1$ the direct gap
quotient tightens the ranges. With $q_{\rm hi}=1$ no such division
occurs. The negative sentinel precedes a maximum over exhaustive
cases and cannot lower a feasible bound.

At sixth, the unrestricted sign fallback for the last gain uses
the decreasing magnitude derivative in absolute value, maximized
at the old input if the old input is smaller. The sharper formula
on $[\ell,h]$ bounds $Az-2Ns$ by the larger endpoint value $J$,
drops $-Ns(x-y)$ and uses opposite bounds on $z/e$ for $J_+$ and
$(-J)_+$. A negative deduction is possible only when $\ell>x$.
Dropping it for $\ell=0$ is safe. [unit_close/sixth](../unit_close/sixth.cpp)
115–127 tries the old estimate first, then covers the closed cells
cut at $7/8,15/16$.

At fifth, [unit_below/fifth](../unit_below/fifth.cpp) 52–116
eliminates $e\le d$. For the retained sign $\sigma$,
$U=g(d,x)+P(\sigma x,d)g(e,K(\sigma x,d))$ vanishes above $d$.
A supporting line with slope $\alpha$, intercept $\gamma$ for the
last gain contributes curvature $(\alpha-3t\sigma x\gamma)/(2d)$.
For confirmation $\alpha+1/2\ge x/(2d)\ge3tx\gamma$ and for
dissent $\alpha\ge-1/2$. Thus $U''\ge1/(4d)$ on $[0,d)$.
At the inner copying boundary first derivatives match. At $d$
the left slope is nonpositive since the value goes to zero.
For $x<d$,
$$
 (d-x)/(4d)\le U/(d-x)\le9/32 .
$$
For the upper bound put $e=d$. The checked dissent expression
increases with $D(-x,d)$ up to 2, then with $(d-x)/d$ up to one.
The confirmation upper estimate $(1-z)/4+(1+2z/5)^2/32$ decreases
on $0\le z=x/d\le1$. For $s\ge0$ compare adjacent slopes after
subtracting $x^2/(8d)$ to obtain line 60. For $s<0$ the absolute
slope is bounded by $13/20$ using the dissent formula and the
confirmation slope at zero. Above $7/8$ the dissent terms cost
at most $1/16+1/8$, while confirmation uses $K_1\le(1+.38)/2$.
This covers the shared rough routine at both scales, including
the optional cap by the entire old gain. Twelve crossing slices
when $q_{\rm hi}>15/16$ use upward-rounded widths covering the range.

[unit_close/fifth](../unit_close/fifth.cpp) 86–146 separately
propagates the paired secants through $d,d$ when $d_{\rm lo}>0$.
Old input at least $d$ implies zero old gain through both remaining
positions. Otherwise tighten $d$ upward as needed, retain zero at
a possible copying seam and use the sharper terminal estimate.
The $e/d$ cells cover $[0,1]$. Eight crossing subdivisions when
enabled and $q_{\rm hi}>63/64$ share boundaries. A positive lower
agreement margin is checked separately. For a split, $a=x/2<y$
gives odds at least $v/m$ by the exact $D$ ratio. Furthermore
$v+m\ge y$ and $(v-a)/m\ge1-t(a^2+ay)\ge1-3t/4$.
For $M>L$ this implies
$$
 v\ge\max\{m,\min(L-m,L/2+(1-3t/4)m)\}.
$$
Use the analogous asymmetric bound as well. Lines 177–212 accept
a nonnegative split margin $B$, or require $vA>m(-B)_+$ on every
agreement subinterval. An empty feasible range is harmless. Earlier
returns on large debt or depth limits only defer to outer splitting.

## Arithmetic and coverage

Signed scale $2^{24}$, negative remainder floors, negated ceilings,
positive denominators, four-corner products and signed overflow
traps in both run.sh files. For active $K,P$ vary incoming magnitude
first on the true physical domain. In particular for an upper
dissent magnitude lower the input before raising ability and scale.
This avoids using input monotonicity at an enlarged $tC^2>1$ corner.
The check $x_{\rm hi}>b_{\rm lo}$ allows zero dissent lower bound
in a crossing box. For conditional agreement slices the lower
ability may fall below the lower input. Then the confirming formula
at this corner is at most the lower input by $tx^2<1$, and the
dissent probability lower is clipped to zero. A strict positive lower bound on the gain certifies the exchange.

The roots have $q\ge5/16$, $u\le3/4$ on agreement or $1/2$ on
split, $d\in[0,1]$ or $c\in[7/16,1]$, and the appropriate ratio
interval. The scale covers $16/49$ by $21/64$ or $64/169$ rounded
up and is intersected with $tC^2\le1$. Splits share the midpoint.
For the close fifth test the no-argument driver runs agreement then
the five joint $d$ cells with endpoints $(0,12,13,14,15,16)/16$.
All size/depth guards fail on undecided leaves. Central full01
unit_below produced 57970, 606817, 92349, 1055606 leaves, maximum
depth 42. The unit_close replay remained outstanding at this review.

## Small-opening certificates feeding these cuts

* [small_open/verify.py](../small_open/verify.py) uses exact rational
  arithmetic and $t=0$ for the unrestricted upper value. Immediately
  before $C$ the magnitude is at most $35/64$, so both outputs
  exceed $1/2$. Multiplying future gain by input gives a decreasing
  function there by the chord to one. Thus lower $C$ to $7/4$.
  If rank 4 occurs early, cap it at $\min(H,5/8)$ and the other two
  at $\min(R,5/8)$, leaving suffix caps $1,R,R$. Otherwise use
  three copies of the latter opening cap and suffix $1,H,R$.
  Lines 34–37 cover all orientations with decreasing last pair.
  Lower ADO through four uses moment slope $27/40$ twice. Only
  ordered-empty cells or strict gaps close, with both halves of
  each rational split. Central sym01 reported 77 rectangles, depth
  20, minimum gap $209705331/6871947673600$.
* [small_close/verify.cpp](../small_close/verify.cpp) uses the lower
  basis, dissent extra gain and tail recursion reviewed in
  [five_lift](five_lift.md). The upper score can round each prior
  up before the complete unrestricted remainder by even convexity.
  For a lower child $j<1/2$ the factor $kG(k)$ is bounded by
  $G(j)/(4(1-j))$ via the chord and $k(1-k)\le1/4$. Above $1/2$
  use $jG(j)$. The code keeps both signs.
* Triple tries all locations of the largest two nonunit ranks
  and all descending-last-pair suffixes. For Low and High, $z>M$
  and $d>e$ give exactly five cap patterns. If also $d>M$ three
  remain, as needed for Sharp, Stopped and Asymmetric. The script
  enumerates them using the third largest nonunit rank for the
  remaining caps. Asymmetric treats both orientations. Third
  forces $h\ge C/2$ in the suffix. Outside gives
  $h>(8C-4)/19\ge9/19>15/32$, again in the suffix. These last
  two rows need no unit promotion.
* Sharp deducts a sixth-vote gain after three agreements, dissent
  by $C$ and dissent by 1. This history has stopped. The script
  verifies the rational bounds on both dissent magnitudes,
  probabilities and the strict gain above $1/640$. Stopped first
  raises only the last ability to its cap, valid by the terminal
  gain formula. Lines 46–76 partition the lesser opening at
  $1/2,19/32$ with both orientations. Bounds on two confirmations
  then the two dissents use monotonicity at the indicated endpoints.
  If the upper fourth magnitude reaches 1, no deduction is taken.
  Otherwise multiply lower probability factors by the sixth gain
  and seventh gain following sixth dissent, with the same raised
  terminal ability as in the upper score. Zero-mass copies contribute
  nothing. All cuts round toward the enlarged domain. A positive
  integer gap of one unit suffices.
* The distinct joint-tie calculation requires the ordered prefix
  **after** these cuts. Given the [joint](../weakfive/joint.md)
  condition $8C\ge4+2h+17r$, $y=h$ forces all suffixes to copy.
  For $y\le r$, fourth magnitudes are at least
  $i=(C-1/2-3r/8)/2\ge r+(h-r)/8$.
  For $h-r\le r/16$ only unanimity then dissent can add gain,
  at most $(h-r)^2$ since $h$ alone can initiate learning.
  The squared second-coordinate slope
  $(3-t)(1-t/4)/16-25t/512$ exceeds $.129$ even at $64/169$.
  This more than compensates. Otherwise $h>17r/16$ and only
  $h>i$ needs checking. Lines 134–157 use $r\le10/19$ and
  $h>9/16-3r/16$ in the close range, then the same upper estimate
  on $r,r,1,C,h,r,r$. Both children are compulsory.
  Central full01/small_close reported 1353 joint boxes and
  319, 1378, 1204, 1673, 8562, 35847, 10051, 10262 boxes in row
  order. These source checks cover the numerical inputs to the
  promotion argument separately from the upstream position and
  copy proofs.
