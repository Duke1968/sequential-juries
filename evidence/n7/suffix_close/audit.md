# Independent check of the two-suffix extension

I reviewed the [proof](README.md), [traversal](verify.cpp), shared
[tie secants](../suffix_ordered/verify.cpp) and both [small-opening
checks](small.cpp). I found no mathematical or interval-coverage defect.
This review did not repeat the large traversals.

* At \(R\le3/4\) the dissent denominator exceeds \(254/169>3/2\)
  in the strict domain. Using \(1-R\le r-1/8\) gives \(s/b\le14/27\).
  For \(R>3/4\) use \(D>6/5\). The polynomial at the two worst
  endpoints \(14/27,5/14\) exceeds \(4/5,9/10\), respectively.
* Jensen applies because the supporting slopes are positive above
  \(9/16\), well above \((2+t)/8\). On the copying tie, the bound
  \(x^3\ge3x-2\) leaves a linear upper bound with endpoint values
  \(2v_*,D-v_*\). The code multiplies these by \(k(1-a)/8\) before
  taking the maximum. Thus the correction and its truncation have
  the required sign.
* At a leader-favored 3–1 history the logarithmic derivative starts
  with \(d/[x(x-d)]\ge9/7\), leaving more than \(1/2\) after its
  scale penalty. In (4) only the first split tie can consume a credit.
  The other informative ties exceed \(9/16\) strictly. The ordering
  of the multipliers permits the stated interpolation.
* In the tie secant the exact final term is
  \(4L+(V-L)_+^2/V\). Expanding gives the subtraction
  \(-(L-V)_+^2/V\) used by the code. It is unnecessary on first
  confirmation, where a live second dissent leaves bias below \(7/16\).
  Threshold equality requires zero correction. At a clipping join
  the divided differences of \(L\) and \(L/Y'\) have the same clipped
  lower endpoint because the initial \(Y'\) is one.
* I checked the opposite endpoints in clipped ratios, the squared-scale
  cuts, both closed children at bisection, and the shared boundaries
  of the credit steps. The small-opening boxes cap the opening and
  tail abilities in their actual order. The unrestricted upper bound
  and the stopped five-ballot lower bound use opposite scale endpoints.
