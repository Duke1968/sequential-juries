"""Identify unrecovered dispatch history and bind targeted repeat results."""
from collections import Counter
from pathlib import Path
import csv,json,sys
from replay import WORK,sha,BASE
from bind import require,DIGEST
from repeat import Route,command,portable,labels,tag,archive,inventory
import shlex

HERE=Path(__file__).resolve().parent
TASKS='sh/midcopy7/run sh/third/run sh/suffix_all/run sh/early_close/run py/weakfive/fourth_bounds py/small_open/verify py/six_front/active py/six_positions/threshold sh/v3third/mass py/positions/check py/between/check'.split()
DEST=WORK/'repeat/sample01'

def historical():
    present={sha(p) for p in HERE.glob('*.py')}
    data=[['digest','batch','role','calls']]
    for path in sorted(WORK.glob('*/queue.json')):
        obj=json.loads(path.read_bytes())
        for k in ('runner','checker','catalogue','earlier','helper'):
            if k in obj and obj[k] not in present:
                data.append([obj[k],path.parent.name,k,str(len(obj['jobs']))])
    require(len({r[0] for r in data[1:]})==8,'dispatch history')
    return data

def sampled(done):
    state=json.loads((DEST/'spec.json').read_bytes())
    require(state==dict(snapshot='bind22',tasks=TASKS,launcher=sha(HERE/'repeat.py'),
                        runner=sha(HERE/'replay.py')),'sample invocation')
    data=[['route','original_batch','original_log','fresh_log','markers','source','record']]
    for task in TASKS:
        row=done[task]
        dest=DEST/row['kind']/tag(row['job'])
        rec=json.loads((dest/'result.json').read_bytes())
        require(rec['result']=='PASS' and rec['exit_code']==0 and rec['job']==row['job'] and
                rec['source_sha256']==sha(archive(row)) and rec['driver_sha256']==row['driver_sha256']
                and portable(command(row))==portable(shlex.split(rec['command'])),task)
        digest=sha(dest/'replay.log')
        require(digest==rec['log_sha256'],task)
        markers=labels(dest/'replay.log')
        Route(row).panels(row['job'],markers)
        data.append([task,row['batch'],row['log_sha256'],digest,str(len(markers)),rec['source_sha256'],
                     sha(dest/'result.json')])
    return data

def confirm(data,where,create):
    path=HERE/(where+'.tsv')
    if create:
        with path.open('x',newline='') as out:csv.writer(out,delimiter='\t',lineterminator='\n').writerows(data)
    else:
        with path.open(newline='') as f:require(list(csv.reader(f,delimiter='\t'))==data,where)

def run(create):
    require(sha(BASE)==DIGEST,'baseline')
    done=inventory('bind22')
    old=historical()
    comparisons=sampled(done)
    confirm(old,'dispatch_history',create)
    confirm(comparisons,'sample01',create)
    print('[PASS] 8 unavailable historical harness digests identified,',len(comparisons)-1,
          'fresh comparisons,',sum(int(r[4]) for r in comparisons[1:]),'identical ordered markers')
if __name__=='__main__':
    try:
        require(sys.argv[1:] in ([],['--create']),'arguments')
        run(bool(sys.argv[1:]))
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:120])
        raise SystemExit(1)
