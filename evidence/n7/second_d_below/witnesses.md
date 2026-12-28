# Four orders are necessary already at \(C=7/4\)

**Theorem.** Any fixed family of rank orders containing at least one optimal order for each strict profile with \(7/4\le C=a_7/a_6<2\) must contain
\[
 3456210,\quad 2456310,\quad 3456120,\quad 2356410 .
\]
All four are uniquely optimal somewhere on the single slice \(C=7/4\). Ranks start at zero.

**Proof by exact finite comparison.** The abilities are the listed vector multiplied by the indicated scale. The gap to every other order exceeds \(1/N\).

| Vector | Scale | Unique winner | \(N\) |
|---|---|---|---:|
| \((74,80,91,98,99,100,175)\) | \(57/10000\) | 3456210 | 56,062 |
| \((57,60,69,85,98,100,175)\) | \(23/10000\) | 2456310 | 92,422 |
| \((78,80,82,90,93,100,175)\) | \(57/10000\) | 3456120 | 223,525 |
| \((70,74,76,98,99,100,175)\) | \(1/10000\) | 2356410 | 6,756,985 |
| \((700,740,760,990,995,1000,1820)\) | \(1/100000\) | 2356410 | 8,599,558 |

For each of the 5,040 permutations, [the exact score recursion](../core/exact.py) starts at the exact half and rounds each nonnegative conditional gain times its exact reach probability down in units of \(2^{-80}\). After first-vote symmetry there are at most 35 live nodes carrying gains, so the resulting integer \(H_\pi\) satisfies \(H_\pi\le2^{80}\rho_\pi<H_\pi+35\). The [check](witnesses.py) verifies
\[
 N\left(H_{\pi_*}-35-\max_{\pi\ne\pi_*}H_\pi\right)>2^{80}
\]
for each row and cross-checks the leading scores by direct joint-likelihood integration. Run **python3 -B n7/second_d_below/witnesses.py** from the repository root.

The last two rows disprove extension of the [second–fifth exchange](../second_c/README.md) to this entire range. In each, \(2356410\) strictly beats \(2456310\) even though the sixth voter is weaker than the first. The table proves necessity only.
