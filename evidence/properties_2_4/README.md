# Counterexamples to Properties 2–4

Each condition fails separately. The other two hold at the unique optimum in each of the first three examples. A fourth example violates all three simultaneously when Property 4 refers to the upper subsequence. All ranks and positions here start at one.

For each row put $a_i=\epsilon c_i+i\epsilon^2$, with $c_i=L$ for $i\le m$ and $c_i=H$ otherwise. The result holds for all sufficiently small $\epsilon>0$.

| Failed | $n$ | $m$ | $(L,H)$ | Unique optimum |
|---|---:|---:|---|---|
| 2 | 11 | 9 | (45,73) | 5 8 9 10 7 11 6 4 3 2 1 |
| 3 | 9 | 6 | (1,7) | 3 6 7 8 9 4 5 2 1 |
| 4 | 11 | 9 | (1,3) | 5 7 9 10 11 6 8 4 3 2 1 |
| 2,3,4 | 15 | 14 | (23,47) | 4 10 11 12 14 13 15 2 8 9 7 6 5 3 1 |

* **2.** The descent $10,7$ precedes 11. A [separate construction](../peak_bound/README.md) forces the strongest voter past $k+1$ for every $k\ge1000$.
* **3.** Rank 4 separates rank 5 from ranks 6–9.
* **4.** Ranks 6–11 form a block. The rise $6,8$ follows 11 inside it.
* **Joint example.** The descent $14,13$ precedes 15. Rank 2 splits the upper group. Its subsequence after 15 is $8,9$.

The [symbolic proof](symbolic.md) uses exact rational arithmetic. [Explicit rational profiles](explicit.md) give independently certified open regions, with a different nine-voter example. Every winner here ends in rank 1. Together with the separate nine-voter counterexample to Property 1, this shows that each property can fail while all three others hold.

## Reproduction

Use Python 3.10+ with its standard library in this directory.

```sh
python3 -B exact.py
python3 -B independent/forward.py
python3 -B verify.py
python3 -B independent/run_odds.py
python3 -B audit.py
```

Compare the [exact](evidence/exact.txt), [forward](evidence/forward.txt), [posterior](evidence/primary.txt) and [odds](evidence/independent.txt) transcripts. The last uses zero-based ranks. Both proofs use finite computer-assisted comparisons. No floating-point calculation enters either certificate.

The [cross-check](evidence/audit.txt) matches all 209 symbolic scores, 46 winning derivatives, four pairs of ability bands and the corresponding winners.
