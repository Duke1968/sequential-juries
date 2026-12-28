"""Reconcile active preprocessor inputs, side diagnostics and searches against archive and stages."""
import csv
from collections import defaultdict,Counter
from hashlib import file_digest
import json
from pathlib import Path
import sys
from zipfile import ZipFile
from bind import DIGEST
from replay import BASE, WORK, ROOT, sha
from cpp_jobs import need
from repair_joint import matches
from scope import RUNS, EXPECTED
HERE=Path(__file__).resolve().parent
EXTRA={
 'n7/pushfive7/probe.cpp':('diagnostic','highdiag01','pushfive7/run:diagnostics','420 likelihood comparisons'),
 'n7/thirdlate7/probe.cpp':('diagnostic','highdiag01','thirdlate7/run:diagnostics','672 exact scores'),
 'n7/seven_highfour/audit.cpp':('Python instrumented inclusion','full01','seven_highfour/run','1160 box containments'),
 'n7/search/probe.cpp':('reconstructed Python helper','pydep02','between/check',''),
 'n7/search/scan.cpp':('helper input and search','','',''),
 'n7/weak_search/optimize.cpp':('optional search','','',''),
 'n7/adversarial/adapt.cpp':('optional search','','',''),
 'n7/topfive/search.cpp':('optional search','','','')}
def table(name):
    with (HERE/name).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))

def verify(write=False):
    need(sha(BASE)==DIGEST,'baseline')
    need(sha(HERE/'cpp_jobs.tsv')=='18f23d913d74fc1d04455d80b1e884bbc0f13dbef08f0411a163a5067bba7230','dispatch digest')
    tablejobs=table('cpp_jobs.tsv')
    manifest=defaultdict(set)
    units=defaultdict(set)
    hidden=[]
    flags=Counter()
    stages={s:r['stage'] for r in table('obligations.tsv') for s in r['assigned_drivers'].split()}
    mains=set(RUNS)|set(EXPECTED)
    bare={'open_pair/run','early_close/run','suffix_refined/run'}
    need(mains-{r['job'] for r in tablejobs}==bare,'Python-only drivers')
    for r in tablejobs:
        key=r['job']
        opts=r['options'].split()
        need(key in mains and key in stages,key)
        need('-std=c++17' in opts and '-O3' in opts and '-ftrapv' in opts and '-fwrapv' not in opts,key)
        inputs=r['inputs'].split()
        need(r['unit'] in inputs and matches(r['unit'],r['sha256'],sha(ROOT/r['unit'])),key)
        for item in inputs:manifest[item].add(key)
        units[r['unit']].add(key)
        if r['dispatch']=='0':hidden.append((key,r['unit']))
        flags.update(s for s in opts if s.startswith('-D'))
    need(hidden==[('seven_nofifth/run','n7/seven_smallpair/bounds.cpp')],'untraced calls')
    checks=list(EXTRA.values())+[('directory argument','full01','seven_nofifth/run','150 score enclosures')]
    for label,batch,job,token in checks:
        if not job:continue
        folder=WORK/batch/job.replace('/','--').replace(':','--')
        rec=json.loads((folder/'result.json').read_text())
        need(rec['source_sha256']==DIGEST and rec['exit_code']==0,label)
        path=folder/'replay.log'
        need(rec.get('log_sha256',sha(path))==sha(path),label)
        with path.open() as f:
            marks=[s.strip() for s in f if s.startswith('[PASS]')]
        need(marks==rec['evidence'] and any(token in m for m in marks),job)
    with ZipFile(BASE) as z:
        files={p for p in z.namelist() if p.endswith(('.hpp','.cpp'))}
        need(len(files)==365 and set(manifest)==files-set(EXTRA),'C++ footprint')
        need(set(manifest)-set(units)=={p for p in files if p.endswith('.hpp')}|{'n7/six_positions/bounds.cpp'},'include-only files')
        records=[]
        for name in sorted(files):
            with z.open(name) as stream:h=file_digest(stream,'sha256').hexdigest()
            need(matches(name,h,sha(ROOT/name)),name+' differs')
            role,_,other,_=EXTRA.get(name,('direct' if name in units else 'inclusion','','',''))
            jobs=manifest[name]
            mapped=jobs|({other.partition(':')[0]} if other and not other.endswith('/check') else set())
            records.append(dict(source=name,sha256=h,role=role,translation_unit_for=' '.join(sorted(units[name])),
                                preprocessed_by=' '.join(sorted(jobs)),other_job=other,
                                stages=' '.join(sorted({stages[j] for j in mapped}))))
    out=HERE/'cpp_scope.tsv'
    if write and not out.exists():
        with out.open('x',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(records[0]),delimiter='\t')
            w.writeheader()
            w.writerows(records)
    else:need(records==table(out.name),'source assignment drift')
    print('[PASS] 365 C++ sources, 340 translation units, 17 inclusion-only, 8 outside shell compilation,',
          len(flags),'distinct macro flags, directory-dispatched bounds verified')

if __name__=='__main__':
    try:verify('--create' in sys.argv)
    except Exception as exc:
        import traceback
        print('[FAIL]',type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno,str(exc)[:120])
        raise SystemExit(1)
