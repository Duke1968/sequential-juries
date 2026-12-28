# Six orders when exactly four abilities are at most half the maximum

Let $M=a_7$ with $2a_4\le M<2a_5$. In the [seven-voter model](../README.md),
$$
 \max_{\pi\in S_7}\rho(\pi)
 =\max_{\pi\in L}\rho(\pi),\qquad
 L=\{3456210,2456310,2356410,3456120,3465210,3465120\}.
$$
Omit the last two if $16a_6\le13M$ or $3a_5\le2M$. The [small-ability regions](../r4small/README.md) require only the first two. The proof is computer-assisted.

## Elimination

Start from the [nineteen representatives](../nineteen/README.md). For $13a_6\le8M$ the [four-order theorem](../four_close/README.md) suffices. Otherwise divide by $M$.

| Outside representatives | Count | Strict elimination |
|---|---:|---|
| $2465310,2465130$ | 2 | Swap positions three and four with the [descending](../t4cba/README.md) or [middle-first](../t4bca/README.md) suffix. Both [high-voter thresholds](../r4third/README.md) hold at any putative optimum. |
| $ij46$ or $ij56$, unused ranks decreasing, $ij\in\{01,02,12,03,13\}$ | 10 | The sixth voter exceeds the first. [Promote or replace the opening](../t4weak/README.md). |
| $2346510$ | 1 | The sixth voter is below the first. Use [three rivals](../t4zc/README.md) above the small-opening cutoff. The [simple exchange](../sixty/reversal.md) can lose. |

The other $ij56$ order is $2356410$. Every exclusion exhibits a better fixed order.

## Ties and coverage

The [initial table](../sixty/README.md) uses a corrected suffix argument. After $++--$, copying by the first remaining voter can still leave a negative comparison. The [paired-history estimate](../t4leader/README.md) handles a high third voter. A [direct comparison](../t4y/README.md) handles a high second voter. Neither relies on the previous zero claim.

The nineteen-order reduction represents every optimal informative subsequence. The new exclusions are strict, including the allowed copying equalities. Consequently $L$ retains every winner with seven informative voters and a representative for every remaining subsequence. [Slot expansion](../six_all/slots.md) recovers all interleavings. The [selector](../core/select_order.py) applies the rank conditions only in the regional search.

Run `python3 -B n7/four_weak/check.py` for 130 full scans, including 81 profiles with ties. The [audit](check.py) constructs the rank set by elimination, screens all 5,040 orders at 103 bits, resolves contenders exactly, checks winners by joint likelihood, and compares all informative subsequences and all restored ties. These diagnostics supplement the exhaustive bounds. Replay the new comparisons with

```sh
sh n7/q4suffix/run.sh
sh n7/t4leader/run.sh
sh n7/t4y/run.sh
sh n7/t4bca/run.sh
sh n7/t4cba/run.sh
sh n7/t4weak/run.sh
sh n7/t4zc/run.sh
```

Together with the [four-order theorem for at least five weak voters](../half_four/README.md), this proves eight-order sufficiency whenever $2a_4\le M$. The open case has $2a_4>M$, $13a_6>8M$ and $B_7>B_6$.
