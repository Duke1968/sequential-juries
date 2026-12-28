# Eight necessary orders

**Every fixed family attaining the seven-voter optimum throughout the strict domain contains at least these eight permutations.** Each wins strictly at the given vector, so continuity gives an open winning region. Digits denote increasing ranks from 0. Classes with only tied wins may exist. Sufficiency of the eight remains open.

| Winner | Ability numerators | Denominator | Runner-up |
|---|---|---:|---|
| 3456210 | 1, 6, 7, 10, 11, 12, 13 | 19 | 2456310 |
| 2456310 | 1, 2, 3, 4, 5, 6, 7 | 13 | 3456210 |
| 2356410 | 1, 8, 9, 13, 14, 15, 16 | 25 | 2456310 |
| 3456120 | 18, 19, 20, 30, 49, 52, 53 | 57 | 3456210 |
| 3465210 | 2, 3, 4, 12, 14, 15, 16 | 62 | 3456210 |
| 3564210 | 10, 13, 14, 104, 105, 106, 118 | 1237 | 3465210 |
| 4563210 | 4, 5, 6, 1076, 1077, 1088, 1367 | 4222 | 3564201 and 3564210 |
| 3465120 | 56, 57, 58, 137, 177, 178, 192 | 1127 | 3465210 |

The fourth row excludes a universal bitonic rule. The final four exclude compulsory placement of the strongest voter fourth. The seventh row has an exact second-place tie. The [eighth witness](../adversarial/README.md) refutes sufficiency of the original seven.

## Exact finite evidence

Run `sh n7/search/run.sh` from the project root with Python, NumPy and a C++17 compiler. The test uses [the exact oracle](../core/exact.py). It computes a lower integer for each reliability times $2^{90}$, with an error below 35. Indeed the number of live histories for the successive gain terms, identifying the first vote by symmetry, is at most $1,1,2,4,7,10,10$. The lower bounds subtract at most one unit per term by flooring. The gap numerators in [gaps.csv](gaps.csv) subtract 35 from the difference of the best and second-best integers. Every entry is positive. The test also compares the top two orders with direct joint-state likelihoods and checks all 40,320 C++ evaluations against the integer enclosures to within $10^{-14}$ in reliability. Only integer enclosures and rational identities support the strict winner claims.

## Diagnostic search

Run `sh n7/search/run.sh --search` to repeat the searches. The C++ scorer normalizes bias and abilities by maximum ability, shares prefixes through vote five, and evaluates both orders for the last two voters at once. The first vote fixes the sign by symmetry. Each live branch tracks the magnitude of the posterior bias, the probability mass and the lead of the posterior favorite. The value increment at a vote of normalized ability $b$ and bias magnitude $m$ is $(b-m)_+^2/(4b)$. All search comparisons here use double precision.

- [counts.csv](counts.csv) records the 50,000-vector full scan. Inputs include coalescing ranks, small scale, nearly equal strong abilities and points near half-ability thresholds. Of these, 13,426 have a top-two normalized margin at most $10^{-12}$. The best of the original seven never trails the numerical maximum by more than that tolerance.
- `hunt.py` targets 84 rivals by differential evolution against the first five winners. This finds 3564210. `corner.py` screens 1,350,000 top-cluster points against 20 additional rivals, yielding 4563210. Both procedures use full scans to evaluate promising points.
- `follow.py` compares 63 permutations on 1,589,142 perturbations of the original seven witnesses. It missed the eighth strict winner. This restricted search supplies no universal exclusion.

Use `probe.py` and `refine.py` for local numerical experiments. The compact integer witnesses are stored separately in [witnesses.csv](witnesses.csv).
