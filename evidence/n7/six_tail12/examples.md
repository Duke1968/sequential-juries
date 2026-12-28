# Exact witnesses

The [diagnostics](check.py) exhaust all 720 six-vote permutations at each profile. Ranks start at one.

| Numerators | Denominator | All winners | Informative ranks |
|---|---:|---|---|
| $2,12,85,86,87,100$ | 270 | $356412,356421$ | $23456$ |
| $1,2,8350,8436,9176,10000$ | 170000 | $456312,456321$ | $3456$ |
| $34,67,83511,84356,91762,100000$ | 1715000 | $456312,456321$ | $23456$ |

At $(134,166,745,772,887,1000)/10000$, both $356412$ and $456312$ use all six signals and each beats its own reversal and $345621$. The unique winner is $245631$.

The same script checks the reversal formulas on 408 active tied histories and both insertion estimates on 120 profiles by exact likelihood integration. These tests are separate from the continuum certificate.
