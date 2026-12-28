# Independent audit of the six-position exclusion

I reviewed the [verifier](verify.cpp), its shared arithmetic and the
applicability of the prior results. I found no defect. I did not repeat
the full traversal.

* [Ranks](../ranks/README.md) puts the weakest retained voter in the
  first three if the omitted voter is stronger. The strongest two
  therefore remain, and [the tie criterion](../sixstrong/split.md)
  gives \(h<a<d/2\). The [insertion theorem and its ratio corollary](../sixinsertion/curvature.md)
  exclude \(d<\min(b,c)\) and \(d<c,\ b\ge7d/8\).
  Consequently the enumerator starts with \(3\cdot5!\) lists and
  removes one third, leaving 235 plus five individual lists.
* Above the [informative-position cutoff](../single/informative.md)
  the desired conclusion already holds. The rounded lower endpoint
  \(8/13\) for the second-largest retained ability covers the complement
  in units of the strongest. The [position filter](../positions/README.md)
  uses the inclusive \(6/5\) bound. Free copying at the second-voter
  threshold is incompatible with six informative positions.
* For \(c<d\), write \(x=c/d,\ z=r/d,\ t=d^2\) at an active tie.
  If \((3-4t)z^2>1\), the [two-observation comparison](../twofold/README.md#two-observations-after-a-tied-tally)
  has positive cleared margin. For its clipped branch,
  \(t<1/2,\ z>1/\sqrt3\) and
  \[
   s=K_t(-z,1)\le(1-z)/(2-2t)
     <2z^2(1-z)/(1+z^2)<z^2.
  \]
  Thus \(xs<z^2\) and the same logarithmic derivative test applies.
  Otherwise the code retains the tie, including equality. The positive
  \(c\)-confirmation and \(d\)-dissent path ends at 3–3, so the
  omitted voter copies only if \(a\le K(-K(r,c),d)\) in physical
  units. The code takes an upper bound over all possible witnesses.
* The reachability flags may include branches with zero lower mass.
  The loss deduction instead uses lower reach probabilities and counts
  each stopped path once. Tightening the first upper ability after
  obtaining the deduction preserves that lower bound. The comparison
  lists use only their first five voters and subtract a possible
  fifth gain on four-vote unanimity. The scale axis is restored before
  bisection and both closed children retain the midpoint.
