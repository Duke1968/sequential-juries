# Forty-four representatives with four weak voters

Suppose $2a_4\le M=a_7<2a_5$. Digits are zero-based ranks. Let $w=a_5/M$, $H=a_6/M$, $i,j\in\{0,1,2,3\}$ distinct and $a<b<c$ the unused ranks after the prefix.

| Prefix | Suffix | Restriction | Count |
|---|---|---|---:|
| $i465$ | $cba,bca$ | $w>2/3,\ H>13/16$ | 8 |
| $i564$ | $cba,bca$ | $w>13/16$ | 8 |
| $i456$ | $cba,bca$ | $i\in\{2,3\}$ | 4 |
| $ij56,ij46$ | $cba$ | | 24 |

**Theorem.** This table attains the unrestricted maximum and contains every maximizing order with seven informative ballots. The [two-score theorem](../r4small/README.md) and [ratio theorem](../four_close/README.md) sharpen it on subdomains.

**Proof.** Start from [60 representatives](../sixty/README.md). With the strongest third, [the second and fourth thresholds](../r4third/README.md) give the first two rows. The [opening comparison](../r4first/README.md) excludes $i=0,1$ before $456$. With two weak opening voters, [promoting the sixth voter or sorting](../r4middle/README.md) excludes informative $ij56$ with suffix $bca$. For copier optima the [six-list theorem](../six_positions/seven.md) still supplies every optimal informative subsequence. Its $4563210$ is excluded by the weak fourth voter, and both third-place thresholds apply to any winning representative.

The [next reduction](../nineteen/README.md) removes 25 more representatives. For $2456130$, [examples](rivals.md) explain why two different comparisons are needed. The [earlier checks](../r4small/checks.md) remain valid for this larger table.
