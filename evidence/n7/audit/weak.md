# Weak abilities and the large-ratio reduction

**The rank partitions close.** [Independent enumeration](weak_ranks.py) reproduces the counts below from permutations. It also verifies unions of closed cells for `3564120`, q3up and q2promote. These checks assume the local inequalities. They neither execute the interval proofs nor certify their arithmetic.

Write $C=M/a_6$, $t=M^2$, $q=\#\{i:2a_i\le M\}$. Ranks start at zero. In strongest-voter units use $(x,y,1,w,c,d,e)$ or $(x,y,z,1,c,d,e)$. In suffix comparisons $a<b<c$ denote the three unused abilities.

## Establish the ratio branch first

For $C\ge13/8$ use [early_two](../early_two/README.md), [late_dp](../late_dp/README.md) and [third_close](../third_close/README.md) via third_below and third. This gives fourth place independently of the later seven-voter exclusions and [copier reduction](copier.md). The following opening comparisons use units of $a_6$.

| Range | Opening dependencies | Completion dependencies |
|---|---|---|
| $C\ge2$ | [ordered](../ordered/README.md) uses firstseven via agreeseven and splitseven, copyseven, midseven, thirdlast, cmove and dmove. [lower_open](../lower_open/README.md) applies from $123/50$ via between and late/quarter. [Wedge](../weakfive/wedge.md), weakfive/fourth and smallpair handle the lower second ability. | [three](../three/README.md) uses first_d, second_c, second_d, first_b and low_b. Prefixes 3456 and 2456 give three words. |
| $7/4\le C<2$ | [openings](../positions/openings.md) uses middle_below/copy, unit_below, open_pair/active and middle_below/unit. Outside [uniform ties](../weakfive/joint.md), small_open/second gives $y>1/2$. | [four](../four/README.md) uses suffix_ordered, first_d_below, second_d_below, first_b_below and low_b_below. Include 2356410. |
| $13/8\le C<7/4$ | [threshold](../positions/threshold.md) uses middle_close/copy, unit_close, pair_close, middle_close/unit and small_close. Outside uniform ties $y>15/32$. | [four_close](../four_close/README.md) uses suffix_close including small, first_d_close, second_d_close via five_close §1, first_b_close and low_b_close. Same four words. |

Uniform ties at $8M\ge4a_6+2a_5+17a_4$ admit 3456210. Otherwise the two suffixes are $cba,bca$. At $b\le r$ (least tied magnitude) [copying dominance](../suffix/README.md) permits $cba$. At 2456 with $b>r$, sorting or promotion excludes $bca$ on overlapping bands meeting at $b/c=17/20$. The wedge uses only the [direct disagreement estimate](../four_rotation/README.md) in §3, independent of the five-voter transfer in §1.

## Remaining partitions

Apply [positions](../positions/README.md), [last-pair sorting](../suffix/README.md), [suffix necessity](../suffix_all/README.md), [opening restrictions](../positions/openings_seven.md) and [final three](../positions/final_three.md) in their stated domains. For $q\le3$, positions two through four exceed half. Fully informative optima have $d>e$ and, with strongest fourth, $c>e$. Copier representatives are treated separately. At $C\ge3/2$ discard all strongest-third words.

