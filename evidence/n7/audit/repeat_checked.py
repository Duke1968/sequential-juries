"""Reproduce arbitrary bound invocations using one preserved launcher and fresh extractions."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import argparse,csv,json,re,shlex,sys
from replay import WORK,BASE,sha,execute
from bind import DIGEST,require,LATE,PEND

HERE=Path(__file__).resolve().parent
def tag(job):
    return job.replace('/','--').replace(':','--')

def command(r):
    path,*args=r['job'].split(':')
    require(re.fullmatch(r'[a-zA-Z0-9_]+(?:/[a-zA-Z0-9_]+)*',path),'path')
    source='n7/'+path+'.'+r['kind']
    require(source==r['source'] and all(re.fullmatch(r'[-a-zA-Z0-9_]+',s) for s in args),'source')
    if r['kind']=='sh':
        return ['bash' if path in ('six_thirdx/run','six_weakop/run') else 'sh',source,*args]
    require(r['kind']=='py','kind')
    wrapper='rebuild_probe.sh' if r['batch']=='pydep02' else (
        'late_probe.sh' if r['batch']=='pyextra01' and r['job'] in LATE else '')
    if wrapper:
        require(not args,'wrapper parameters')
        return ['sh',str(HERE/wrapper),sys.executable,source]
    return [sys.executable,'-B',source,*args]

def archive(r):
    return WORK/'repair04/revision.zip' if r['batch']=='repair04' else BASE

def labels(log):
    with log.open(errors='replace') as f:
        return [s.strip() for s in f if s.startswith('[PASS]')]

# Every mathematical field and marker position must agree. Only these seven
# programs append process time from clock() to some of their success markers.
TIMED = {'seven_highfour/run':27, 'seven_lowfour/run':6,
         'seven_midlows/run':36, 'seven_thirdinc/run':17,
         'seven_thirdlow/run':96, 'seven_twohigh/run':4, 'third_halves/run':28}
CPU = re.compile(r'(?<= cpu) ?[0-9]+(?:\.[0-9]+)?(?:e[+-][0-9]+)?\Z')

def comparison(job, lines):
    if job not in TIMED:
        return lines
    canonical=[]
    seen=0
    for line in lines:
        text,n=CPU.subn('<time>',line)
        seen+=n
        canonical.append(text)
    require(seen==TIMED[job],job+' CPU field count')
    return canonical

class Route:
    def __init__(self,r):
        self.r=r
        self.dir=WORK/r['batch']/tag(r['job'])
    def command(self,job):
        require(self.r['job']==job,job)
        return command(self.r)
    def panels(self,job,passed):
        log=self.dir/'replay.log'
        require(passed and sha(log)==self.r['log_sha256'] and
                comparison(job,passed)==comparison(job,labels(log)),job+' output')
        return {'products':len(passed)}

def portable(cmd):
    if cmd[1]=='-B':
        require(Path(cmd[0]).name.startswith('python'),'interpreter')
        return ['python3']+cmd[1:]
    if Path(cmd[1]).name in ('late_probe.sh','rebuild_probe.sh'):
        require(Path(cmd[2]).name.startswith('python'),'probe')
        return [cmd[0],Path(cmd[1]).name,'python3',cmd[3]]
    return cmd

def inventory(snapshot):
    require(sha(BASE)==DIGEST and re.fullmatch(r'bind[0-9]+',snapshot),'archive')
    with (HERE/('evidence-'+snapshot+'.tsv')).open(newline='') as f:
        rows=[r for r in csv.DictReader(f,delimiter='\t') if r['status']!='RECHECKED']
    require(len(rows)==len({(r['kind'],r['job']) for r in rows})==351,'scope')
    done={}
    with ZipFile(BASE) as base,ZipFile(WORK/'repair04/revision.zip') as revision:
        digests={path:sha(path) for path in {archive(r) for r in rows}}
        for r in rows:
            cmd=command(r)
            z=base if archive(r)==BASE else revision
            require(sha256(z.read(r['source'])).hexdigest()==r['source_sha256'],'source '+r['job'])
            if r['status'] in PEND:continue
            route=Route(r)
            record=json.loads((route.dir/'result.json').read_bytes())
            require(portable(cmd)==portable(shlex.split(record['command'])) and
                    record['source_sha256']==digests[archive(r)] and record['exit_code']==0,
                    'invocation '+r['job'])
            driver=sha(Path(cmd[1])) if Path(cmd[1]).is_absolute() else r['source_sha256']
            require(driver==record['driver_sha256']==r['driver_sha256'],'driver '+r['job'])
            route.panels(r['job'],labels(route.dir/'replay.log'))
            done[r['kind']+'/'+r['job']]=r
    print('[PASS]',len(rows),'routes,',len(done),'bound comparisons,',len(rows)-len(done),'open',flush=True)
    return done

def repeat(args):
    done=inventory(args.snapshot)
    if args.all:
        require(not args.tasks and len(done)==351,'complete scope')
        args.tasks=sorted(done)
    if not args.tasks:
        require(not args.dest,'no tasks')
        return
    require(args.dest and re.fullmatch(r'[a-z0-9_-]+',args.dest) and
            len(set(args.tasks))==len(args.tasks) and set(args.tasks)<=done.keys(),'task selection')
    root=WORK/'repeat'/args.dest
    root.mkdir(parents=True)
    with (root/'spec.json').open('x') as f:
        json.dump(dict(snapshot=args.snapshot,tasks=args.tasks,launcher=sha(Path(__file__)),
                       runner=sha(HERE/'replay.py')),f,indent=2)
    for task in args.tasks:
        r=done[task]
        folder=root/r['kind']
        folder.mkdir(exist_ok=True)
        a=archive(r)
        require(execute(r['job'],a,folder,sha(a),Route(r)),task)
        d=folder/tag(r['job'])
        fresh=json.loads((d/'result.json').read_bytes())
        require(fresh['driver_sha256']==r['driver_sha256'] and fresh['result']=='PASS' and
                fresh['log_sha256']==sha(d/'replay.log'),'fresh output')
    print('[PASS]',len(args.tasks),'fresh executions with matching ordered results (excluding CPU time)')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('snapshot')
    ap.add_argument('--dest')
    ap.add_argument('--tasks',nargs='+',default=[])
    ap.add_argument('--all',action='store_true')
    try:repeat(ap.parse_args())
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:170])
        raise SystemExit(1)
