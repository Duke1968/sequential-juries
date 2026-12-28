# An eighth necessary order and scale reversals

**Counterexample to the original seven candidates.** At $(56,57,58,137,177,178,192)/1127$, the unique global maximizer is $3465120$. Its reliability advantage over every other order exceeds $3442347079268745359/2^{90}$. This combines the strongest voter in position three with an increasing fifth and sixth pair. Ranks in all order strings start at zero.

## A large ratio at which ADO loses

At $(3697,3796,3797,3798,3799,3800,9348)/13111$, the ratio $a_7/a_6=123/50$. The unique optimum is $3456120$, and its advantage over every rival exceeds $48897975958317062/2^{90}$. The [sharp ratio proof](../critical/README.md) now identifies the supremum of ratios where ADO fails. This example concerns the suffix and does not exclude a lower threshold for the opening $3456$.

## Five distinct changes on one ray

Set $a=(76,77,78,164,212,213,226)/d$. In each column the winner is unique among all 5,040 orders. Common ability scale increases left to right.

| $d$ | 7533 | 3900 | 1594 | 830 | 247 | 244 |
|---|---|---|---|---|---|---|
| Winner | 2356410 | 3465120 | 3465210 | 3456210 | 3456120 | 3456210 |

There are at least **five distinct scales with tied maxima** along this ray. Each fixed-order reliability is continuous by the [posterior continuity bound](../regimes/neighborhoods.md). A unique maximizer persists in a neighborhood. Hence each open interval of scales between successive columns must contain a tie at the maximum by connectedness. The table makes no assumption about intermediate orders.

In particular the ADO optimality region on this ray is disconnected. Even the pairwise difference $\rho(3456210)-\rho(3456120)$ changes sign at least twice, by the last three columns. Thus the [single crossing near equal abilities](../regimes/cluster.md) does not extend to all ratios.

## Reproduction and evidence

Run `sh n7/adversarial/run.sh` from the workspace root. Each row of [the exact certificate](certificates.csv) gives a full maximizing set. The last column divided by $2^{90}$ is a strict lower bound on the gap from that set to every omitted permutation. One further example has five pairwise disjoint maximizing sets with several ties, on the ray $(4,5,6,1076,1077,1088,1367)/d$.

The [verifier](verify.py) evaluates every permutation with the [integer gain scorer](../core/README.md). It subtracts 35 integer units from the difference between the smallest listed score and the largest omitted score. Every resulting lower bound is strictly positive. The verifier checks exact equality of listed winners and independently integrates signal tails for them and the highest-scoring omitted order. These are finite computer-assisted results.

For the optional search use `sh n7/search/build.sh` then `sh n7/adversarial/run.sh --search`. The discovery run sampled five million profiles with several nearly equal ranks and tested perturbations of the best previous candidate. A search over integer ratios then produced the scale reversals. The follow-up runs screen fifteen million more near-tie profiles, clustered weak triples and posterior thresholds. These are floating-point diagnostics. No sufficiency claim follows from them.
