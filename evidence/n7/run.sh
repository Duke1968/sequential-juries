#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
if [ -z "${PYTHON:-}" ]; then
    if [ -x .venv/bin/python3 ]; then PYTHON=.venv/bin/python3; else PYTHON=python3; fi
fi
PYTHON=$("$PYTHON" -c 'import sys; print(sys.executable)')
export PYTHON
if [ -e scripts/verify.py ]; then
    python3 scripts/verify.py
fi
for check in core/verify core/pair_check opening/identities opening/check suffix/verify regimes/identities regimes/verify regimes/cluster regimes/cluster_audit regimes/neighborhoods core/check_selection
do
    "$PYTHON" "n7/$check.py"
done
sh n7/search/run.sh
for check in moment/identities moment/check four_rotation/verify four_rotation/tailtest late/check late/early_check late/quarter_check late/ties late/split between/check descending/coefficients descending/check sharp/verify lower_open/check critical/tied critical/slopes critical/check critical/interval five/verify five/six_check ranks/check sixstrong/check sixstrong/trio sixstrong/split twofold/check twofold/pool weakfive/check weakfive/frontier weakfive/corners weakfive/wedge weakfive/fourth weakfive/fourth_bounds sixpair/check sixlead/check sixlead/all sixcopy/probe sixcopy/check sixmiddle/check sixmiddle/verify sixinsertion/check sixinsertion/slope sixinsertion/curvature sixsort/verify sixsort/check topfive/coefficients topfive/verify pair/check single/check
do
    "$PYTHON" "n7/$check.py"
done
for check in agreeseven/probe agreeseven/check splitseven/probe splitseven/check firstseven/check thirdlast/check midseven/check cmove/check ordered/check smallpair/check first_d/check low_b/check three/check three/weakest
do
    "$PYTHON" "n7/$check.py"
done
sh n7/thirdlast/run.sh
sh n7/midseven/run.sh
sh n7/copyseven/run.sh
sh n7/cmove/run.sh
sh n7/dmove/run.sh
sh n7/smallpair/run.sh
sh n7/first_d/run.sh
sh n7/second_c/run.sh
sh n7/second_d/run.sh
sh n7/first_b/run.sh
sh n7/low_b/run.sh
sh n7/third/run.sh
for check in late_five/check positions/check positions/boundary twostrong/check frontier/check small_open/verify positions/openings weakfive/fourth_below weakfive/fourth_scan weakfive/joint weakfive/joint_scan
do
    "$PYTHON" "n7/$check.py"
