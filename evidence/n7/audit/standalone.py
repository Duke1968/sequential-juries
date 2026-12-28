"""Independent audit suite. Capture script versions, results and rerunnable logs."""
from datetime import datetime,timezone
from pathlib import Path
import argparse
import csv
import json
import os
import re
import subprocess
import sys
from replay import ROOT,WORK,sha

HERE=Path(__file__).resolve().parent
CHECKS=('five sort5 open5 rotation5 exchange5 reflect5 gap moment recount '
        'position_identities weak_ranks selector_cells centered thirdinc suffix_all likelihood').split()

SUPPLEMENT=('early_position late_position third_cut last_pair promotions '
            'high_four high_third q0_pruning cluster critical_ratio').split()
EARLIER='first_seven q3_split half_open third_last active_pair active_slope suffix_base'.split()
RATIOS=('observation7 quarter7 first_pair7 descending7 opening_ratio ratio_bounds '
        'ratio_endpoints adjacent_seven copy_middle').split()
EXCLUSIONS='refined7 lowfour7 move7 first_sixth q3_down q4_thirdA'.split()
BRANCHES='v3positions v3_high second_tail q4_xy late_high q4_suffix'.split()
TIES='mixed_length late_high v3finish q4_middle q4_weakthird'.split()
BOUNDS='sorted_tail ordered_moment third_low half_fifth no_fifth q4_44 q4_small q4_19'.split()
RANKS='repair_score half_cases q4_finish third_pair'.split()
TWO='q2_start q2_middle q2_late q2_exchange q2_six'.split()
ONE_THREE='q2_last q1_fifth q1_exchange q3_late v3_third v3_bounds'.split()
SIX='six_positions six_second six_third six_tail six_four six_late state_enclosure'.split()
WITNESS_TESTS='ratio_enclosure python_products'.split()
ARGS={'first_seven':['--replay',str(WORK/'full01')],
      'no_fifth':['--replay',str(WORK/'full01')],
      'half_cases':['--replay',str(WORK/'full01')],
      'q2_start':[str(WORK)],
      'q2_last':[str(WORK),'--archive-only'],
      'v3_bounds':[str(WORK),'--archive-only'],
      'six_third':['--symbols',str(WORK/'sym01')],
      'six_four':[str(WORK),'--archive-only'],
      'q4_44':[str(WORK),'fortyfour'],
      'v3_high':['--replay',str(WORK/'full01')],
      'late_high':['--replay',str(WORK/'full01'),'--latest-only'],
      'q4_suffix':[str(WORK),'q4suffix/obstruction'],
      'lowfour7':[str(WORK)],
      'move7':['--replay',str(WORK/'full01')],
      'q3_down':['--replay',str(WORK/'full01')],
      'q4_thirdA':[str(WORK)],
      'first_pair7':[str(WORK)],
      'descending7':['--replay',str(WORK)],
      'adjacent_seven':['--replay',str(WORK/'full01')],
      'copy_middle':[str(WORK)],
      'half_open':[str(WORK)],
      'early_position':['--replay',str(WORK)],
      'third_cut':[str(WORK)],
      'q0_pruning':['--replay',str(WORK/'high01')]}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--batch',required=True)
    ap.add_argument('--supplement',action='store_true')
    ap.add_argument('--earlier',action='store_true')
    ap.add_argument('--ratios',action='store_true')
    ap.add_argument('--exclusions',action='store_true')
    ap.add_argument('--branches',action='store_true')
    ap.add_argument('--ties',action='store_true')
    ap.add_argument('--bounds',action='store_true')
    ap.add_argument('--ranks',action='store_true')
    ap.add_argument('--two',action='store_true')
    ap.add_argument('--one-three',action='store_true')
    ap.add_argument('--six',action='store_true')
    ap.add_argument('--witness-tests',action='store_true')
    ap.add_argument('--four-recheck',action='store_true')
    ap.add_argument('--earlier-ranks',action='store_true')
    ap.add_argument('--threshold-inputs',action='store_true')
    ap.add_argument('--ratio-branches',action='store_true')
    ap.add_argument('--ratio-assembly',action='store_true')
    ap.add_argument('--selector-frontier',action='store_true')
    ap.add_argument('--strict-ties',action='store_true')
    ap.add_argument('--opening-audit',action='store_true')
    ap.add_argument('--audit-bridges',action='store_true')
    ap.add_argument('--peer-reviews',action='store_true')
    a=ap.parse_args()
    if not re.fullmatch(r'[a-zA-Z0-9_-]+',a.batch):
        ap.error('invalid batch')
    out=WORK/a.batch
    out.mkdir(parents=True)
    record=HERE/('standalone-'+a.batch+'.tsv')
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1')
    for key in ('PYTHONPATH','PYTHONHOME','PYTHONOPTIMIZE'):
        env.pop(key,None)
    with record.open('x',newline='') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(['script','sha256','python','utc_start','exit','state','log_sha256','result'])
        if a.ties:
            ARGS['late_high']=['--replay',str(WORK/'full01')]
        groups=[(a.six,SIX),(a.one_three,ONE_THREE),(a.two,TWO),(a.ranks,RANKS),(a.bounds,BOUNDS),(a.ties,TIES),
                (a.branches,BRANCHES),(a.exclusions,EXCLUSIONS),
                (a.ratios,RATIOS),(a.earlier,EARLIER),(a.supplement,SUPPLEMENT)]
        groups.append((a.witness_tests,WITNESS_TESTS))
        groups.append((a.four_recheck,['q4_44']))
        groups.append((a.earlier_ranks,['repair_ranks','six_insertion','six_ranks','five_end','five_positions']))
        groups.append((a.threshold_inputs,('weighted56 repair_unit five_open five_lift final_three '
                                            'weak_ties small_caps unit_cuts middle_cuts').split()))
        groups.append((a.ratio_branches,('pair_cuts weak_fourth ratio_suffix ratio_d ratio_b '
                                        'older_fourth sorted_wedge').split()))
        groups.append((a.ratio_assembly,('wedge_hand older_frontier neighborhoods extra_roles '
                                       'ratio_assembly').split()))
        groups.append((a.selector_frontier,'older_late two_strong full_frontier selector_fallback'.split()))
        groups.append((a.strict_ties,'strict_incumbent mixed_roots plain_selector repair_incumbent split_boundary earlier_edges weak_uniform weak_insertion weak_local position_chain'.split()))
        groups.append((a.opening_audit,('zero_opener q1_roots close_b slope_bounds six_ranks six_positions '
                                       'six_receipts_test position_diagnostics five_products six_four_products '
                                       'six_third_products').split()))
        groups.append((a.audit_bridges,('inherited_order ratio_seams sharp_regions copier_transfer '
                                       'cutoff_exact cpp_jobs cpp_scope').split()))
        groups.append((a.peer_reviews,['acb_point_review','fourth_peer']))
        if a.peer_reviews:
            ARGS['acb_point_review']=[str(WORK)]
        if a.opening_audit:
            ARGS['zero_opener']=[str(WORK)]
            ARGS['q1_roots']=['--replay',str(WORK/'full01'),'--job','q1down','--job','q1four']
        if a.strict_ties:
            ARGS['earlier_edges']=['--replay',str(WORK/'full01')]
            ARGS['weak_insertion']=['--baseline',str(WORK/'initial/baseline.zip')]
            ARGS['weak_local']=['--global',str(WORK)]
        if a.selector_frontier:
            ARGS['two_strong']=['--global',str(WORK)]
            ARGS['full_frontier']=['--full','--replay',str(WORK/'pyextra01')]
        if a.ratio_assembly:
            ARGS['older_frontier']=['--replay',str(WORK/'pyextra01')]
            ARGS['ratio_assembly']=[str(WORK),'--profiles']
        if a.ratio_branches:
            for name in ('pair_cuts','ratio_suffix'):
                ARGS[name]=['--source','--replay',str(WORK/'full01')]
            ARGS['weak_fourth']=[str(WORK),'weak_triple','u7x','u7xy','u3weak','u7yx']
            ARGS['ratio_d']=[str(WORK),'first_d','second_d','first_d_below','second_d_below']
        if a.threshold_inputs:
            ARGS.update({'repair_unit':['--fresh'],'middle_cuts':[str(WORK)],
                         'final_three':['--source','--replay',str(WORK/'full01')]})
        if a.four_recheck:
            ARGS['q4_44']=[str(WORK),'fortyfour','r4third']
        if sum(flag for flag,_ in groups)>1:
            ap.error('select one independent suite')
        suite=next((group for flag,group in groups if flag),CHECKS)
        helpers=['zero_opener.py'] if a.peer_reviews else []
        provenance={'argv':sys.argv[1:],'interpreter':sys.version,'runner':sha(Path(__file__)),
                    'helpers':{n:sha(HERE/n) for n in helpers},
                    'commands':{n:['-B','n7/audit/'+n+'.py',*(str(p).replace(str(ROOT),'$ROOT')
                                  for p in ARGS.get(n,[]))] for n in suite}}
        with (out/'invocation.json').open('x') as metadata:
            json.dump(provenance,metadata,indent=2,sort_keys=True)
        for name in suite:
            src=HERE/(name+'.py')
            code=sha(src)
            now=datetime.now(timezone.utc).isoformat(timespec='seconds')
            path=out/(name+'.log')
            with path.open('x') as stream:
                status=subprocess.run([sys.executable,'-B',str(src),*ARGS.get(name,[])],cwd=ROOT,env=env,
                                      stdout=stream,stderr=subprocess.STDOUT).returncode
            positive=[]
            errors=[]
            with path.open(errors='replace') as stream:
                for line in stream:
                    if line.startswith('[PASS]'):
                        positive.append(line.strip())
                    elif re.search(r'\[FAIL\]|runtime error:|Traceback \(|[a-z]Error:',line):
                        errors.append(line.strip())
            done=status==0 and positive and not errors and sha(src)==code
            state='PASS' if done else 'FAIL'
            outcome=' | '.join(positive) if done else 'review '+path.name
            writer.writerow([src.name,code,sys.version.split()[0],now,status,state,sha(path),outcome])
            f.flush()
            if not done:
                print('[FAIL]',name,'inspect',path.name,flush=True)
                return 1
            print('[PASS]',name,len(positive),'markers',flush=True)
    return 0

if __name__=='__main__':
    sys.exit(main())
