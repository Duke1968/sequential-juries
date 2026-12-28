# Position and terminal comparisons

**No missing rank case or logical cycle found.** [Eight orders](../EIGHT_ORDERS.md) needs only the exclusions in [positions](../positions/README.md), never that page’s candidate counts. Apply [six-list transfer](../six_positions/transfer.md) first, using [early](../early_lower/sixths.md) and [late](../late_lower/fifth.md) ratio exclusions independently. Below, $M=a_7$, $C=M/a_6$, chronological letters use units of $M$ unless specified.

## Dependency order

| Step | Required implications and checks |
|---|---|
| Score | [Observation convexity](../opening/README.md#2-convexity-when-all-votes-are-observed), [scale](../early_two/README.md), [posterior endpoints](../five_last/last.md), [moments](../moment/README.md) → [stopped prefix lower bounds](../six_positions/bounds.md), [unstopped upper bound less first-majority losses](../seven_deep/README.md#local-comparison). |
| Last pair | [Consecutive votes](../suffix/README.md) with $x>y$ improve strictly for trailer bias $-x<r<y$, including every $\lvert r\rvert<y$. The continuation Jacobian is entrywise nonnegative with positive lower-right entry. [Spacing](../suffix_all/README.md) requires $15e<7c+8d$ for informative $c<e<d$. [Tail bounds](../sorted_three/README.md) use pair, slopes, positive, triple and [cap](../sorted_three/cap.md) including both cap sublemmas. |
| First | [Ratio $\ge9/8$](../early_lower/first.md), else [direct bounds](../seven_first/direct.md) and [exchange](../seven_first/coverage.md) meeting at $z=3/4$. [Opening secants](../six_front/README.md), [curvature](../suffix_all/gap.md) → [three](../seven_first/three.md), [four](../seven_first/four.md), [path propagation](../seven_first/paths.md). |
| Second | [Ratio $\ge6/5$](../early_lower/sixths.md), else [posterior](../seven_deep/README.md), [middle](../seven_deep/middle.md) and [tail insertion](../seven_highz/README.md) via [active exchange](../six_front/active.md) and [six-list insertion](../six_highz/README.md). [Bernstein bound](../seven_moment/proof.md) → [adjacent exchange](../seven_adjacent/README.md) → [third $z>5/6$](../seven_middlez/README.md), [fourth $w>1/2$](../seven_lowfour/README.md) → [$w>5/8$](../seven_midlows/README.md) → [27 final charts](../seven_highfour/coverage.md). |
| Fifth | [Partition](../seven_nofifth/README.md) uses [ratio $\ge6/5$](../late_lower/fifth.md), [promotion](../seven_halffifth/README.md), [agreement bias $u\le1/4$](../seven_smallpair/README.md), then [middle](../seven_midfifth/README.md) or [high](../seven_highfifth/README.md) at $b=3/4$. Uses [copying algebra](../seven_fifth/certificate.md) and [secants](../six_late/fifth.md). |
| Sixth, seventh | Sort first. [Rotation](../seven_latest/certificate.md) uses five fourth-ability bands, three histories, [secants](../seven_latest/secant.md) with [crossings](../seven_latest/crossing.md) and [terminal bounds](../seven_latest/terminal.md). One common $H>0$ gives gain $>(2P_{\rm agree}-1)H\ge0$. |
| Third when $C\ge3/2$ | In units $a_6$, [hand proof, §2](../third/README.md) via [four-observation bound](../late/early.md) from $12/5$. [2–5/2](../third/README.md), [7/4–2](../third_below/README.md), [13/8–7/4](../third_close/README.md), then $[3/2,13/8]$ split at $a_5/a_6=7/8$ into [three unit choices](../third_lower/README.md) and [seven sectors](../third_halves/README.md). Both chord endpoints enclose the same convex gain. |

## Strongest fourth

[Last-three sorting](../positions/final_three.md) compares $acb$ against $bca,cba$ for **physical** $a<b<c$. Use [history masses](../suffix_half/paths.md) only, with [geometry](../q4suffix/README.md), [trailer secants](../thirdlast/README.md), [tie](../q4suffix/bounds.md) and [copy-loss](../q4suffix/copy.md) bounds. The old zero claim for $++--$ fails. One coefficient $\lambda_r$ across histories ($\lambda_h$ if required without a split) pays for that tie by

* [$2b\le M$ joint bound](../q4credit/joint.md),
* [$2a\le M<2b$ extension](../eight7middle/README.md), splitting again at physical $b=1/2$,
* [$M<2a$ pairing](../strong_suffix/README.md) via the [active leader estimate](../t4leader/README.md).

When $a$ copies everywhere, [conditional sorting](../suffix/README.md#the-tied-case) suffices. Otherwise improvement is strict.

[High second and third](../positions/openings_seven.md) for $q\le3$ follow from [winning prefixes](../four_close/README.md) at $C\ge13/8$. Below, $a_6/M>8/13$. Counts after $e<\min(c,d)$, before activity filters, use [prefix tests](../seven_twohigh/top.md), [centered derivatives](../six_zc/README.md), [opening exchange](../seven_fourinc/exchange.md) and [pair moments](../six_fourinc/moment.md).

| $q$ | [$x,y,z$ weak](../weak_triple/README.md) | [mixed pair, weak $z$](../u7x/README.md) | [high pair, weak $z$](../u7xy/README.md) | [weak pair, high $z$](../u3weak/README.md) | [weak $y$, high $x,z$](../u7yx/README.md) | $y,z$ high |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 240 |
| 1 | 0 | 0 | 40 | 0 | 40 | 160 |
| 2 | 0 | 32 | 48 | 16 | 48 | 96 |
| 3 | 12 | 72 | 36 | 36 | 36 | 48 |

The [24-word comparison](../u3weak/high.md) assumes only $e<d$ in the tail. Requiring $e<c$ leaves 16.

## Strongest third

[Fourth above half](../seven_thirdlow/coverage.md) uses [insertion](../seven_thirdlow/gains.md), [suffix bounds](../seven_thirdlow/suffix.md) and [convexity](../six_thirdw/convexity.md). [Copier extension](../seven_thirdlow/copier.md) uses [six-list bounds](../six_wtail/README.md). Then [two high](../seven_twohigh/README.md) → [weak pair](../third_pair/README.md) → [both weak excluded](../q4third/README.md) → [low tail](../q4thirdinc/README.md). The [exchange](../seven_twohigh/exchange.md) uses [weighted secants](../six_weakop/secants.md). For high tails, [opening reversal](../seven_thirdinc/secants.md) via [derivative bounds](../six_sec_order/interval.md) and [moments](../six_third_inc/README.md) covers $x\ge2/3,w\ge7/8$. [Remaining cases](../high_second/README.md) split at $w=7/8,d=5/8$. This forces $y>1/2$ without assuming any candidate counts.

## Reproduction from the project root

The [independent check](position_identities.py) passed 11 suffix identities, five moment identities and four 240-word partitions. This tests algebra and domain bookkeeping. Full interval replay and verification of outward rounding remain separate obligations. The following commands include inherited symbolic checks. The six-list and $13/8$ prefix proofs have additional drivers in [the full suite](../run.sh).

~~~sh
set -eu
export PATH="$PWD/.venv/bin:$PATH"
export PYTHON="$PWD/.venv/bin/python3"
python3 scripts/verify.py
python3 -B n7/core/verify.py
python3 -B n7/positions/rank_partition.py
python3 -B n7/audit/position_identities.py
for test in opening/identities moment/identities six_sec_order/symbolic \
    six_thirdw/proof six_weakop/ident seven_thirdinc/identities \
    seven_moment/verify_moment suffix_half/odds
do
    python3 -B "n7/$test.py"
done
for dir in early_two early_lower late_dp late_close late_lower suffix_all \
    third third_below third_close third_lower third_halves \
    seven_first seven_deep seven_highz seven_adjacent seven_middlez \
    seven_lowfour seven_midlows seven_highfour seven_latest \
    seven_halffifth seven_nofifth seven_thirdlow seven_twohigh \
    third_pair q4third q4thirdinc seven_thirdinc high_second
do
    sh "n7/$dir/run.sh"
done
sh n7/q4credit/tie.sh
sh n7/q4credit/joint.sh
sh n7/eight7middle/run.sh
sh n7/strong_suffix/run.sh
sh n7/weak_triple/run.sh
sh n7/u7x/run.sh
for dir in u7xy u3weak u7yx
do
    sh "n7/$dir/run.sh"
    sh "n7/$dir/run.sh" high
done
~~~
