"""Trace the archive's Python sources, including shell loops and external diagnostics."""
import argparse
from collections import defaultdict
import csv
import hashlib
import json
from pathlib import Path
import posixpath
import re
import sys
import subprocess
from zipfile import ZipFile
from replay import WORK,BASE,sha,extract,execute
from scope import PYTHON,KNOWN_PY

AUX={
    'positions/one_weak':[r'q=1, 7 words, [1-9]\d* full scans, \d+ tied, \d+ tied outsiders'],
    'positions/two_weak':[r'q=2, 6 words, [1-9]\d* full scans, \d+ tied, \d+ tied outsiders'],
    'five_inner/check':['five inner 936 exact comparisons'],
    'six_front/check':['two-ballot normalization at 12 exact inputs',
                       r'first-six [1-9]\d* exact improvements and two local obstructions'],
    'six_front/active':['192 active second position checks, local obstruction and joint reversal']}
LIB=set('core/copy_slots core/exact core/pair_rule core/select_order core/six_pool five_close/select_five pair/rule single/rule v3quarter/choose search/probe'.split())
SEARCH=set('adversarial/proposal search/refine twofold/search search/hunt search/points search/scan search/summary search/corner'.split())
EXTRA={'pair_close/run':'pair_close/support pair_close/slope pair_close/scalars pair_close/check',
       'seven_nofifth/run':'seven_nofifth/obstructions seven_smallpair/projection seven_smallpair/bounds seven_midfifth/check seven_highfifth/check',
       'five_positions/run':'five_slope/check'}
RANK=set('positions/rank_partition positions/last_high ranks/check late_high/ranks positions/counts'.split())
WITNESS=set('positions/q3sharp core/verify sharp/verify critical/check four_close/witnesses four/lower single/witnesses'.split())
SELECT=set('core/check_selection core/regional_audit positions/high_scan positions/opening_check positions/one_weak positions/two_weak'.split())
FORMULA=set('critical/slopes critical/interval critical/tied regimes/identities regimes/cluster regimes/cluster_audit suffix/verify five_last/mixed'.split())

def require(ok,label):
    if not ok:
        raise ValueError(label)

def command(job):
    return [sys.executable,'-B','n7/'+job+'.py']

def panels(job,lines):
    patterns=AUX[job]
    require(len(lines)==len(patterns) and all(re.fullmatch(r'\[PASS\] '+p,v)
            for p,v in zip(patterns,lines)),'auxiliary products '+job)
    return dict(products=len(lines))

def collect():
    primary={j.split(':')[0]:j for j in PYTHON}
    with ZipFile(BASE) as z:
        files={name[3:-3] for name in z.namelist() if name.startswith('n7/') and name.endswith('.py')}
        shell={name[3:-3] for name in z.namelist() if name.startswith('n7/') and name.endswith('.sh')}
        codes={k:hashlib.sha256(z.read('n7/'+k+'.py')).hexdigest() for k in sorted(files)}
    links=defaultdict(set)
    with extract(BASE) as root:
        p=subprocess.run(['rg','-H','--no-heading','--color','never',r'\.py\b|-m n7\.|^py [\w.]+|for file in support']+
            ['n7/'+name+'.sh' for name in sorted(shell)],cwd=root,capture_output=True,text=True,check=True)
        for l in p.stdout.splitlines():
            fn,body=l.split(':',1)
            name=fn[3:-3]
            for path in re.findall(r'''(?:^|[\s'"])([\w./]+)\.py\b''',body):
                if path.startswith('n7/'):path=path[3:]
                else:path=posixpath.normpath(posixpath.join(posixpath.dirname(name),path))
                if path in files:links[path].add(name)
            for mod in re.findall(r'-m n7\.([\w.]+)',body):
                if mod.replace('.','/') in files:links[mod.replace('.','/')].add(name)
        for name,jobs in EXTRA.items():
            for j in jobs.split():
                token=j.split('/')[-1] if name=='pair_close/run' else j.replace('/','.') if name=='seven_nofifth/run' else '../'+j+'.py'
                require(any(l.startswith('n7/'+name+'.sh:') and token in l for l in p.stdout.splitlines()),'indirect shell edge '+j)
                links[j].add(name)
    assigned=set(primary)|set(AUX)|set(links)|LIB|(files&SEARCH)
    require(files==assigned,'unassigned Python '+str(sorted(files^assigned)))
    require(len(files)==389 and len(primary)==142,'archive inventory')
    data=[]
    for f in sorted(files):
        category=('library' if f in LIB else 'exploration' if f in SEARCH else
                  'rank' if f in RANK else 'witness' if f in WITNESS else
                  'selector tests' if f in SELECT else 'symbolic or mixed' if f in KNOWN_PY|FORMULA else
                  'shell component' if f not in primary and f not in AUX else 'review or diagnostic')
        data.append((f+'.py',codes[f],category,primary.get(f,''),f if f in AUX else '',' '.join(sorted(links.get(f,())))))
    with Path(__file__).with_name('python_sources.tsv').open('w',newline='') as file:
        w=csv.writer(file,delimiter='\t',lineterminator='\n')
        w.writerow(('source','sha256','scope','scheduled_python','supplementary_python','shell_references'))
        w.writerows(data)
    print('[PASS]',len(data),'archived Python paths,',len(primary),'catalogued invocations,',
          len(AUX),'additional,',len(links),'with shell references',flush=True)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--batch')
    args=parser.parse_args()
    collect()
    if not args.batch:return
    require(re.fullmatch(r'[a-zA-Z0-9_-]+',args.batch),'invalid batch')
    dest=WORK/args.batch
    dest.mkdir(parents=True)
    p=Path(__file__)
    digest=sha(BASE)
    info=dict(archive=digest,group='outside',jobs=list(AUX),workers=1,
              runner=sha(p.with_name('replay.py')),checker=sha(p))
    (dest/'queue.json').write_text(json.dumps(info,indent=2)+'\n')
    result=[execute(job,BASE,dest,digest,sys.modules[__name__]) for job in AUX]
    require(all(result),'auxiliary Python checks')

if __name__=='__main__':
    try:main()
    except (OSError,ValueError) as exc:
        print('[FAIL]',str(exc)[:195])
        raise SystemExit(1)
