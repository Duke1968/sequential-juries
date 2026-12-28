# Copier branch of the eight-order theorem

**Conditional deduction checked.** No circular inference is needed. The [six-list conclusion](../six_positions/seven.md) requires the following inputs. The commands specify replays, without claiming their completion.

| Input | Dependency and scope |
|---|---|
| [Deferral](../opening/README.md) | A deterministic vote leaves the posterior unchanged. Deleting it weakly delays stopping. The gain $(h-u)_+^2/(4h)$ is positive exactly at informative inputs, so optimal deferral preserves the informative subsequence. Strict improvement by prepending rules out $k<4$. |
| $k=4,5$ | Unstopped convexity and [stopped insertion](../five/README.md) force the top ranks. [Opening](../opening/four.md) and [rotation](../four_rotation/README.md) leave four prefixes. [Five positions](../five_positions/README.md) uses [slopes](../five_slope/README.md) and [opening exchange](../five_pair/README.md). [Five orders](../five_last/README.md) partitions the 16 strongest-third words as $6+1+3+3+3$ and reduces the 24 strongest-fourth words via five_inc, five_mid and [last](../five_last/last.md). |
| External analytical inputs | [Strict gap](../pair/gap.md) uses [ordinary five-voter majority](../../abbreviated/README.md), [ratio contraction](../pair/ratio.md) and [moments](../moment/README.md). [Rotation §1](../four_rotation/README.md) imports K, AJ, AC, AH. [Section index](../../abbreviated/manuscript.py#L7) maps A–BP to sources. |
| Weak extensions | [Pair](../pair/README.md) and [single](../single/README.md) need only the gap and continuity before their reduced selection rules. With a fair opener the single-voter limit is $(V_3+V_4)/2$. A sufficiently small noninitial voter copies at every positive-mass node. |
| Earlier position filter | For $C=a_7/a_6\ge6/5$, use [early](../early_lower/sixths.md), [fifth](../late_lower/fifth.md), [sixth](../late_lower/README.md), [suffix](../suffix/README.md). These close the reference in [six_all](../six_all/certificate.md) without the later general position theorem. [Third](../third_lower/README.md) below $13/8$ also requires $8a_5\le7a_6$. |
| $C\ge13/8$ | [Ten openings](../positions/threshold.md) → [four candidates, three prefixes](../four_close/README.md) and [five_close](../five_close/README.md). Use the earlier third_close, third_below, third exclusions here. [Separated rank proof](../single/informative.md) uses [weighted reversal](../single/weighted.md). The [two-order refinement](../twofold/two.md) at $C\ge2$ only sharpens the count. |
| $k=6$, omitted stronger voter | [Five/six](../five/six.md) → [ranks](../ranks/README.md) → [stopped insertion](../sixstrong/README.md), [split](../sixstrong/split.md), [trio](../sixstrong/trio.md) → [tangent](../sixinsertion/README.md), [slope](../sixinsertion/slope.md), [curvature](../sixinsertion/curvature.md). For $xyzbcda$ require $b,c,d>a>h$, $d>2a$, and $8b<7d$ if $c>d$. [Tie condition](../six_all/tie.md) uses the [two-vote identity](../twofold/README.md). [Verifier](../six_all/verify.cpp#L112) partitions $360-120=235+5$ words. Rival lower bounds use feasible truncations without assuming those rivals optimal. |
| [Six positions](../six_positions/README.md) | six_front, six_late and six_positions exclude first, sixth, fifth. [Second](../six_second/README.md) uses the insertion and moment cases plus six residual boxes. [Shared bounds](../six_positions/bounds.cpp#L30) subtract omitted gains at 4–0 and 4–1. The [five-vote lower bound](../six_positions/fifth.md) needs no subtraction since $3/8<1/2$. |
| Third | six_weakop → six_third_inc → six_thirdw → [prepend](../six_positions/prepend.md) → six_wtail → six_thirdx → [tail](../six_tail12/README.md) and [extension](../six_tail12/third.md). The copier deletion uses five_last. |
| Fourth | six_last → six_inc, six_fourinc → six_midcopy, active → six_zd → six_zc → six_xd. The last step uses rank separation, already proved independently. |

**Ties.** After deferral append unused ranks decreasingly. Nonnegative gains give $B_k=B_6=B_7$. All four prefixes followed by $21$ and all six five-vote words followed by $1$ belong to $S$. Every omitted six-vote maximizer ends in $12$ with inactive fifth, impossible for $k=6$. [Slots](../six_all/slots.md) preserve every positive gain and admit copying equality. [Transfer](../six_positions/transfer.md) excludes delaying the strongest past fourth since unanimity would suppress its strictly positive gain.

## Replay from the project root

Use the project Python with SymPy, NumPy and SciPy. The [full suite](../run.sh) also includes unrelated searches. The following groups include the separated-ratio refinements and shared opening dependencies.

```sh
set -eu
export PATH="$PWD/.venv/bin:$PATH"
export PYTHON="$(command -v python3)"
python3 scripts/verify.py
python3 -B n7/positions/last_high.py
for f in opening/identities moment/identities weakfive/fourth_bounds weakfive/fourth_below weakfive/joint small_open/verify topfive/coefficients single/weighted sixsort/verify sixcopy/check sixmiddle/verify five_pair/verify
do
    "$PYTHON" -B "n7/$f.py"
done
for d in early_two early_lower early_close late_dp late_close late_lower third third_below third_close third_lower
do
    sh "n7/$d/run.sh"
done
sh n7/small_open/pair.sh
for d in thirdlast midseven copyseven cmove dmove smallpair first_d second_c second_d first_b low_b open_pair middle_below unit_below suffix_below suffix_ordered first_d_below second_d_below first_b_below low_b_below small_close middle_close pair_close unit_close suffix_close first_d_close second_d_close first_b_close low_b_close sixthird sixsecond sixend
do
    sh "n7/$d/run.sh"
done
for d in five_positions five_inc five_third five_tail five_inner five_close five_last six_all six_front six_late six_positions six_highz six_sec_order six_second six_last six_inc six_fourinc
do
    sh "n7/$d/run.sh"
done
sh n7/six_front/active.sh
bash n7/six_weakop/run.sh
sh n7/six_third_inc/run.sh
sh n7/six_thirdw/run.sh
sh n7/six_wtail/run.sh
bash n7/six_thirdx/run.sh
sh n7/six_tail12/run.sh
sh n7/six_midcopy/run.sh
sh n7/six_midcopy/active.sh
sh n7/six_zd/run.sh
sh n7/six_zc/run.sh
sh n7/six_xd/run.sh
```

**Independent finite checks passed.** [Recount](recount.py) checks rank partitions, slot counts, posterior identities and two optional polynomial signs. [Additional diagnostics](../six_positions/edge.md) sample copying boundaries.

```sh
.venv/bin/python3 -B n7/audit/recount.py
for f in opening/check four_rotation/verify five/verify five/six_check ranks/check sixstrong/check sixstrong/trio sixstrong/split sixinsertion/check sixinsertion/slope sixinsertion/curvature pair/check single/check five_mid/check five_last/check five_last/mixed six_positions/edge six_positions/prepend six_positions/copiers six_sec_order/symbolic six_second/tail
do
    .venv/bin/python3 -B "n7/$f.py"
done
```

**Outstanding.** Reconcile per-chart traversal logs, check each interval implementation against its analytic bounds, and verify the imported five-voter hand inequalities. An [optional alternative](../../tmp/n7/independent_audit/copier/alternative.md) needs independent review and does not discharge those dependencies.
