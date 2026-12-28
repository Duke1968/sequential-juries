"""Build a run ledger. Successful execution never certifies its own premises."""
import argparse
import csv
import json
import sys
from pathlib import Path
from replay import WORK, BASE, sha
from legacy_panels import match
from high_products import EXPECTED, panels
import probe_recheck
import repair_position
import receipts

def position_recovered(rec,file,base):
    original=file.parent/'replay.log'
    if (rec.get('source_sha256')!=base or rec.get('exit_code')!=1 or
            rec.get('log_sha256')!=sha(original) or
            rec.get('driver_sha256')!=repair_position.CHANGES['n7/positions/check.py'][0]):
        return False
    with original.open(errors='replace') as stream:
        if [s.strip() for s in stream if s.startswith('[FAIL]')]!=['[FAIL] AssertionError']:
            return False
    dest=WORK/'repair04'
    for job in repair_position.JOBS:
        path=dest/job.replace('/','--').replace(':','--')/'result.json'
        if not path.exists() or load(path).get('result')!='PASS':
            return False
    receipts.revised('repair04','position','repair_position.py',repair_position.CHANGES,repair_position.JOBS)
    return True

def load(path):
    with path.open() as handle:
        return json.load(handle)

def probe_recovered(job, failed, path, digest):
    if job not in probe_recheck.JOBS or failed.get('exit_code',0)==0:
        return False
    original=path.parent/'replay.log'
    if sha(original)!=failed.get('log_sha256'):
        return False
    with original.open(errors='replace') as stream:
        if not any(s.startswith('OSError: dlopen(') and '/probe.so' in s and
                   'no such file' in s for s in stream):
            return False
    dest=WORK/'pydep02'/path.parent.name
    if not (dest/'result.json').exists():
        return False
    item=load(dest/'result.json')
    if (item['job']!=job or item['source_sha256']!=digest or item['result']!='PASS'
            or item.get('exit_code')!=0 or sha(probe_recheck.SETUP)!=item['driver_sha256']
            or sha(dest/'replay.log')!=item['log_sha256']):
        return False
    with (dest/'replay.log').open(errors='replace') as stream:
        marks=[s.strip() for s in stream if s.startswith('[PASS]')]
    return marks==item['evidence'] and probe_recheck.panels(job,marks)==dict(products=1)

