"""Closed list of proof drivers and a superset of the Python cross-checks."""
from zipfile import ZipFile
from pathlib import Path
from earlier import OPENING, POSITION, REDUCTIONS, SUPPLEMENT, SYMBOLIC
from high_products import EXPECTED
from replay import BASE

# Overlaps are assigned to the first family that cites them.
POSITIONS_SCRIPTS = """
    early_two early_lower late_dp late_close late_lower suffix_all third third_below
    third_close third_lower third_halves seven_first seven_deep seven_highz seven_adjacent
    seven_middlez seven_lowfour seven_midlows seven_highfour seven_latest seven_halffifth
    seven_nofifth seven_thirdlow seven_twohigh third_pair q4third q4thirdinc seven_thirdinc
    high_second q4credit/tie q4credit/joint eight7middle strong_suffix weak_triple u7x u7xy
    u3weak u7yx u7xy:high u3weak:high u7yx:high seven_fourinc:96
""".split()
COPIER_SCRIPTS = """
    early_close small_open/pair thirdlast midseven copyseven cmove dmove smallpair first_d
    second_c second_d first_b low_b open_pair middle_below unit_below suffix_below
    suffix_ordered first_d_below second_d_below first_b_below low_b_below small_close
    middle_close pair_close unit_close suffix_close first_d_close second_d_close
    first_b_close low_b_close sixthird sixsecond sixend five_positions five_inc five_third
    five_tail five_inner five_close five_last six_all six_front six_late six_positions
    six_highz six_sec_order six_second six_last six_inc six_fourinc six_front/active
    six_weakop six_third_inc six_thirdw six_wtail six_thirdx six_tail12 six_midcopy
    six_midcopy/active six_zd six_zc six_xd
""".split()
WEAK_SCRIPTS = """
    seven_fourinc suffix_half half_firstd half_second half_firstb half_middle q4thirda
    q4thirddirect q4xy q4opener q4suffix t4y q4y q4yz t4leader q4zd r4third r4first
    r4middle r4small r4last r4lastpromote s4two s4third s4swap t4cba t4bca t4weak t4zc
    late_high third_high5 v3third v3third/mass v3third/acb u7yx:both v3bsmall v3b0 v3b1
    q3top q3mid v3front v3late v3reverse v3high v3six q3down v3promote v3quarter q3up
    q2last q2low q2weak q2middle q2promote q2down q2late q2early q2sixlow q2sixhigh q2open
    q2top q2third q2swap q1third q1fifth q1down q1four q1open
""".split()
ADDITIONAL_SCRIPTS = """
    seven_second u7bca u3thirdedge suffix_refined weak_threshold/separation seven_fifth
""".split()
PYTHON = """
    core/verify core/pair_check opening/identities opening/check suffix/verify
    regimes/identities regimes/verify regimes/cluster regimes/cluster_audit
    regimes/neighborhoods core/check_selection moment/identities moment/check
    four_rotation/verify four_rotation/tailtest late/check late/early_check
    late/quarter_check late/ties late/split between/check descending/coefficients
    descending/check sharp/verify lower_open/check critical/tied critical/slopes
    critical/check critical/interval five/verify five/six_check ranks/check sixstrong/check
    sixstrong/trio sixstrong/split twofold/check twofold/pool weakfive/check
    weakfive/frontier weakfive/corners weakfive/wedge weakfive/fourth
    weakfive/fourth_bounds sixpair/check sixlead/check sixlead/all sixcopy/probe
    sixcopy/check sixmiddle/check sixmiddle/verify sixinsertion/check sixinsertion/slope
    sixinsertion/curvature sixsort/verify sixsort/check topfive/coefficients topfive/verify
    pair/check single/check agreeseven/probe agreeseven/check splitseven/probe
    splitseven/check firstseven/check thirdlast/check midseven/check cmove/check
    ordered/check smallpair/check first_d/check low_b/check three/check three/weakest
    late_five/check positions/check positions/boundary twostrong/check frontier/check
    small_open/verify positions/openings weakfive/fourth_below weakfive/fourth_scan
    weakfive/joint weakfive/joint_scan positions/vary_fourth late_all/check five_mid/check
    five_last/check five_last/mixed six_positions/edge six_positions/prepend
    six_positions/copiers six_positions/threshold suffix_all/gap sorted_three/check
    sorted_three/cap_check sorted_three/obstruction six_second/sharp six_second/tail
    q4suffix/obstruction late_high/ranks v3b1/obstructions positions/three_weak
    fortyfour/rivals nineteen/check four_weak/check sixty/check sixty/reversal
    half_four/check weak_threshold/check weak_threshold/nonunanimous weak_threshold/moving
    seven_thirdinc/identities positions/opening_check positions/third_edges seven_deep/cuts
    core/regional_audit five_pair/verify five_pair/check four_close/witnesses
    four_close/pieces four_close/switches single/witnesses four/check four/knots four/lower
    single/weighted single/weighted_check single/split_pair single/informative
    positions/tied positions/counts positions/last_high positions/rank_partition
    positions/q3sharp:--all positions/high_scan six_midcopy/pair six_weakop/ident
    six_sec_order/symbolic six_thirdw/proof seven_moment/verify_moment suffix_half/odds
""".split()
# Six programs from three numerical searches and the nested low_b_below helper.
EXCEPTIONS = {f'{name}/{op}' for name in ('search','weak_search','adversarial')
              for op in ('build','run')} | {'low_b_below/open'}

def key(x):
    name,sep,args=x.partition(':')
    return (name if '/' in name else name+'/run')+sep+args

SHELL = {family:list(map(key,items)) for family,items in (
    ('positions',POSITIONS_SCRIPTS),('copier',COPIER_SCRIPTS),
    ('weak',WEAK_SCRIPTS),('additional',ADDITIONAL_SCRIPTS))}
RUNS = [x for group in SHELL.values() for x in group]
PRIOR = set(POSITION)|set(OPENING)|set(REDUCTIONS)
KNOWN_PY = set(SYMBOLIC)|set(SUPPLEMENT)

def compare(archive=BASE):
    if len(RUNS)!=len(set(RUNS)) or len(PYTHON)!=len(set(PYTHON)):
        raise ValueError("repeated job")
    if not PRIOR<=set(RUNS) or not KNOWN_PY<=set(PYTHON):
        raise ValueError("initial run missing from scope")
    if set(RUNS)&set(EXPECTED) or set(PYTHON)&set(RUNS):
        raise ValueError("colliding scripts")
    with ZipFile(archive) as z:
        members=set(z.namelist())
    actual={x[3:-3] for x in members if x.startswith('n7/') and x.endswith('.sh')
            and x.count('/')>=2}
    drivers={x.split(':')[0] for x in RUNS+list(EXPECTED)}
    if (drivers|EXCEPTIONS)!=actual or drivers&EXCEPTIONS:
        raise ValueError("reconcile shell inventory "+str(actual^(drivers|EXCEPTIONS)))
    missing={'n7/'+x.split(':')[0]+'.py' for x in PYTHON}-members
    if missing:
        raise ValueError("missing Python cross-checks "+str(sorted(missing)))
    return len(actual)

if __name__=='__main__':
    try:
        print(f'[PASS] {compare()} nested shell files reconciled, {len(RUNS)} earlier invocations, '
              f'{len(EXPECTED)} high invocations, {len(PYTHON)} Python checks catalogued')
    except ValueError as exc:
        print('[FAIL]',exc)
        raise SystemExit(1)
