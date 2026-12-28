# Necessity on a band around the cutoff

Keep the first six entries of each of the four [cutoff profiles](sharp_regions.md) fixed. Let $C=a_7/a_6$. If $|C-3/2|\le10^{-10}$, only $a_7$ changes, by at most $r=a_6\,10^{-10}$. Strict order, interiority and all six half-ability decisions persist.

The [exact evaluator](likelihood.md) gives the following strict lower bounds for the winner's advantage over every other word, in units of $10^{-12}$.

| Winner | Bound | Weak count |
|---|---:|---:|
| 3456210 | 5,252,551 | 4 |
| 2456310 | 69,914,717 | 3 |
| 2356410 | 1,532,573 | 3 |
| 3456120 | 38,891 | 5 |

With the [local Lipschitz bound](neighborhoods.md), each advantage falls by at most $2Lr$, where $L=7/4+\sum_{i=0}^6(22-3i)/(8a_{i+1})$. [Rational checks](cutoff_exact.py) verify all 20,160 scores and that each displayed lower bound exceeds the corresponding loss. Thus any fixed list covering a single such ratio must contain these four orders. Whether four suffice below the cutoff remains a distinct question.
