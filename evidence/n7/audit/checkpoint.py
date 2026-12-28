"""Build and re-open a portable, explicitly incomplete audit checkpoint."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path,PurePosixPath
import re
from subprocess import run
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from bind import DIGEST,PEND,require,table
from replay import BASE,ROOT,WORK,sha
from repair_joint import changes
from reconcile import GATES

HERE=Path(__file__).resolve().parent
INDEX='abbreviated/manuscript.py'
GATE='scripts/verify.py'
BATCHES=('repair01','repair03','repair04')

def files(snapshot):
    rows=table('evidence-'+snapshot+'.tsv')
    registry=table('runs.tsv')
    require(Counter((r['batch'],r['job'],r['status']) for r in rows if r['batch']!='repair04')
            ==Counter((r['batch'],r['job'],r['process']) for r in registry),'run evidence changed')
    need={BASE,ROOT/INDEX,ROOT/GATE}
    for name,digest in GATES.items():
        require(sha(ROOT/name)==digest,name)
        need.add(ROOT/name)
    need.update(WORK/x for x in ('stand23/invocation.json','stand23/acb_point_review.log',
                                 'stand23_result.err','stand24/invocation.json'))
    need.update(WORK/x for x in ('zeroall01.out','sixrall01.out','v3all01.out','recsrc01.out'))
    need.update(WORK/x for x in ('ckpt10.out','recon19b.out','copyclos19b.out','copyguard19.out'))
    need.update(WORK/x for x in ('gates11/check.log','ckpt11.out','secpaths01.out','secdebug01.out',
                                 'secmesh02.out','sixrecheck01.out','rcpts20.out','stages20.out',
                                 'ratio20.out','copier20.out','rec20.out'))
    require(sha(HERE/'six_review.py')=='d50c8f799a1ed9c1f1b927d6d9545bef5dd37668cff8a0498e74125ced5f6910'
            and sha(HERE/'six_review.tsv')=='f61142c405797fd98ecdacbdcf9cccfc8a6bde3dc47255406277f38bffcc6586',
            'six-voter review inputs')
    for row in table('six_review.tsv'):
        need.add(WORK/(row['log']+'.out'))
    need.update(WORK/x for x in ('ckpt12.out','sixthirdall11.out','secmesh03.out','regionall01.out',
                                 'rcpts21.out','stages21.out','ratio21.out','copier21.out','rec21.out'))
    require(sha(HERE/'regional_review.py')=='dc773e3285b13c34716345a79b95b823b32294e4e8bf4089aa88c2f4abe5a1cd'
            and sha(HERE/'regional_review.tsv')=='be0ea04f25eba81668fd94f624d9a6e763066c66de1f6e457eb2ad0d28022b2f',
            'regional review inputs')
    for row in table('regional_review.tsv'):
        need.add(WORK/(row['log']+'.out'))
    need.update(WORK/x for x in ('ckpt13.out','rcpts22.out','stages22.out','ratio22.out','copier22.out',
                                 'rec22.out','warnings01/results.tsv','warnings01/messages.tsv','comp01.out','ce02.out'))
    require(sha(HERE/'compiler_evidence.py')=='8b52a5848a0c88ca3e26362fa96394dc274ddc46aff2d4743b183b2b62e2995c'
            and sha(HERE/'compiler_evidence.tsv')=='293e8180575d593b79d9ba14e33c59842b23d4a227cefd5c29b814ba75a7e4a6',
            'compiler review inputs')
    for row in table('compiler_evidence.tsv'):
        need.add(WORK/(row['log']+'.out'))
    require(sha(HERE/'late_review.py')=='d09db3f03f253a4b4aaa1d172518fe53065e47cd9c8ccfe5ba5820daa1c8ae2d'
            and sha(HERE/'retrospect02.tsv')=='ee9d671268566e482fd66c6078a9a379df39e98658feac758de91e06a39b82ba',
            'late check inputs')
    for row in table('retrospect02.tsv'):
        need.add(WORK/'retrospect02'/(row['script']+'.out'))
    require(sha(HERE/'sample01.tsv')=='ba13f78ea45653e8d3202cdf3230bcb38f5ead4e6b78f61d0ac767002cea48fc' and
            sha(HERE/'dispatch_history.tsv')=='205b89d01c2f6290794b57ee0ca4b157b2e890cad432e391e71fe8dc0995ab67',
            'launcher history')
    need.update(WORK/x for x in ('sample01.out','hist01.out','retro03.out','repeat/sample01/spec.json'))
    for row in table('sample01.tsv'):
        kind,job=row['route'].split('/',1)
        folder=WORK/'repeat/sample01'/kind/job.replace('/','--').replace(':','--')
        need.update((folder/'result.json',folder/'replay.log'))
    need.update(WORK/'retrospect01'/(x+'.out') for x in
                'five_positions q2_last q4_44 v3_bounds middle_cuts ratio_d six_four five_open'.split())
    need.update(WORK/x for x in ('retro01.out','retro02.out','scope22.out','secmesh04.out','fourreceipts03.out',
                                 'latezd01.out','avcheck01.out','bhcheck01.out','repeatplan01.out'))
    require(sha(BASE)==DIGEST and sha(ROOT/INDEX)=='67f3dfc6895f5e1753ba870a5857cb4bb28f372037be5062156f56b350f8d0fd','inputs')
    for ext in ('py','sh','cpp','md','tsv'):
        need.update(HERE.glob('*.'+ext))
    for r in rows:
        batch,job=r['batch'],r['job']
        if batch!='repair04':need.add(WORK/batch/'queue.json')
        if r['status'] in PEND:continue
        p=WORK/batch/job.replace('/','--').replace(':','--')
        need.update((p/'result.json',p/'replay.log'))
        require(sha(p/'replay.log')==r['log_sha256'],'changed transcript '+job)
    for batch in BATCHES:
        d=WORK/batch
        need.update((d/'revision.json',d/'revision.zip'))
        for job in json.loads((d/'revision.json').read_text())['jobs']:
            p=d/job.replace('/','--').replace(':','--')
            need.update((p/'result.json',p/'replay.log'))
    for batch in ('stand%02d'%i for i in [*range(1,23),24]):
        for r in table('standalone-'+batch+'.tsv'):
            need.add(WORK/batch/Path(r['script']).with_suffix('.log'))
    need.update(WORK/'terminal01'/x for x in ('input.txt','output.txt','summary.json'))
    need.update(WORK/x for x in ('gates06/check.log','pdiag01.out','opener01.out','mix01.out','mix03.out','rcpts05.out'))
    need.update(WORK/x for x in ('gates07/check.log','sorttail01.out','sorttail02.out','suffixcheck01.out',
                                'rcpts06.out','half09.out','score01.out','rcpts07.out','q4all01.out','q2late01.out'))
    need.update(WORK/x for x in ('rcpts08.out','v3th01.out','rcpts09.out','q4both01.out','q4tail02.out'))
    need.update(WORK/x for x in ('sharp03.out','rew01.out','pyroles01.out','q4r301.out','tpfull01.out'))
    need.update(WORK/x for x in ('rw01.out','rcpts10.out'))
    need.update(WORK/x for x in ('rankrev01.out','rankrev02.out','rcpts11.out'))
    need.update(WORK/x for x in ('q4cj01.out','rcpts12.out'))
    need.update(WORK/x for x in ('gates08/check.log','w56b.out','q4end01.out','u8check01.out','weakties2.out','smcaps01.out'))
    need.update(WORK/x for x in ('rcpts13.out','older4a.out','sowdg01.out'))
    need.update(WORK/x for x in ('q2end01.out','rcpts14.out'))
    need.update(WORK/x for x in ('nbox01.out','roles92a.out','stages14.out','rcpts15.out'))
    need.update(WORK/x for x in ('stages15.out','olatelocal.out'))
    need.update(WORK/x for x in ('fback01.out','q1fb01.out','rDC1.out','ufh01.out','ckpt06.out'))
    need.update(WORK/x for x in ('rcpts16.out','stages16.out'))
    need.update(WORK/x for x in ('gates09/check.log','mixstrict01.out','mixroot01.out','increv01.out',
                                 'sbnd01.out','ckpt07.out','rcpts17.out','stages17.out'))
    need.update(WORK/x for x in ('posd01.out','slope01.out','receipttests01.out','ckpt08.out',
                                 'rcpts18.out','stages18.out'))
    need.update(WORK/x for x in ('gates10/check.log','ckpt09.out','rcpts19.out','stages19.out','ratio19.out',
                                 'map5a.out','cutoff01.out','q1rootsall01.out','croute2.out','cppscope01.out',
                                 'acbtest01.out','fiverec01.out','weakrec01.out'))
    need.update(WORK/x for x in ('closeb01.out','so4check01.out','ratio18.out'))
    return rows,need

def materialize(snapshot,dest,release=False):
    rows,need=files(snapshot)
    need.update(WORK/x for x in ('ckpt14.out','shifts01.out'))
    entries={}
    def put(name,data,mode=0o644):
        path=PurePosixPath(name)
        require(not path.is_absolute() and '..' not in path.parts and name not in entries,name)
        entries[name]=sha256(data).hexdigest()
        info=ZipInfo(name)
        info.compress_type=ZIP_DEFLATED
        info.create_system=3
        info.external_attr=(0o100000|mode)<<16
        out.writestr(info,data)
    pending=sum(r['status'] in PEND for r in rows)
    if release:
        require(pending==0 and len(rows)==356,'unfinished evidence')
        need.update(WORK/x for x in (
            'gates12/check.log','full01.out','secmesh05.out','thrdprod05.out','fourprod05.out',
            'refusal22.out','ob30.out','rcpts23.out','bind23.out','stages23.out','ratio23.out',
            'copier23.out','rec23.out','scope23.out','last23.out','repeat23.out','secmesh23.out',
            'seal23.out','revisions23.out'))
        require({r['status'] for r in rows}=={'EXECUTED','RECHECKED','PASS','PANELS','SYMBOLIC'},
                'nonterminal state')
        require((HERE/'CONCLUSION.md').is_file(),'audit conclusion')
        header="""# Independent computer-assisted audit

