"""Map additional Python invocations to their subjects, separate from logical dependence."""
from collections import Counter
from scope import PYTHON,KNOWN_PY
from python_scope import AUX

RELATED={
    'model':'core/verify',
    'pair':'core/pair_check suffix/verify pair/check',
    'observation':'opening/check',
    'moments':'moment/check',
    'tail':'suffix_all/gap',
    'sortedTail':'sorted_three/check sorted_three/cap_check sorted_three/obstruction',
    'cluster':'regimes/identities regimes/verify regimes/cluster regimes/cluster_audit',
    'strictRegions':'regimes/neighborhoods',
    'early':'late/check late/early_check',
    'lateByHand':'late/split late_five/check',
    'lateAll':'late_all/check',
    'quarter':'late/quarter_check late/ties',
    'between':'between/check',
    'descending':'descending/check',
    'lowerOpen':'lower_open/check',
    'criticalRatio':'sharp/verify critical/tied critical/slopes critical/check critical/interval',
    'fiveRank':'five/verify',
    'fourRotation':'four_rotation/verify four_rotation/tailtest',
    'fivePair':'five_pair/check',
    'fiveMiddle':'five_mid/check',
    'fiveTail':'five_inner/check',
    'fourFive':'five_last/check five_last/mixed',
    'rankFourth':'five/six_check ranks/check',
    'rankThird':'sixstrong/check',
    'rankCopy':'sixstrong/trio sixinsertion/check',
    'rankSplit':'sixstrong/split',
    'rankCurvature':'sixinsertion/slope sixinsertion/curvature',
    'weighted56':'single/weighted_check',
    'weakExtension':('twofold/check twofold/pool '
                     'single/check single/witnesses single/split_pair single/informative'),
    'positions6':('sixpair/check sixlead/check sixlead/all sixcopy/probe sixmiddle/check '
                  'six_positions/edge six_positions/prepend '
                  'six_second/sharp six_second/tail six_front/check six_front/active'),
    'copier':'six_positions/copiers six_positions/threshold',
    'activePair':'sixsort/check topfive/verify',
    'agreement7':'agreeseven/probe agreeseven/check',
    'split7':'splitseven/probe splitseven/check',
    'first7':'firstseven/check',
    'last3Large':'thirdlast/check',
    'activeMiddle':'midseven/check',
    'moveThird':'cmove/check',
    'ordered':'ordered/check',
    'largeSmall':'smallpair/check',
    'largeD':'first_d/check',
    'largeRest':'low_b/check',
    'large2':'three/check three/weakest',
    'originalWedge':'weakfive/wedge weakfive/corners',
    'olderFrontier':'weakfive/check weakfive/frontier',
    'earlierFourth':'weakfive/fourth weakfive/fourth_scan',
    'uniformTie':'weakfive/joint_scan',
    'opening13':'positions/openings',
    'varyFourth':'positions/vary_fourth',
    'twoStrong':'twostrong/check',
    'fullFrontier':'frontier/check',
    'largeRatio':('positions/opening_check '
                  'four_close/witnesses four_close/pieces four_close/switches four/check four/knots four/lower'),
    'position7':'positions/check positions/third_edges seven_deep/cuts',
    'thirdBoundary':'positions/boundary',
    'weakLocal':'weak_threshold/check weak_threshold/nonunanimous',
    'weakUniform':'weak_threshold/moving',
    'q56':'half_four/check',
    'q4tie':'q4suffix/obstruction',
    'q4sixty':'sixty/check sixty/reversal',
    'q4fortyfour':'fortyfour/rivals',
    'q4nineteen':'nineteen/check',
    'q4':'four_weak/check',
    'q3HighSix':'late_high/ranks',
    'q3B1':'v3b1/obstructions',
    'suffices':'positions/three_weak positions/rank_partition',
    'necessary':'positions/q3sharp:--all',
    'q1':'positions/one_weak',
    'q2':'positions/two_weak',
    'highThird':'positions/last_high',
    'selection':'core/check_selection core/regional_audit positions/counts positions/high_scan',
    'ties':'positions/tied'
}

def subjects(stages):
    if set(RELATED)-set(stages):
        raise ValueError('absent stages '+str(sorted(set(RELATED)-set(stages))))
    found=Counter(v for row in RELATED.values() for v in row.split())
    required=(set(PYTHON)-set(KNOWN_PY))|set(AUX)
    if found!=Counter(required):
        raise ValueError('Python scope discrepancy '+str(sorted(v for v in set(found)|required
                       if found[v]!=int(v in required))))
    return {k:RELATED.get(k,'').split() for k in stages}