done
sh n7/early_two/run.sh
"$PYTHON" -B n7/positions/vary_fourth.py
sh n7/early_lower/run.sh
sh n7/third_lower/run.sh
sh n7/third_halves/run.sh
sh n7/late_lower/run.sh
"$PYTHON" -B n7/late_all/check.py
sh n7/suffix_all/run.sh
sh n7/five_positions/run.sh
sh n7/five_inc/run.sh
"$PYTHON" -B n7/five_mid/check.py
sh n7/five_third/run.sh
sh n7/five_tail/run.sh
sh n7/five_inner/run.sh
sh n7/five_last/run.sh
"$PYTHON" -B n7/five_last/check.py
"$PYTHON" -B n7/five_last/mixed.py
sh n7/six_front/run.sh
sh n7/six_front/active.sh
sh n7/six_late/run.sh
sh n7/six_last/run.sh
sh n7/six_inc/run.sh
sh n7/six_positions/run.sh
sh n7/six_highz/run.sh
sh n7/six_sec_order/run.sh
sh n7/six_second/run.sh
bash n7/six_weakop/run.sh
sh n7/six_fourinc/run.sh
sh n7/six_third_inc/run.sh
sh n7/six_thirdw/run.sh
"$PYTHON" -B n7/six_positions/edge.py
"$PYTHON" -B n7/six_positions/prepend.py
"$PYTHON" -B n7/six_positions/copiers.py
"$PYTHON" -B n7/six_positions/threshold.py
"$PYTHON" -B n7/suffix_all/gap.py
"$PYTHON" -B n7/sorted_three/check.py
"$PYTHON" -B n7/sorted_three/cap_check.py
"$PYTHON" -B n7/sorted_three/obstruction.py
sh n7/six_midcopy/run.sh
sh n7/six_midcopy/active.sh
sh n7/six_zd/run.sh
sh n7/six_zc/run.sh
sh n7/six_xd/run.sh
sh n7/six_wtail/run.sh
bash n7/six_thirdx/run.sh
sh n7/six_tail12/run.sh
"$PYTHON" -B n7/six_second/sharp.py
"$PYTHON" -B n7/six_second/tail.py
sh n7/seven_deep/run.sh
sh n7/seven_highz/run.sh
sh n7/seven_second/run.sh
sh n7/seven_first/run.sh
sh n7/seven_latest/run.sh
sh n7/seven_adjacent/run.sh
sh n7/seven_lowfour/run.sh
sh n7/seven_middlez/run.sh
sh n7/seven_midlows/run.sh
sh n7/seven_highfour/run.sh
sh n7/seven_thirdlow/run.sh
sh n7/seven_twohigh/run.sh
sh n7/weak_triple/run.sh
sh n7/q4third/run.sh
sh n7/q4opener/run.sh
sh n7/q4suffix/run.sh
"$PYTHON" -B n7/q4suffix/obstruction.py
sh n7/t4leader/run.sh
sh n7/t4y/run.sh
sh n7/q4credit/tie.sh
sh n7/q4credit/joint.sh
sh n7/eight7middle/run.sh
sh n7/strong_suffix/run.sh
"${PYTHON:-python3}" -B -m n7.strong_suffix.reversal
sh n7/high_second/run.sh
sh n7/u7x/run.sh
sh n7/u7bca/run.sh
sh n7/u3weak/run.sh
sh n7/u3weak/run.sh high
sh n7/u7xy/run.sh
sh n7/u7xy/run.sh high
sh n7/u3thirdedge/run.sh
sh n7/late_high/run.sh
"${PYTHON:-python3}" -B n7/late_high/ranks.py
sh n7/u7yx/run.sh
sh n7/u7yx/run.sh high
sh n7/u7yx/run.sh both
sh n7/third_high5/run.sh
sh n7/v3third/run.sh
sh n7/v3third/mass.sh
sh n7/v3third/acb.sh
sh n7/v3bsmall/run.sh
sh n7/v3b0/run.sh
sh n7/v3b1/run.sh
"${PYTHON:-python3}" -B n7/v3b1/obstructions.py
sh n7/v3late/run.sh
sh n7/v3reverse/run.sh
sh n7/v3front/run.sh
sh n7/v3high/run.sh
sh n7/v3six/run.sh
sh n7/v3promote/run.sh
sh n7/v3quarter/run.sh
"${PYTHON:-python3}" -B -m n7.v3quarter.audit
"${PYTHON:-python3}" -B n7/positions/three_weak.py
sh n7/q4thirdinc/run.sh
sh n7/q4thirda/run.sh
sh n7/q4thirddirect/run.sh
sh n7/q4xy/run.sh
sh n7/q4y/run.sh
sh n7/q4yz/run.sh
sh n7/q4zd/run.sh
sh n7/r4third/run.sh
sh n7/r4middle/run.sh
sh n7/r4first/run.sh
sh n7/r4small/run.sh
"$PYTHON" -B n7/fortyfour/rivals.py
sh n7/r4last/run.sh
sh n7/r4lastpromote/run.sh
sh n7/s4third/run.sh
sh n7/s4swap/run.sh
sh n7/s4two/run.sh
"$PYTHON" -B n7/nineteen/check.py
sh n7/t4bca/run.sh
sh n7/t4cba/run.sh
sh n7/t4weak/run.sh
sh n7/t4zc/run.sh
"$PYTHON" -B n7/four_weak/check.py
"$PYTHON" -B n7/sixty/check.py
"$PYTHON" -B n7/sixty/reversal.py
sh n7/third_pair/run.sh
sh n7/suffix_refined/run.sh
sh n7/suffix_half/run.sh
sh n7/half_firstd/run.sh
sh n7/half_second/run.sh
sh n7/half_firstb/run.sh
sh n7/half_middle/run.sh
"$PYTHON" -B n7/half_four/check.py
sh n7/weak_threshold/separation.sh
"$PYTHON" -B n7/weak_threshold/check.py
"$PYTHON" -B n7/weak_threshold/nonunanimous.py
"$PYTHON" -B n7/weak_threshold/moving.py
sh n7/seven_fourinc/run.sh
sh n7/seven_fourinc/run.sh 96
"$PYTHON" -B n7/seven_thirdinc/identities.py
sh n7/seven_thirdinc/run.sh
"$PYTHON" -B n7/positions/opening_check.py
"$PYTHON" -B n7/positions/third_edges.py
sh n7/seven_fifth/run.sh
sh n7/seven_halffifth/run.sh
sh n7/seven_nofifth/run.sh
"$PYTHON" -B n7/seven_deep/cuts.py
sh n7/six_all/run.sh
"$PYTHON" -B n7/core/regional_audit.py
sh n7/early_close/run.sh
sh n7/late_close/run.sh
sh n7/third_close/run.sh
"$PYTHON" n7/five_pair/verify.py
"$PYTHON" n7/five_pair/check.py
sh n7/third_below/run.sh
sh n7/suffix_below/run.sh
sh n7/suffix_ordered/run.sh
sh n7/first_d_below/run.sh
sh n7/second_d_below/run.sh
sh n7/first_b_below/run.sh
sh n7/low_b_below/run.sh
sh n7/suffix_close/run.sh
sh n7/first_d_close/run.sh
sh n7/second_d_close/run.sh
sh n7/first_b_close/run.sh
sh n7/low_b_close/run.sh
"$PYTHON" -B n7/four_close/witnesses.py
"$PYTHON" -B n7/four_close/pieces.py
"$PYTHON" -B n7/four_close/switches.py
"$PYTHON" -B n7/single/witnesses.py
for check in four/check four/knots four/lower
do
    "$PYTHON" -B "n7/$check.py"
done
sh n7/middle_below/run.sh
sh n7/unit_below/run.sh
sh n7/small_close/run.sh
sh n7/five_close/run.sh
"$PYTHON" -B n7/single/weighted.py
"$PYTHON" -B n7/single/weighted_check.py
"$PYTHON" -B n7/single/split_pair.py
"$PYTHON" -B n7/single/informative.py
sh n7/middle_close/run.sh
sh n7/pair_close/run.sh
sh n7/unit_close/run.sh
"$PYTHON" n7/positions/tied.py
"$PYTHON" n7/positions/counts.py
sh n7/open_pair/run.sh
sh n7/small_open/pair.sh
sh n7/late_dp/run.sh
sh n7/sixthird/run.sh
sh n7/sixsecond/run.sh
sh n7/sixend/run.sh
sh n7/adversarial/run.sh
sh n7/weak_search/run.sh