Start with [conclusion and limitations](n7/audit/CONCLUSION.md) and
[theorem](n7/EIGHT_ORDERS.md). This verification relies on exact symbolic
calculations and finite outward-rounded interval traversals. The original
package and superseded evidence are preserved."""
    else:
        header="""# Incomplete research audit

This archive makes no claim of full verification. Numeric probes and
successful execution do not settle the remaining proof obligations."""
    mode='all' if release else 'short'
    closing=(f'    python3 -B n7/audit/last_review.py {snapshot}\n'
             '    python3 -B n7/audit/revisions.py\n' if release else '')
    note=f"""{header}

Snapshot {snapshot} has {pending} unfinished jobs. See n7/audit/README.md,
n7/audit/obligations.tsv and n7/audit/evidence-{snapshot}.tsv.

Run these from the extracted directory with the project Python dependencies.

    python3 -B scripts/verify.py
    python3 -B n7/audit/receipts.py
    python3 -B n7/audit/bind.py --snapshot local_review
    python3 -B n7/audit/reconcile.py {snapshot} --extracted
    python3 -B n7/audit/stage_status.py {snapshot}
    python3 -B n7/audit/ratio_closure.py {snapshot}
    python3 -B n7/audit/copier_closure.py {snapshot}{' --partial' if pending else ''}
    python3 -B n7/audit/secant_mesh.py{' --partial' if pending else ''}
    python3 -B n7/audit/six_review.py --replay {mode}
    python3 -B n7/audit/regional_review.py --replay {mode}
    python3 -B n7/audit/compiler_evidence.py --replay {mode}
    python3 -B n7/audit/av_table.py
    python3 -B n7/audit/bh_table.py
    python3 -B n7/audit/proof_scope.py {snapshot}{' --partial' if pending else ''}
    python3 -B n7/audit/late_review.py retrospect02
    python3 -B n7/audit/python_products.py
    python3 -B n7/audit/repeat.py {snapshot}
    python3 -B n7/audit/dispatch_history.py
    python3 -B n7/audit/shift_review.py
{closing}

