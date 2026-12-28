# Weak voters in the opening

The [boundary theorem](boundary.md) and [exact selector](small_rule.py) cover every fixed top quadruple when the three lowest abilities are sufficiently small, including benchmark ties and exact copying thresholds. The [insertion theorem](insertion.md) determines all optimizers when the top four have a unique benchmark winner with a copying final voter after unanimity and three sufficiently weak voters. Its proof is analytical. The [exact tests](verify.py) use rational arithmetic to check examples. Run `sh n7/weak_search/run.sh` from the project root.

## Diagnostic search over all alternative orders

Run `sh n7/weak_search/run.sh --search` with a C++17 compiler. The [proposal generator](optimize.cpp) uses the [floating-point scorer](../search/scan.cpp). It searches for an alternative fixed order beating the [eight known candidates](../README.md). It minimizes the maximum candidate advantage by differential evolution in either ability coordinates or logarithms of adjacent gaps, with a positive floor on those gaps. Some runs normalize each pairwise difference by the sum of absolute ability differences across the seven positions, plus a small regularizer. This reduces the attraction of uninformative near-ties where two orders coincide in the limit.

| Rival set | Orders | Runs per order | Population | Generations |
|---|---:|---:|---:|---:|
| Selected weak openings with strongest pair third and fourth | 42 | 24 | 128 | 160 |
| At least one bottom-two voter among the first four | 2,160 | 4 | 56 | 92 |
| Neither bottom-two voter among the first four, excluding known candidates | 352 | 8 | 80 | 120 |

The latter two groups partition all 2,512 rivals with a decreasing final pair. The first is a subset of the second. The runs found no excess above $10^{-13}$ in reliability divided by the maximum ability. This evidence does not settle whether the eight candidates suffice. Any apparent excess requires exact verification, including cases where several maximizing orders tie.
