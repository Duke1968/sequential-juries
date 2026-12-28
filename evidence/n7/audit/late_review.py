"""Rerun all readers whose notes originally deferred receipt comparisons."""
import csv,sys,subprocess,re,os
from pathlib import Path
from bind import DIGEST,require
from replay import ROOT,BASE,WORK,sha
from six_review import dependencies

HERE=Path(__file__).resolve().parent
D=str(WORK.relative_to(ROOT))
ARG={s:'$D' for s in 'five_positions q2_last q4_44 v3_bounds middle_cuts ratio_d six_four'.split()}
ARG['five_open']='$D/initial/baseline.zip'
ARG.update({s:'--replay $D/full01' for s in 'six_positions six_ranks q1_roots'.split()})
ARG.update({s:'' for s in 'inherited_order selector_fallback q4_small q4_19 q4_finish q2_middle'.split()})

def collect(batch,new):
    require(sha(BASE)==DIGEST and __debug__,'archive or interpreter')
    require(re.fullmatch('retrospect[0-9]+',batch),'batch')
    folder=WORK/batch
    if new:folder.mkdir()
    frozen=HERE/(batch+'.tsv')
    rows=[['script','arguments','markers','replay_log_sha256','helpers']]
    for name,args in ARG.items():
        log=folder/(name+'.out')
        before=dependencies(name)
        if new:
            cmd=[sys.executable,'-B','n7/audit/'+name+'.py',*args.replace('$D',D).split()]
            with log.open('x') as f:
                p=subprocess.run(cmd,cwd=ROOT,stdout=f,stderr=subprocess.STDOUT,timeout=900)
            require(p.returncode==0 and dependencies(name)==before,'failed '+name)
        with log.open() as f:marks=[s.strip() for s in f if s.strip()]
        require(marks and all(s.startswith('[PASS]') for s in marks),'markers '+name)
        if new:print('[PASS]',name,len(marks),'markers',flush=True)
        rows.append([name,args,str(len(marks)),sha(log),before])
    if new:
        with frozen.open('x',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
    else:
        with frozen.open(newline='') as f:require(rows==list(csv.reader(f,delimiter='\t')),'receipts')
    print('[PASS]',len(ARG),'comparisons,',sum(int(r[2]) for r in rows[1:]),'markers')
if __name__=='__main__':
    try:
        require(sys.argv[2:] in ([],['--run']),'arguments')
        collect(sys.argv[1],bool(sys.argv[2:]))
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:121])
        raise SystemExit(1)
