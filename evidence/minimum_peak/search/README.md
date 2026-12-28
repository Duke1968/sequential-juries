# Discovery and a failed shortening

[Tier search](tier.cpp) fixes a quota, up to three nonunit voters of at most two abilities, and a block of equally strong voters. Effective length varies from quota plus one to the full size. At shorter lengths, stop at the true quota or exhaustion. The search tries all type permutations. Among numerical winners with unit voters, it compares the largest derivative of a unit ability in a late position with the largest derivative in an early position.

| Size | Draws | Scenarios | Type words |
|---|---:|---:|---:|
| [9](tier.9) | 8192 | 114696 | 6692872 |
| [11](tier.11) | 2048 | 35850 | 3681290 |
| [13](tier.13) | 512 | 10764 | 1779212 |
| [15](tier.15) | 128 | 3150 | 783566 |

Across these scenarios no positive derivative difference was found. Scenarios include repeated settings and scale endpoints. The heuristic uses floating point and an absolute score tolerance of $10^{-11}$. It cannot exclude witnesses. The [27-voter witness](../upper27/README.md) has more nonunit voters.

**Obstruction at 25.** Remove one ordinary unit voter and one type-1 tail voter from that witness. In the reduced six-type limit with quota 13, $123455\,6^8\,5\,1^{10}$ loses to $23455\,6^8\,5\,1^{11}$ by more than $24/10^6$ in expected normalized magnitude. [Exact comparison](pruned25.py) and [transcript](pruned25.log) rule out this direct shortening. It leaves other profiles and other maximizing words open.

Across [98,304 further trials](screen25/search25.md) on related families, 19,951 favored position 14 over 13 by derivative or finite swap. All 19,951 lost the separate comparison moving the first weak voter later. The logs retain the trial count, local successes, successes against the first-voter move and successes against the tested collection, in that order. These are numerical diagnostics.

[Finite-scale search](scale25.cpp) evaluates three 25-voter patterns at ten squared scales each, including zero. Of [six favorable derivative comparisons](scale25.log), none passed the first-voter test. Compile with C++17 and run without arguments.

**Question for a proof.** At 25, within the rising opening and constant weak tail considered here, can a positive derivative difference between positions 14 and 13 force the inequality for shifting the opening voter? Even a proof for that family would leave other profiles and word structures open.
