# Nineteen representatives for exactly four weak voters

Assume $2a_4\le M=a_7<2a_5$. Digits index abilities from zero. The table attains the maximum, includes all winners with seven informative voters and represents every optimal informative subsequence. Every representative increases up to the strongest voter.

| Prefix or order | Completions | Count |
|---|---|---:|
| $2456310,3456210,3456120$ | complete | 3 |
| $ij46,ij56$ with $0\le i<j\le3$ | unused ranks in decreasing order | 12 |
| $2465310,2465130,3465210,3465120$ | only if $16a_6>13M$ and $3a_5>2M$ | 4 |

**Proof.** Start from [44 representatives](../fortyfour/README.md).

* **Strongest fourth.** [Sorting or promotion](../r4last/README.md) removes $2456130$. For $13a_6\ge8M$, [opening reversal or a direct comparison](../s4two/README.md) eliminates all 12 decreasing weak opening pairs among informative orders. Below that threshold the [ratio theorem](../four_close/README.md) forces increasing openings.
* **Strongest third.** The [first-voter comparison](../s4third/README.md) removes eight orders opening with 0 or 1. For 2 and 3, [ordering the high neighbors](../s4swap/README.md) removes the four $i564$ orders. The [thresholds](../r4third/README.md) apply to the surviving $i465$.
* **Copiers.** Of the [six representatives](../six_positions/seven.md), $4563210$ violates the fourth-voter restriction and $3564210$ loses strictly by the high-neighbor comparison. The other four appear whenever eligible. The [selector](../core/select_order.py) restores all [interleavings](../six_all/slots.md).

The [two-score theorem](../r4small/README.md) sharpens this bound. Six of the proposed eight occur here. The 13 outsiders at this stage are $2465310,2465130$ and the second row except $2356410$. The proof uses computer-assisted bounds. [Independent scans](check.py) test both values and all ties. The [six-order theorem](../four_weak/README.md) eliminates all 13.
