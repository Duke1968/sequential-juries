"""Identify each difference from the frozen source, including unchanged-outcome corrections."""
from pathlib import Path
import csv,sys
from repair_joint import changes
from bind import require

HERE=Path(__file__).resolve().parent
RECORDS={
 'critical/interval.md':('ratio','Differentiate the combined correction with its common mass.'),
 'core/README.md':('half','Link the global selector argument.'),
 'suffix_half/bounds.md':('half','Specify clipping after dissent.'),
 'positions/check.py':('position','Test the bypassed rank search separately from the successful shortcut.'),
 'late_dp/README.md':('position','Correct the stated count.'),
 'q2down/README.md':('score','Restore the additive constant in the four-vote score.'),
 'ranks/README.md':('ranks','Correct the suppression derivative on split triples.'),
 'unit_below/README.md':('unit','Correct the seventh-vote exchange argument.'),
 'EIGHT_ORDERS.md':('incumbent','Qualify the strict comparison for a fixed incumbent.'),
 'v3quarter/README.md':('incumbent','Retain the same incumbent through the three-weak reduction.'),
 'README.md':('overview','Remove the obsolete status sentence.'),
 'q4credit/joint.cpp':('joint','Range-check the optional chart number before narrowing.')
}
def verify(new):
    edits=changes()
    rows=[['source','original_sha256','revised_sha256','checker','amendment']]
    require(set(edits)=={'n7/'+x for x in RECORDS},'source list')
    for name,(key,reason) in RECORDS.items():
        check='repair_'+key+'.py'
        require((HERE/check).is_file(),check)
        rows.append(['n7/'+name,*edits['n7/'+name],check,reason])
    path=HERE/'revisions.tsv'
    if new:
        with path.open('x',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
    else:
        with path.open(newline='') as f:require(list(csv.reader(f,delimiter='\t'))==rows,'registry')
    print('[PASS]',len(edits),'revisions with both digests and named checks')
if __name__=='__main__':
    try:
        require(sys.argv[1:] in ([],['--create']),'arguments')
        verify(bool(sys.argv[1:]))
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:159])
        raise SystemExit(1)
