"""Audit compiler dispatch from the frozen drivers. Dry trace only, never solver evidence."""
import csv
from collections import Counter,defaultdict
from pathlib import Path
import os
from hashlib import sha256
import shlex
from shutil import which
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from replay import BASE, sha, extract
from bind import DIGEST
from scope import RUNS, EXPECTED
from sweep import command
HERE=Path(__file__).resolve().parent

# In a separate extraction expand each archived script's default or requested arguments.
# Stand-ins emit only routing events. The real compiler then computes header dependencies.
ARGS=r'''#!/bin/sh
set -eu
log(){
    printf '%s' "$1" >> "$ROUTE"
    shift
    for a do printf '\t%s' "$a" >> "$ROUTE"; done
    printf '\n' >> "$ROUTE"
}
case "$0" in
 */grep)
    # The sole filter of solver output, in q2promote. There is no solver output here.
    test "$JOB" = q2promote/run || exit 3
    log filter "$1"
    exit 0 ;;
 */python|*/python3)
    log py "$PWD" "$@"
    exit 0 ;;
esac
log cc "$PWD" "$@"
while test "$#" -ge 2; do
    if test "$1" = -o; then
        cat > "$2" <<'BIN'
#!/bin/sh
printf 'run\t%s\t%s' "$PWD" "$0" >> "$ROUTE"
for a do printf '\t%s' "$a" >> "$ROUTE"; done
printf '\n' >> "$ROUTE"
BIN
        chmod +x "$2"
        exit 0
    fi
    shift
done
exit 4
'''
def need(ok,why):
    if not ok:raise ValueError(why)

def setup(p):
    for name in ['c++','g++','clang++','python','python3','grep']:
        (p/name).write_text(ARGS)
        (p/name).chmod(0o755)
    return dict(os.environ,PATH=str(p)+os.pathsep+os.environ['PATH'],TMPDIR=str(p),
                PYTHON=str(p/'python3'),CXX=str(p/'c++'),ROUTE=str(p/'routing.tsv'),
                PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1')

def trace(job,root,env):
    log=Path(env['ROUTE'])
    log.write_text('')
    proc=subprocess.run(command(job),env=dict(env,JOB=job),cwd=root,text=True,capture_output=True,timeout=60)
    need(not proc.returncode,(job,proc.returncode,proc.stderr[:90]))
    py=0
    commands=[]
    scripts=[]
    called={}
    def fix(cwd,p):return (Path(cwd)/p).resolve()
    with log.open() as f:
        for s in f:
            row=s.rstrip('\n').split('\t')
            if row[0]=='filter':continue
            op,cwd,*args=row
            if op=='cc':
                place=args.index('-o')
                target=fix(cwd,args[place+1])
                flags=args[:place]+args[place+2:]
                source,=[x for x in flags if x.endswith('.cpp')]
                unit=str(fix(cwd,source).relative_to(root))
                commands.append((cwd,unit,source,flags))
                called[target]=len(commands)-1
            elif op=='py':
                if '-c' in args:continue
                py+=1
                for a in args:
                    if fix(cwd,a) in called:
                        scripts.append((called[fix(cwd,a)],'probe'))
            elif op=='run':
                scripts.append((called[fix(cwd,args[0])],shlex.join(args[1:]) or 'default'))
            else:raise ValueError(op)
    if job in ('early_close/run','open_pair/run','suffix_refined/run'):
        need(not commands and py>0,job+' Python dispatch')
    else:
        need(commands,job+' no compiler event')
    return commands,scripts

def dependencies(cwd,unit,src,args,root):
    command=[which('c++'),*args,'-MM','-MT','target']
    p=subprocess.run(command,text=True,capture_output=True,cwd=cwd,timeout=60)
    need(p.returncode==0,(unit,'dependency extraction',next((s[:100] for s in p.stderr.splitlines() if 'error:' in s),'')))
    out=shlex.split(p.stdout.replace('\\\n',' '))
    need(out[0]=='target:',unit+' target')
    paths=sorted(set(str((Path(cwd)/v).resolve().relative_to(root)) for v in out[1:]))
    need(unit in paths,unit+' unresolved')
    return paths

def generate(root,temp,headers):
    env=setup(temp)
    for name in ['CPLUS_INCLUDE_PATH','CPATH','C_INCLUDE_PATH','PYTHONPATH']:
        env.pop(name,None)
    jobs=sorted(set(RUNS)|set(EXPECTED))
    need(len(jobs)==199,'schedule size')
    tasks=[]
    for job in jobs:
        commands,calls=trace(job,root,env)
        for i,(cwd,unit,src,args) in enumerate(commands):
            invoked=[mode for j,mode in calls if j==i]
            tasks.append((job,i,cwd,unit,src,args,invoked))
    print('[PASS]',len(jobs),'dry shell expansions,',len(tasks),'compiler calls,',len(set(t[3] for t in tasks)),'translation units',flush=True)
    if not headers:return []
    rows=[]
    for job,i,cwd,unit,src,args,modes in tasks:
        need('-ftrapv' in args and '-fwrapv' not in args and '-DNDEBUG' not in args,(job,unit,'unsafe options'))
        inputs=dependencies(cwd,unit,src,args,root)
        flags=' '.join(arg for arg in args if arg.startswith(('-std=', '-O','-D','-U','-f','-m')))
        rows.append(dict(job=job,step=str(i+1),unit=unit,sha256=sha(root/unit),options=flags,
                         dispatch=str(len(modes)),commands=' | '.join(modes),inputs=' '.join(inputs)))
    return rows

def check(write,headers=True):
    need(sha(BASE)==DIGEST,'source archive')
    with extract(BASE) as root, TemporaryDirectory(prefix='cpp-route-') as tmp:
        rows=generate(root.resolve(),Path(tmp).resolve(),headers)
    if not headers:return
    with ZipFile(BASE) as z:files={n for n in z.namelist() if n.endswith(('.cpp','.hpp'))}
    reached={name for row in rows for name in row['inputs'].split()}
    need(reached<=files,'external local header')
    print('[PASS]',len(reached),'preprocessed inputs,',len(files-reached),'outside these drivers,',
          sum(r['dispatch']=='0' for r in rows),'compile calls without visible dispatch')
    name=HERE/'cpp_jobs.tsv'
    if write and not name.exists():
        with name.open('x',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t')
            w.writeheader()
            w.writerows(rows)
    else:
        with name.open(newline='') as f:need(rows==list(csv.DictReader(f,delimiter='\t')),'compiler record mismatch')

if __name__=='__main__':
    try:check('--create' in sys.argv,'--trace-only' not in sys.argv)
    except Exception as e:
        import traceback
        print('[FAIL]',type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno,str(e)[:180])
        sys.exit(1)
