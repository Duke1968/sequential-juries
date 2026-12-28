# Strongest fourth with a weak last voter and decreasing opening

Let $M$ be the maximum ability and $t=M^2$. In units of $M$, consider
$$
 A=(x,y,z,1,c,d,e),\qquad 1/2<y<x<1,\qquad
 1/2<z,c,d<1,\qquad 0<e\le1/2.
$$

**Claim.** At least one fixed order beats $A$ strictly. This removes
60 words when exactly one voter lies at or below half the maximum,
the maximum is fourth and the weakest voter is last. There is no
condition on $c$ versus $d$ or on the voting history, and the argument
includes copying thresholds.

## Reversing the opening

Use the [opening exchange](../seven_fourinc/exchange.md) with $r=y/x$,
$T=tx^2$. The old and new pairs are $(1,r)$ and $(r,1)$ in units of
$x$, both active since $1/2\le r<1$. In these units write $Q,P$ for
the agreement probabilities, $V,U$ for agreement magnitudes and $f,a$
for split magnitudes, old and new respectively. A dot denotes new minus
old divided by $1-r$.

Use $2(\rho-1/2)/M$ units for this test. With $H$ the [moment after
vote three](../moment/README.md) from squared magnitude in units of
$M$, put $s=H'_+(x^2 V^2)$ and $g=H'_+(x^2 f^2)$. The map $H$
continues by the identity above $z^2$. The convex supporting lines
and [opening moment inequality](../six_fourinc/moment.md) give the
following lower bound on the through-four secant,
$$
 \frac{x^2}{2}\left[
 s\frac{1+r}{16}\left(1-\frac{T(1+(1-T)r^2)}4\right)
 -(s-g)(1-Q)(a+f)\dot f
 \right].
$$
To check the split weight, put $R(B)=H(B)-sB$ and abbreviate
$R_b=R(x^2 b^2)$. Then $R_V$ is minimal. The contribution beyond
the linear term is half of
$$
 P(R_U-R_V)+(Q-P)(R_a-R_V)+(1-Q)(R_a-R_f).
$$
The first two terms are nonnegative since $P\le Q$. Use slope $g-s$
at the old split in the last term, giving the displayed bound after
division by $1-r$.

For the exact later gains propagate [weighted paths](../seven_first/paths.md)
through $z,1,c,d,e$ in units of $M$, adding the weighted gain
$(h-v)_+^2/(2h)$ only at $c,d,e$. At votes three and four the preceding
calculation already accounts for the expected magnitude. The strongest
voter cannot require a correction for inputs above ability, even if
vote three copies. Keep the true suffix order and stop at quota four.
The implementation uses [the existing reversal function](../u7yx/verify.cpp)
with $y/x$ clipped to $[1/2,1]$ before outward conversion from the
$2^{-26}$ grid to $2^{-24}$. Accept if the total lower bound is positive.

## Centered comparisons

On a closed box $B$ with coordinates $(x,y,z,t,c,d,e)$ use its
componentwise midpoint rounded down to the $2^{-26}$ grid. Sort
$x,y,z,c,d$ at this midpoint as $a,b,f,g,h$ in increasing order,
breaking ties by original position. Try the four orders
$$
 (f,g,h,1,b,a,e),\quad (b,g,h,1,f,a,e),\quad
 (b,f,h,1,g,a,e),\quad (f,g,h,1,a,b,e).
$$
At the midpoint $p$ compute the exact model by interval arithmetic,
in units $4(\rho-1/2)/M$. For a current magnitude $v$ and ability
$k$, add $(k-v)_+^2/k$ plus expected subsequent gains on undetermined
paths. Start with the first ability and its output magnitude equal
to half that ability. A copy retains the magnitude and advances the
favorite's tally. Use the rival giving the largest positive lower
bound on its score advantage $F(p)$ and fix that permutation on the
entire box. If no bound is positive this test fails.

Invoke the [differentiated recursion](../u7xy/README.md#accounting-for-third-vote-copying)
separately on each order. Every second voter stays active throughout
the box since the first magnitude is at most $1/2$. A third vote can
copy. The recursion uses the conditional squared-magnitude increment
up to that threshold and zero increment above it. The through-four
score is one plus the expected squared magnitude after three. Past
four it adds expected gains with the true final ability in both orders.
This works even when the midpoint sorting changes inside the box.
The recursion takes the hull of one-sided derivatives across copy
thresholds, where the confirming child has unchanged magnitude and
dissent mass tends to zero.

Pull the two gradients back by voter, retaining both the derivative
in $t$ and the derivative in $e$. Accept only for
$$
 \inf F(p)+\sum_i\inf\big[\partial_i F(B)(B_i-p_i)\big]>0 .
$$
Integrating along the segment from $p$ proves strict improvement.
The two comparisons can choose different rivals on different boxes.
Every rival is chosen before any votes are observed.

## Coverage and replay

[verify.cpp](verify.cpp) initializes each high voter in $[1/2,1]$,
$e$ in $[0,1/2]$ and $t$ in $[0,1]$. Panel $(m,j)$ uses $j\le8x\le j+1$ for $j=4,5,6,7$ and $c\ge d$ for $m=0$ or $c\le d$ for $m=1$.
Intersect with those order relations and $y\le x$. Try the centered
test from depth 5 and the reversal from depth 12. Bisect the coordinate
with largest positive centered penalty when available, otherwise a
longest side weighted by $(7,8,6,3,7,7,1)$. Children share the common
midpoint. Depth and visit guards fail the proof if exceeded.

Run `sh n7/q1open/run.sh` from the repository root, appending
`m j` for a single panel. Compilation uses C++17 and signed
overflow traps. The [independent diagnostics](check.py) compare 280
exact rational joint-likelihood evaluations against centered score
differences, derivative enclosures by secants, and the lower bounds
on opening exchanges. These include segments at third-voter copying
thresholds. The theorem relies on the interval traversals.

| Mode | Panel | Visits | Depth | Centered | Reversal |
|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 451,051 | 25 | 158,483 | 67,043 |
| 1 | 5 | 1,740,907 | 29 | 557,872 | 312,582 |
| 1 | 6 | 2,475,433 | 30 | 743,580 | 494,137 |
| 1 | 7 | 1,944,813 | 30 | 592,500 | 379,907 |
| 0 | 4 | 2,722,987 | 29 | 937,391 | 424,103 |
| 0 | 5 | 6,028,043 | 29 | 1,489,687 | 1,524,335 |
| 0 | 6 | 4,383,613 | 28 | 954,296 | 1,237,511 |
| 0 | 7 | 2,635,643 | 30 | 605,144 | 712,678 |
| all | all | 22,382,490 | 30 | 6,038,953 | 5,152,296 |
