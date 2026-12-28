# Search below the 27-voter bound

**No new global witness.** [The common-knot algorithm](folding.md) evaluates a fixed heterogeneous order at zero scale in polynomial arithmetic time. It also gives exact one-sided derivatives at activation thresholds. The common denominator for all permutations at the root is \(D 2^{n(n+3)/2}\prod_i A_i\), so one can compare integer numerators.

## Global challengers

Two 25-voter searches used a high voter \(I=1+2^{-18}\), repeated \(H=1\), and all other abilities on the 1/64 mesh. The zero-scale candidate words were \(ABCEFGH^7IFA^{10}\) and \(ABCEFGH^7IFJA^9\). The first challenge exchanged slots 13 and 14. The second removed the first voter and reinserted it at the end, shifting the strongest to slot 13.

| Candidate | Trials | Beat first challenge | Beat both |
|---|---:|---:|---:|
| Repeated weak tail | 80,640 | 15,967 | 0 |
| Additional distinct terminal voter allowed | 65,600 | 17,892 | 0 |

These are floating-point screens. For each best compromise under the stated program objective, the separate integer evaluator verified losses to both challengers. In the first case the two score deficits were approximately \(1.83\cdot10^{-8}\) and \(4.59\cdot10^{-6}\). In the second they were \(1.78\cdot10^{-8}\) and \(4.32\cdot10^{-6}\).

## Reproduction

After the project gate, use this directory on macOS. The exact Python calculation needs only the standard library. The search uses NumPy and SciPy.

```sh
py=../../../.venv/bin/python3
"$py" -B exact.py
for name in dp
do
  c++ -std=c++17 -dynamiclib -fPIC -march=native -O3 -ffast-math -isystem "$(xcrun --show-sdk-path)/usr/include/c++/v1" "$name.cpp" -o "$name.so"
done
for name in grid grid2
do
  "$py" -B "$name.py" > "$name.log"
done
"$py" -B confirm.py
```

The optimizer logs label an apparent violation of the tested early comparisons as [FAIL]. No finite grid, sampled derivative or restricted competitor set certifies a minimum.
