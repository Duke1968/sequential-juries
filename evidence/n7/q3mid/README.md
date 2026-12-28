# The last strongest-third outsider when three abilities are weak

Write $M=a_7,\ t=M^2$, and divide abilities by $M$. Consider
$$
 3564120=(x,y,1,w,b,c,e),\qquad
 1/2<x<w<y<1,\quad 0<e<b<c\le1/2.
$$
**If ballot five observes on a live history, this order is strictly suboptimal.**
If it never observes, the [copier reduction](../six_positions/seven.md)
already gives a representative in the proposed family whenever this order
maximizes. No strict comparison is claimed for a general copying tie.

## Coverage

For $b\le1/16$ use [the small-voter lemma](../v3bsmall/README.md).
The [earlier panels](../v3b1/README.md) cover $w\le27/32$, $t\ge3/8$,
and $w\le7/8$ with $t\ge1/4$. The [upper panels](../q3top/README.md)
cover $w\ge29/32$ with $t\le3/8$. It remains to cover
$$
 (w,t)\in [27/32,28/32]\times[0,1/4]
 \ \cup\ [28/32,29/32]\times[0,3/8].
$$
In each strip, take $32c$ in $[2,5],[5,8],[8,16]$ separately,
$x,y\in[1/2,1]$, $b\in[1/16,1/2]$ and $e\in[0,1/2]$.

## Comparisons

Use the [history restrictions](../v3b0/README.md#history-restrictions)
before each split. If $b$ copies on all live ties, sorting $c,b,e$ is
weakly beneficial everywhere and strictly beneficial on a live lead
where $b$ observes. Otherwise intersect with the necessary weak bound
on $b$ from the smallest live tied magnitude. Closure only enlarges the
boxes. The proof tests the following fixed alternatives.

1. **$3564210$.** Conditional on the first four ballots, reversing
   $b,c$ can hurt at a tie, while the history where the favorite trails
   can compensate. At a tie with magnitude $r$ write $z=r/b$.
   If $h$ is the trailing magnitude, then $h/b=(h/r)z$. This common
   variable lets one bound the two contributions together by a
   [single quadratic](../q3top/README.md#sorting-the-last-three).
   The test requires $h<r$, with $r$ the smallest tie, and charges
   both other potential tied histories. It discards nonnegative lead
   contributions. If the active branch is uncertain, the test can
   decline the box.
2. **$3465120$.** The [exchange](../q3top/README.md#through-four)
   of ballots two and four uses its unsharpened through-four secant
   plus the derivative bound for all later gains over the entire
   path. At the new endpoint the fourth ballot is active, since its
   incoming magnitude is at most $1/2+3w/8<w$. The [copying
   correction](../q3top/README.md) at the old endpoint
   can only help.
3. **Fallback.** Apply the [earlier comparisons](../v3b1/README.md)
   unchanged. These use the conditional reversal on all histories or
   a centered difference against $2356410,3456210,2456310$.

A positive lower bound ends a box. Otherwise bisect the direction chosen
by the centered comparison or, without such a direction, the largest
weighted width in $(x,y,w,b,c,e,t)$ with weights $(4,4,5,6,5,3,2)$.
Children share the split point. The arithmetic uses outward integer
bounds on the $2^{-26}$ grid with signed overflow traps.

## Replay

Run `sh n7/q3mid/run.sh` from the workspace root. Argument 0 checks
only the two auxiliary bounds after the diagnostics. Arguments 1 to 6
select a single panel by increasing $w$, then increasing $c$. The
[verifier](verify.cpp) also permits 7 to 9 for redundant checks of
$29\le32w\le30$, omitted from the counts.

| Region | Visits | Maximum depth |
|---|---:|---:|
| Trailer bound | 673,523 | 32 |
| Tie bound | 2,036,887 | 33 |
| $27\le32w\le28$ | 4,856,211 | 37 |
| $28\le32w\le29$ | 2,958,036 | 34 |

The 7,814,247 main visits gave 1,035,972 quadratic, 308,903 exchange,
2,300,893 centered and 261,355 conditional reversal successes.
These finite interval traversals are part of the proof. The separate
[rational likelihood checks](check.py) cover 450 conditional bounds and
280 boxes, including the upper region and near-equal abilities. They
are diagnostics.
