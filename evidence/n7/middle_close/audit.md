# Independent audit of the unit-second exchange

**Result.** I found no defect in [unit.md](unit.md), [signs.py](signs.py)
or [unit.cpp](unit.cpp) for the new range \(13/8\le C\le7/4\).
The upper range uses the earlier exchange.

- **Opening.** Re-expanding the signed ballot probabilities gives the
  four mass and magnitude secants in `path`. The coefficient substitutions
  cover the closed box by continuity. At \(w=K(v,1)\) the old dissent
  has zero mass. Sorting at \(c=k_0\) is valid because the first suffix
  voter copies at every old tie.
- **Ties.** The endpoint argument for the stronger slope uses
  \(1+3y-(1+y)^2=y(1-y)\). At the copying join \(k=c\) convexity
  follows from the tangent intercept of \(M_*\) at \(c\) being at most
  \(M_*(0)\). The downward knots of the joint hinge sum are covered
  by \(j_E,j_D\) and the endpoints. In `joint`, the assignment at
  \(j_E\) can overwrite the initial zero. If the resulting upper
  endpoint after all comparisons is negative, every interior candidate
  and both endpoints are nonpositive. The final positive part is then
  a safe upper bound. Otherwise the stated curvature deduction applies.
- **Other histories.** The two logarithmic bounds give factors
  \(1.5\) and \(1.74\), the latter only for \(t\le1/10\).
  In `credit` the correction for negative \(\Lambda\) uses the upper
  ratio \(1/(2c)\). For \(f=0\) only the new gain is needed.
  The bonus uses \(d>R\), while \(d=R\) is covered by the first-term
  bound. The maximum in `prove` accounts for both possibilities.
- **Arithmetic.** The six initial closed boxes cover the domain after
  the zero-gain shortcut. Threshold clipping, the two-sided checks at
  \(j_D=1\), the guard on division by \(1-w\), and outward rounding
  at scale \(2^{24}\) preserve coverage. The runner enables overflow traps.

Both verification gates passed. I reran `check.py` and `signs.py`,
including 180 exact unit-second comparisons and coefficient counts
240, 240 and 9,504. I reviewed the C++ traversal without rerunning it.
