"""Classify non-primary Python runs by the evidence they can supply."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
from collections import Counter
import csv
import sys
from bind import DIGEST,table,require
from python_products import REFS

HERE=Path(__file__).resolve().parent
WORK=HERE.parents[1]/'tmp/n7/independent_audit'
GROUPS={
    'sampling':'agreeseven/probe moment/check regimes/verify sixcopy/probe splitseven/probe',
    'strict neighborhoods':'regimes/neighborhoods',
    'scalar or symbolic components':(
        'lower_open/check four_rotation/tailtest frontier/check late_all/check late_five/check '
        'pair/check positions/boundary sixlead/check weakfive/check weakfive/corners'),
    'obstructions and witnesses':(
        'agreeseven/check opening/check six_second/tail fortyfour/rivals q4suffix/obstruction '
        'six_second/sharp sixty/reversal sorted_three/obstruction suffix_all/gap twofold/check v3b1/obstructions'),
    'selection or rank scans':(
        'core/pair_check ordered/check positions/three_weak six_positions/copiers five/verify five_last/check '
        'four/check four_weak/check half_four/check nineteen/check positions/openings positions/tied '
        'positions/vary_fourth seven_deep/cuts single/check single/informative six_positions/edge sixty/check '
        'three/check topfive/verify twofold/pool twostrong/check weakfive/fourth weakfive/fourth_scan '
        'weakfive/frontier weakfive/joint_scan weakfive/wedge'),
    'thresholds or score pieces':(
        'late/split six_positions/threshold four/knots four_close/pieces four_close/switches late/ties '
        'positions/third_edges three/weakest weak_threshold/check weak_threshold/moving weak_threshold/nonunanimous'),
    'local estimates or exchanges':(
        'cmove/check firstseven/check midseven/check sixlead/all sixstrong/split splitseven/check thirdlast/check '
        'first_d/check five/six_check five_mid/check five_pair/check four_rotation/verify low_b/check '
        'single/split_pair single/weighted_check six_positions/prepend sixinsertion/check sixinsertion/curvature '
        'sixinsertion/slope sixmiddle/check sixpair/check sixsort/check sixstrong/check sixstrong/trio '
        'smallpair/check sorted_three/cap_check sorted_three/check')
}
def audit():
    categories={}
    for kind,names in GROUPS.items():
        for key in names.split():
            require(key not in categories,'duplicate '+key)
            categories[key]=kind
    allruns=[r for r in table('evidence-bind14.tsv') if r['kind']=='py' and r['status']=='EXECUTED']
    runs={r['job']:r for r in allruns}
    require(len(runs)==len(allruns)==116 and not categories.keys()&REFS.keys(),'overlap')
    require(runs.keys()==categories.keys()|REFS.keys(),'partition '+str(set(runs)^set(categories)^set(REFS)))
    base=WORK/'initial/baseline.zip'
    def digest(data):
        return sha256(data).hexdigest()
    require(digest(base.read_bytes())==DIGEST,'baseline')
    records=[]
    with ZipFile(base) as arc:
        for key,kind in sorted(categories.items()):
            r=runs[key]
            src='n7/'+key+'.py'
            require(r['source']==src and digest(arc.read(src))==r['source_sha256'],'source '+key)
            log=WORK/r['batch']/key.replace('/','--')/'replay.log'
            data=log.read_bytes()
            require(digest(data)==r['log_sha256'],'transcript '+key)
            marks=[s for s in data.splitlines() if s.startswith(b'[PASS]')]
            require(not any(s in data for s in (b'[FAIL]',b'Traceback (',b'runtime error:')),'log '+key)
            require(0<len(marks)==int(r['markers']),'labels '+key)
            records.append([key,kind,r['batch'],len(marks),digest(b'\n'.join(marks)),r['log_sha256']])
    output=HERE/'extra_roles.tsv'
    if output.is_file():
        with output.open(newline='') as f:
            reader=csv.reader(f,delimiter='\t')
            next(reader)
            require(list(reader)==[list(map(str,row)) for row in records],'registry mismatch')
    else:
        with output.open('x',newline='') as f:
            writer=csv.writer(f,delimiter='\t',lineterminator='\n')
            writer.writerow('job evidence_class batch markers labels_sha256 log_sha256'.split())
            writer.writerows(records)
    print('[PASS]',len(categories),'auxiliary Python records,',sum(row[3] for row in records),
          'labels,',len(Counter(categories.values())),'classes, 24 primary records separate')

if __name__=='__main__':
    try:
        audit()
    except (ValueError,KeyError,AssertionError,OSError) as e:
        print('[FAIL]',str(e)[:150])
        raise SystemExit(1)
