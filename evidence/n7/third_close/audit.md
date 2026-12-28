# Independent audit of strongest third at \(13/8\)

**Finding.** No gap found in the comparison or the interval enclosure.
The conclusion depends on the integer certificate.

- Sorting the old pair and prepending rank 2 or 3 gives a triple
  coordinatewise dominated by the corresponding proposed triple after
  sorting, even with a duplicated rank. Checked all 60 rank comparisons.
- Enumerated all 64 sign histories with the first vote positive.
  Every comparator gain counted is live. For dissent by the strongest
  voter, the penalties capture exactly the gains after stopping. After
  \(P+\), both later gains disappear. After \(P--,Q-+,Q++\), only the
  last disappears. Zero-mass dissent may be discarded.
- The unrestricted tree uses raised abilities and zero scale. Penalties
  instead use the original intervals. The optional chord test bounds
  the product by a quadratic with nonpositive derivative at its left
  endpoint. Upper rounding of both chord heights preserves domination.
- The three initial boxes exhaust the possible unit ranks. Closed
  subdivision preserves all threshold equalities. Sorting interval
  endpoints bounds each order statistic. The original last pair may
  be sorted weakly before the strict comparison.
- Independent diagnostics passed 20,160 rival comparisons and 59
  exact cross-checks. In the below-range example the alternative
  comparator strictly beats the third-place rival.
- Recompiled with Clang C++17, optimization and signed overflow traps.
  The certificate passed 23,348,657 boxes at maximum depth 44,
  matching the reported coverage.