The preserved original is tmp/n7/independent_audit/initial/baseline.zip.
Only finished logs are packaged. Baseline SHA-256 is {DIGEST}.
Use separate fresh batch names for reruns. The manifest covers all files
except itself. It detects accidental changes and is unsigned.
"""
    with ZipFile(BASE) as original, ZipFile(dest,'x') as out:
        CHANGES=changes()
        require(set(CHANGES)<=set(original.namelist()),'revision membership')
        put('AUDIT-STATUS.md',note.encode())
        for info in original.infolist():
            name=info.filename
            data=original.read(name)
            if name in CHANGES:
                require(sha256(data).hexdigest()==CHANGES[name][0],'baseline '+name)
                data=(ROOT/name).read_bytes()
                require(sha256(data).hexdigest()==CHANGES[name][1],'revision '+name)
            put(name,data,0o755 if (info.external_attr>>16)&0o111 else 0o644)
        for f in sorted(need):
            require(not f.is_symlink() and f.is_file(),f)
            put(f.relative_to(ROOT).as_posix(),f.read_bytes(),0o755 if f.suffix=='.sh' else 0o644)
        put('AUDIT-SHA256.json',(json.dumps(entries,sort_keys=True,indent=2)+'\n').encode())
    print('[PASS]',len(entries),'files including manifest,',pending,'unfinished jobs explicitly identified',flush=True)

def validate(dest,snapshot,release=False):
    with ZipFile(dest) as z,TemporaryDirectory(prefix='checkpoint-',dir=WORK) as temp:
        entries=json.loads(z.read('AUDIT-SHA256.json'))
        require(len(z.namelist())==1+len(entries) and set(z.namelist())==set(entries)|{'AUDIT-SHA256.json'},'zip inventory')
        # This function is called only on the checkpoint just created here.
        for name,code in entries.items():
            require(sha256(z.read(name)).hexdigest()==code,'readback '+name)
        z.extractall(temp)
        root=Path(temp)
        folder=root/'n7/audit'
        for name,digest in GATES.items():require(sha(root/name)==digest,name)
        for gate in [GATE,'n7/core/verify.py','n7/positions/last_high.py','n7/positions/rank_partition.py']:
            r=run([sys.executable,'-B',gate],cwd=temp,capture_output=True,text=True)
            require(r.returncode==0 and '[PASS]' in r.stdout and '[FAIL]' not in r.stdout+r.stderr,gate)
            print('[PASS] extracted verification gate',gate,flush=True)
        for name in ('deferred.tsv','obligations.tsv','stages-'+snapshot+'.tsv','evidence-'+snapshot+'.tsv'):
            require((folder/name).is_file(),'mandatory '+name)
        scripts=[['receipts.py'],['deferred.py'],['obligations.py'],['bind.py','--snapshot','local_review'],
                 ['reconcile.py',snapshot,'--extracted'],['extra_roles.py'],
                 ['stage_status.py',snapshot],['ratio_closure.py',snapshot]]
        incomplete=any(r['status'] in PEND for r in table('evidence-'+snapshot+'.tsv'))
        scripts.append(['copier_closure.py',snapshot]+(['--partial'] if incomplete else []))
        scripts.append(['secant_mesh.py']+(['--partial'] if incomplete else []))
        scripts.append(['six_review.py','--replay','short'])
        scripts.append(['regional_review.py','--replay','short'])
        scripts.append(['compiler_evidence.py','--replay','short'])
        scripts.extend([['av_table.py'],['bh_table.py'],
                        ['proof_scope.py',snapshot]+(['--partial'] if incomplete else []),
                        ['late_review.py','retrospect02'],['python_products.py'],['repeat.py',snapshot]])
        scripts.append(['dispatch_history.py'])
        scripts.append(['shift_review.py'])
        if release:
            require(not incomplete,'unfinished')
            scripts.extend([['last_review.py',snapshot],['revisions.py']])
            for script in scripts:
                if script[-1]=='short' and '--replay' in script:script[-1]='all'
        for script in scripts:
            cmd=[sys.executable,'-B','n7/audit/'+script[0],*script[1:]]
            r=run(cmd,cwd=temp,capture_output=True,text=True)
            if r.returncode:
                errors=[s for s in (r.stdout+r.stderr).splitlines() if '[FAIL]' in s or 'Error:' in s]
                raise ValueError((script[0],errors[-1:]))
            require('[PASS]' in r.stdout and '[FAIL]' not in r.stdout,script[0])
            if script[0] in ('deferred.py','obligations.py'):
                output=Path(script[0]).with_suffix('.tsv').name
                require(sha(folder/output)==entries['n7/audit/'+output],'changed '+output)
            print('[PASS] extracted checkpoint',script[0],flush=True)
    print('[PASS] checkpoint SHA256',sha(dest),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--snapshot',required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--release',action='store_true')
    options=parser.parse_args()
    try:
        require(re.fullmatch('[A-Za-z0-9_-]+',options.snapshot),'snapshot')
        materialize(options.snapshot,options.out,options.release)
        validate(options.out,options.snapshot,options.release)
    except (OSError,ValueError,KeyError) as e:
        print('[FAIL]',str(e)[:240])
        raise SystemExit(1)
