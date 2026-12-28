# Six strict five-observation witnesses

Each displayed word uniquely maximizes the quota-four score $V_4$
over all 120 orders of the five indicated voters. Ranks start at 2.
Let $D$ be the winning margin and $G$ the improvement over the best
posterior decision after any four of the five voters in any order.
A table entry $N$ for either gap certifies $N<10^{12}\,\mathrm{gap}<N+1$.

| Winner | Increasing abilities | Best rival | $D$ | $G$ |
|---|---|---|---:|---:|
| 34562 | $(7,10,11,12,13)/19$ | 24563 | 561305601 | 3404310049 |
| 24563 | $(2,3,4,5,6)/60$ | 34562 | 22542265 | 222138689 |
| 23564 | $(5,14,15,16,17)/510$ | 34652 | 23915 | 73411026 |
| 34652 | $(3,11,12,13,14)/56$ | 34562 | 6453365 | 182266433 |
| 35642 | $(1,16,17,18,20)/200$ | 24563 | 852316 | 6193008 |
| 45632 | $(1,249,250,254,316)/948$ | 35642 | 686 | 13962 |

**Seven voters.** Add ranks $0,1$ of abilities $(1,2)/10^{10}$.
In every row the [weak-pair test](../pair/README.md) gives
$m>6\cdot10^{-6}$ and $(B_4-B_3)/L>5\cdot10^{-10}$.
Hence every maximizing order preserves the displayed strong order.
The complete sets of maximizers are as follows.

* In the first three rows append either $01$ or $10$.
* For $34652$ append either tail, or use $3465021$ or $3465120$.
* For $35642$ and $45632$ keep the first four and permute the last three
  ranks freely, including the two weak voters.

All 22 extensions have **exactly five informative voters**. Both weak
voters copy, and each strong voter has a live positive-probability history
on which its signal can change its ballot. This count concerns voter
positions across histories.

**Reproduction.** Run `python3 -B n7/five_last/witnesses.py`.
The [rational check](witnesses.py) compares the posterior-gain
recursion with independent integration of both state likelihoods on
all 720 five-vote instances. It also tests all ordered four-voter
prefixes, evaluates the weak-pair conditions, enumerates the optimal
insertions and checks every winning extension by direct likelihoods.
These examples establish necessity of each word for a fixed list of
candidate orders. They do not establish sufficiency.