def inventory(base, queues):
    deferred=Path(__file__).with_name('deferred.tsv')
    reconciled=False
    if deferred.exists():
        with deferred.open(newline='') as f:
            audited=list(csv.DictReader(f,delimiter='\t'))
        expected=[('suffix_all','open01'),('seven_thirdinc','open01'),('q0down','high02')]
        if [(r['driver'],r['batch']) for r in audited]!=expected:
            raise ValueError('unexpected opening dependency inventory')
        for r in audited:
            d=WORK/r['batch']/(r['driver']+'--run')
            item=load(d/'result.json')
            if (r['archive']!=base or item['source_sha256']!=base or item['result']!='PASS'
                    or item['exit_code']!=0 or r['driver_sha256']!=item['driver_sha256']
                    or r['log_sha256']!=sha(d/'replay.log')):
                raise ValueError('changed opening evidence '+r['driver'])
        reconciled=True
    header=('batch','job','process','products','visits','depth','review')
    records=[]
    roles={}
    for name in ('products-bind09.tsv','extra_roles.tsv'):
        path=Path(__file__).with_name(name)
        if path.is_file():
            with path.open(newline='') as stream:
                for r in csv.DictReader(stream,delimiter='\t'):
                    key=(r['batch'],r['job'],r['log_sha256'])
                    if key in roles:raise ValueError('duplicate independent role '+r['job'])
                    roles[key]=name
    for q in queues:
        plan=load(q)
        if plan['archive']!=base:
            raise ValueError('unexpected input archive in '+q.parent.name)
        for job in plan['jobs']:
            tag=job.replace('/','--').replace(':','--')
            file=q.parent/tag/'result.json'
            state='QUEUED'
            counts=visits=depth=''
            review='pending'
            if file.exists():
                rec=load(file)
                if rec['source_sha256']!=base or rec['job']!=job:
                    raise ValueError('job identity mismatch '+job)
                state=rec['result']
                if 'finished' in rec and rec.get('exit_code')==0 and job in EXPECTED:
                    try:
                        bounds=panels(job,rec.get('evidence',[]))
                        counts=bounds['products']
                        visits=bounds['visits']
                        depth=bounds['maximum_depth']
                        if bounds['deferred']:
                            review=('2 panels covered by opening and spacing, see deferred.tsv'
                                    if reconciled else 'needs seven_thirdinc and suffix_all')
                        if state=='FAIL' and rec.get('error','').startswith('invalid count or missing depth for q0down'):
                            if reconciled:
                                state='RECHECKED'
                        elif state!='PASS':
                            review='investigate'
                    except ValueError:
                        state='FAIL'
                        review='investigate'
                elif state=='EXECUTED':
                    review=('see extra_roles.tsv for diagnostic scope' if q.parent.name=='pyextra01'
                            else 'pending panel and source review')
                    logfile=file.parent/'replay.log'
                    if sha(logfile)!=rec['log_sha256']:
                        state='FAIL'
                        review='log digest mismatch'
                    else:
                        try:
                            with logfile.open(errors='replace') as log:
                                marks=[line.strip() for line in log if line.startswith('[PASS]')]
                            if rec.get('exit_code')!=0 or marks!=rec['evidence']:
                                raise ValueError('exit or marker mismatch')
                            covered=match(job,marks)
                            if job=='suffix_refined/run':
                                expected=['zero-scale identity on a unisolvent grid',
                                          '88806 integer coefficients, scale lower bound',
                                          '88806 integer coefficients, high tied magnitude',
                                          '324 conditional likelihood comparisons, 15 strict acb gains']
                                if marks!=['[PASS] '+s for s in expected]:
                                    raise ValueError('refined suffix replay products')
                                counts=2
                                state='SYMBOLIC'
                                review='2 sets of 88806 coefficients, see refined7.md and stand05'
                            if covered:
                                counts,visits,depth,skip=covered
                                state='PANELS'
                                review=f'{skip} empty by cut, see stage reference for source review'
                        except ValueError as exc:
                            state='FAIL'
                            review=str(exc)[:140]
                            print('[FAIL]',job,review)
                elif state=='PASS':
                    counts=rec['products']
                elif state=='FAIL':
                    review='investigate'
                    if q.parent.name=='pydep01' and probe_recovered(job,rec,file,base):
                        state='RECHECKED'
                        review='missing probe.so in initial extraction, rebuilt and checked in pydep02'
                    if q.parent.name=='pyextra01' and job==repair_position.TARGET and position_recovered(rec,file,base):
                        state='RECHECKED'
                        review='obsolete shortcut statistics, both paths passed, see position-repair04.tsv'
            if state=='PASS' and review=='pending':
                review='expected results matched, see the corresponding stage or control'
            if state=='EXECUTED':
                role=roles.get((q.parent.name,job,rec['log_sha256']))
                if role:review='auxiliary transcript classified in '+role
            records.append((q.parent.name,job,state,counts,visits,depth,review))
    return header,records

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--archive',type=Path,default=BASE)
    args=parser.parse_args()
    digest=sha(args.archive)
    plans=sorted(WORK.glob('*/queue.json'))
    header,rows=inventory(digest,plans)
    target=Path(__file__).with_name('runs.tsv')
    draft=target.with_suffix('.new')
    with draft.open('w',newline='') as handle:
        out=csv.writer(handle,delimiter='\t',lineterminator='\n')
        out.writerow(header)
        out.writerows(rows)
    draft.replace(target)
    counts={s:sum(row[2]==s for row in rows) for s in ('PASS','RECHECKED','PANELS','SYMBOLIC','EXECUTED','FAIL','INCOMPLETE','QUEUED')}
    if sum(counts.values())!=len(rows):
        raise ValueError('unregistered replay status')
    if not rows or counts['FAIL']:
        print('[FAIL] inspect ledger',counts)
        return 1
    print('[PASS] ledger refreshed',counts)
    return 0

if __name__=='__main__':
    sys.exit(main())