| Stage | Disjoint eliminations or retained forms |
|---|---|
| [One weak](../positions/one_weak.md), $400\to120$ | Third, remove weak opener, weak fifth, decreasing pair (60 each). Fourth, remove weak opener (40), decreasing pair (60). The remaining 60 per position have $e$ weakest and $x<y$. Continue with the [high-ability comparisons](../EIGHT_ORDERS.md#zero-or-one-weak-voter). |
| [Two weak](../positions/two_weak.md), $216\to96$ | First apply [u7yx/both](../u7yx/both.md) to fourth with high openers. Third with weak opener, exclude 48 weak-last words at $w\le13/16$ or $w\ge13/16$ and 24 weak-fifth words. Fourth with weak opener, exclude $y>z$ (24), $y<z<c$ (8), $y,c<z$ (16). |
| Two weak, $96\to6$ | Fourth, q2late 12, q2early 8+1. Third, q2sixlow/high 48 at $w=7/8$, q2open 12, q2top 3, q2third/swap 6 at $w=7/8$ with $w<x$ entirely in q2third. Six words end in 10. [q2late](../q2late/README.md) also excludes informative 3456120 at $C\ge13/8$. |
| [Three weak](../v3quarter/README.md), third $72\to4$ | late_high 36, third_high5 18, v3third 9, [acb](../v3third/acb.md) 3. Exclude 4563120 and 3564120 via v3bsmall at $b\le1/16$, then v3b0 and the panels below respectively. |
| Three weak, fourth $48\to4$ | High opener, seven_fourinc forces $x<y$ before v3front forces $y<z$ (6+4 exclusions). Weak opener, v3late/reverse 18, v3high 9. For $x<d$, split $d$ at $1/4$ in v3six/q3down if $c<z$ (4), v3quarter/q3up if $z<c$ (2). For $d<x$ and $z<c$, v3promote removes 2346510. |
| [Four weak](../sixty/README.md), 60 | Third, q4third and q4thirdinc force $i465,i564$. q4thirda and q4thirddirect cover the $7/8,27/32,y-w=1/32$ cuts. Fourth, weak_triple, q4xy, q4opener, q4y force $z>1/2$. Use seven_fourinc, q4yz, suffix_half, q4suffix and q4zd. The corrected $++--$ argument requires [t4leader](../t4leader/README.md) and [t4y](../t4y/README.md). |
| [44](../fortyfour/README.md) → [19](../nineteen/README.md) → [6](../four_weak/README.md) | r4first/middle remove 4+12. r4last with promotion, s4two, s4third and s4swap remove 1+12+8+4. t4cba/bca, t4weak and t4zc remove 2+10+1 using r4small. Third requires $16a_6>13M$ and $3a_5>2M$ by r4third. [Two scores suffice](../r4small/README.md) if $(16a_6\le13M,16a_3\le3M)$ or $(3a_5\le2M,64a_3\le9M)$. |
| [At least five weak](../half_four/README.md) | Below $13/8$ exactly five are weak. [seven_twohigh](../seven_twohigh/top.md) and suffix_half leave $10\times2$. half_firstd requires $x>b$ for $cba$. For $bca$ with $b>r$, half_second forces $y>c$, then half_firstb and half_middle split at $b/c=4/5$. Four words remain. |

For [3564120](../q3mid/README.md) above the small-voter cutoff, v3b1 covers $32w\le27$, $t\ge3/8$, or $32w\le28$ with $t\ge1/4$. q3top covers $32w\ge29$, $t\le3/8$. q3mid covers $32w\in[27,28]$ through $t=1/4$ and $[28,29]$ through $3/8$, each with $32c$ cut at $2,5,8,16$.

## Replay from the project root

Run after the shared gates. The ratio group overlaps [copier](copier.md). Use absolute Python paths since some wrappers change directories. Keep all default panels, including the q2sixhigh conditional bounds used by q1fifth. The main `n7/run.sh` omits the q1, q2 and q3 wrappers below.

```sh
set -e
if [ -x .venv/bin/python3 ]; then export PATH="$PWD/.venv/bin:$PATH"; fi
export PYTHON="$(command -v python3)" PYTHONDONTWRITEBYTECODE=1
"$PYTHON" -B n7/positions/rank_partition.py
"$PYTHON" -B n7/audit/weak_ranks.py
for p in opening/identities moment/identities topfive/coefficients sixsort/verify \
    descending/coefficients small_open/verify weakfive/fourth_below weakfive/joint \
    six_midcopy/pair six_weakop/ident seven_thirdinc/identities
do
    "$PYTHON" -B "n7/$p.py"
done
sh n7/small_open/pair.sh
for m in early_two late_dp third third_below third_close sixend sixthird sixsecond \
    thirdlast midseven copyseven cmove dmove smallpair first_d second_c second_d first_b low_b \
    middle_below unit_below open_pair suffix_below suffix_ordered first_d_below \
    second_d_below first_b_below low_b_below small_close middle_close unit_close \
    pair_close five_close suffix_close first_d_close second_d_close first_b_close low_b_close
do
    sh "n7/$m/run.sh"
done
for m in seven_fourinc seven_thirdinc seven_twohigh third_pair suffix_half \
    half_firstd half_second half_firstb half_middle weak_triple q4third q4thirdinc \
    q4thirda q4thirddirect q4xy q4opener q4suffix t4y q4y q4yz t4leader q4zd \
    r4third r4first r4middle r4small r4last r4lastpromote s4two s4third s4swap \
    t4cba t4bca t4weak t4zc late_high third_high5 v3third
do
    sh "n7/$m/run.sh"
done
sh n7/v3third/mass.sh
sh n7/v3third/acb.sh
sh n7/u7yx/run.sh both
for m in v3bsmall v3b0 v3b1 q3top q3mid v3front v3late v3reverse v3high \
    v3six q3down v3promote v3quarter q3up q2last q2low q2weak q2middle \
    q2promote q2down q2late q2early q2sixlow q2sixhigh q2open q2top q2third \
    q2swap q1third q1fifth q1down q1four q1open
do
    sh "n7/$m/run.sh"
done
```

The [interval driver for q2weak](../q2weak/run.sh) includes its own symbolic expansion. The [seven_fourinc extension](../seven_fourinc/coverage.md) uses `sh n7/seven_fourinc/run.sh 96` for a separate high-tail domain. The all-weak suffix uses the default panels.
