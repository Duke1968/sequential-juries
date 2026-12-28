"""Extra diagnostics for every scheduled C++ compile. Never accept a solver from compilation alone."""
from collections import Counter
from pathlib import Path
import csv,os,re,shlex,shutil,subprocess,sys
from bind import require,DIGEST
from replay import BASE,WORK,sha,extract

HERE=Path(__file__).resolve().parent
FLAGS=('-Wall -Wformat=2 -Wconversion -Wno-sign-conversion -Wno-unused-parameter '
       '-Wno-unused-function -Wno-unused-variable -Wno-unused-but-set-variable '
       '-Wno-missing-braces -Wunsequenced -Wshift-overflow -Wshift-sign-overflow '
       '-Wshift-count-negative -Wshift-count-overflow -Wshift-negative-value '
       '-Wnull-dereference -Wtautological-constant-out-of-range-compare '
       '-Wabsolute-value -Wdivision-by-zero -Warray-bounds -Wuninitialized '
       '-fno-color-diagnostics -fno-caret-diagnostics -fsyntax-only').split()
def compile_all(batch):
    require(sha(BASE)==DIGEST and sha(HERE/'cpp_jobs.tsv')==
            '18f23d913d74fc1d04455d80b1e884bbc0f13dbef08f0411a163a5067bba7230','frozen inputs')
    require(re.fullmatch('[a-z0-9_-]+',batch),'name')
    dest=WORK/batch
    dest.mkdir()
    env={k:v for k,v in os.environ.items() if k not in ['CPATH','CPLUS_INCLUDE_PATH','C_INCLUDE_PATH','PYTHONPATH']}
    cmd=[shutil.which('c++')]
    compiler=subprocess.check_output(cmd+['--version'],text=True).splitlines()[0]
    if sys.platform=='darwin' and shutil.which('xcrun'):
        cmd+=['-isystem',subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()+'/usr/include/c++/v1']
    with (HERE/'cpp_jobs.tsv').open(newline='') as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    require(len(rows)==375,'jobs')
    with extract(BASE) as root,(dest/'results.tsv').open('x',newline='') as receipt,(dest/'messages.tsv').open('x',newline='') as diag:
        results=csv.writer(receipt,delimiter='\t',lineterminator='\n')
        results.writerow(('job','step','unit','flags','compiler','status','diagnostics'))
        messages=csv.writer(diag,delimiter='\t',lineterminator='\n')
        messages.writerow(('job','step','source','line','column','category','text'))
        counts=Counter()
        for i,row in enumerate(rows):
            unit=root/row['unit']
            require(sha(unit)==row['sha256'],row['unit'])
            options=shlex.split(row['options'])
            require('-ftrapv' in options and all(x in ['-O3','-std=c++17','-ftrapv'] or
                    re.fullmatch(r'-D[A-Z0-9_]+',x) for x in options),'compiler options')
            p=subprocess.run([*cmd,*options,*FLAGS,str(unit)],cwd=unit.parent,
                             capture_output=True,text=True,env=env,timeout=120)
            count=0
            for line in p.stderr.splitlines():
                if 'warning:' not in line and 'error:' not in line:continue
                reason=re.fullmatch(r'(.+):(\d+):(\d+): (warning|error): (.*?)(?: \[(-W[\w-]+)\])?',line)
                require(reason,line[:141])
                source,num,col,level,detail,flag=reason.groups()
                src=Path(source)
                if not src.is_absolute():src=unit.parent/src
                source=str(src.resolve().relative_to(root))
                require(level=='warning' and flag,source+':'+num+' '+detail[:94])
                messages.writerow([row['job'],row['step'],source,num,col,flag,detail.replace(str(root),'$BASE')])
                count+=1
                counts[flag]+=1
            require(not p.returncode and not p.stdout,'failed '+row['unit'])
            results.writerow([row['job'],row['step'],row['unit'],row['options'],compiler,p.returncode,count])
            if (i+1)%50==0 or i+1==len(rows):
                diag.flush()
                receipt.flush()
                print('[PASS]',i+1,'syntax checks,',sum(counts.values()),'diagnostics for review',flush=True)
    print('[PASS] completed compiler inventory',len(counts),'categories')
if __name__=='__main__':
    try:compile_all(sys.argv[1])
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:160])
        raise SystemExit(1)
