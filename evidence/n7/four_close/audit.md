# Verification record for the four-candidate extension

**Domain.** The earlier result covers $C\ge7/4$. For $13/8\le C\le7/4$ the [opening proof](../positions/threshold.md) covers all permutations, including reversal ties. Apply its six-way tie region first. The strict exclusions below are needed only outside that region where the second voter exceeds $15a_6/32$.

| Step | Verified count | Independent checks |
|---|---:|---|
| [Two suffixes](../suffix_close/README.md) | 2,895 and 439 probability boxes, 225,910 trailer boxes, 53,932,936 tied boxes | [Audit](../suffix_close/audit.md) and 2,661 six-suffix comparisons |
| [Small opening](../suffix_close/small.md) | 171 and 1 boxes | First and second cap assignments in the suffix audit |
| [First–sixth, descending](../first_d_close/README.md) | 39,220,587 boxes including curvature | [Audit](../first_d_close/audit.md) and 396 exact tests |
| [Second–sixth](../second_d_close/README.md) | 3,356,296 boxes | [Audit](../second_d_close/audit.md) and 560 exact tests |
| [First–sixth, intermediate fifth](../first_b_close/README.md) | 52,636,478 and 96,024,388 boxes | [Run record](../first_b_close/verification.md) and 220 exact tests |
| [Small ratio at 2456](../low_b_close/README.md) | 47,003 opening boxes and 21,148 tied boxes | [Audit](../second_d_close/audit.md) and 327 exact tests |

**Normalization check for the high ratio.** The new unit is the old sixth ability $pc$. The third and fourth abilities become $Z=1/c,D=C/c$ with $13Z/8\le D\le7Z/4$. The assumption $b>r$ gives $c>7/16$, hence $Z<16/7$ and $D<4$. The squared scale is $T=p^2c^2$. Both endpoint updates, the probability secant and the bias secant at voter three use $Z$. Thus the moment factors are $3-T(y/c)^2$ and $3-TZ^2$. The high-ratio lower endpoint rounds down, overlapping the inclusive low-ratio comparison. The two estimates at seventh ability $4b/5$ retain the same side across all histories.

For the active sixth step, put $u=Xw=z+\gamma(1-X)$ in the verifier's notation. Clearing the product of denominators in $(K_T(iz,1)-K_T(iu,X))/(1-X)$ gives
$$
 2(1-i\gamma)+T\{i\gamma(X-zu)-(z+\gamma)(z+u)\}.
$$
This is the signed numerator used for the sharper lower bound. On a newly copying confirmation that estimate is omitted. On a newly impossible dissent its multiplier is zero. Skips with old bias reaching the sixth ability lose no old gain, and in boxes crossing those boundaries the signed estimate includes zero.

**Recovery and diagnostics.** The [four-order selector check](../four/check.py) reconstructs shortlisted scores from state likelihoods after enclosing all 5,040 orders. The [strict examples](witnesses.py) instead evaluate every rational score exactly and check both leading scores independently. The [five-switch calculation](switches.py) uses exact quadratic comparisons on all 33 cells for a single line of profiles. The finite witnesses demonstrate necessity or illustrate the rule. The interval proofs establish sufficiency. Independent code review and testing do not constitute proof-assistant verification.
