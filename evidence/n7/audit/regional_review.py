"""Bind extra analytic checks, the corrected third reader and the scale auxiliary."""
import argparse,csv,subprocess,sys
from pathlib import Path
from bind import require,DIGEST
from replay import ROOT,WORK,BASE,sha
from six_review import dependencies
HERE=Path(__file__).resolve().parent
INDEX=HERE/'regional_review.tsv'
ROWS=(
 ('thirdBoundary','tbound01','third_boundary','$D',4),
 ('varyFourth','cross01','vary_fourth','',7),
 ('fourthTie','fourthtie02','fourth_tie','',2),
 ('regionPeer','rpeer01','region_peer','',4),
 ('thirdBase6','sixthirdall12','six_third','--symbols $D/sym01 --replay $D/full01',1),
 ('overview','over01','repair_overview','',1))
def verify(create=False,run='none'):
    require(sha(BASE)==DIGEST and __debug__,'baseline or interpreter')
    output=[('stage','log','script','arguments','markers','sha256','helper_hashes')]
    count=0
    for key,name,source,args,num in ROWS:
        p=WORK/(name+'.out')
        with p.open() as f:marked=[s.strip() for s in f if s.strip()]
        require(len(marked)==num and all(s.startswith('[PASS]') for s in marked),source)
        output.append((key,name,source,args,str(num),sha(p),dependencies(source)))
        if run=='all' or (run=='short' and key!='varyFourth'):
            cmd=[sys.executable,'-B','n7/audit/'+source+'.py',
                 *args.replace('$D',str(WORK.relative_to(ROOT))).split()]
            q=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
            require(q.returncode==0 and '[FAIL]' not in q.stderr and
                    [s.strip() for s in q.stdout.splitlines() if s.strip()]==marked,
                    name+' differs on fresh execution')
            count+=1
    if create:
        with INDEX.open('x',newline='') as f:
            csv.writer(f,delimiter='\t',lineterminator='\n').writerows(output)
    else:
        with INDEX.open(newline='') as f:
            require(list(map(tuple,csv.reader(f,delimiter='\t')))==output,'input or receipt mismatch')
    print('[PASS] regional and third-position review,',sum(r[-1] for r in ROWS),'markers,',
          count,'fresh comparisons, scale replay is supplementary')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--create',action='store_true')
    ap.add_argument('--replay',choices=['all','short'],default='none')
    args=ap.parse_args()
    try:verify(args.create,args.replay)
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:135])
        raise SystemExit(1)
