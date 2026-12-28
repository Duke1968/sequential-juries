"""Reconstruct the two fixed-incumbent amendments and replay their control driver."""
from hashlib import sha256
import os
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from repair_unit import changes as previous
from replay import BASE,ROOT,WORK,sha
from bind import DIGEST

EDITS={
    'n7/EIGHT_ORDERS.md':(
        '876378273cf91f344e22cca96611623292832ddd09534e575a627ffe8b619084',
        "We may thus assume every optimum is fully informative.",
        "For tie recovery, fix an arbitrary maximizing word. If it contains a copier, the [six-list extension](six_positions/seven.md) represents its informative subsequence and the [slot test](six_all/slots.md) recovers its placements. Otherwise apply the following comparisons to this fully informative word, even if another maximizer contains a copier."),
    'n7/v3quarter/README.md':(
        'c504beff3aa48572a307c01f92ff6326914327927c816e88b66bb5b9834b7dc8',
        "If a maximizing order has a voter who copies on every live history, the\n[six-list extension](../six_positions/seven.md) gives a member of\n$\\mathcal C$ with the same score. This includes indifference at the\ncopying threshold. Hence assume every maximizing order is fully informative.",
        "Fix any maximizing order. If a voter copies on every live history,\nthe [six-list extension](../six_positions/seven.md) represents its\ninformative subsequence in a winning member of $\\mathcal C$. Equality\nat a copying threshold counts as copying. Otherwise this order is fully\ninformative. Apply the following exclusions to it regardless of ties.")
}

def require(ok,why):
    if not ok:raise ValueError(why)

def changes():
    revisions=previous()
    with ZipFile(BASE) as z:
        for name,(old,a,b) in EDITS.items():
            src=z.read(name)
            require(sha256(src).hexdigest()==old and src.count(a.encode())==1,'proof anchor '+name)
            new=sha256(src.replace(a.encode(),b.encode())).hexdigest()
            require(sha(ROOT/name)==new and name not in revisions,'revised proof '+name)
            revisions[name]=(old,new)
    return revisions

def fresh(revisions):
    require(sha(BASE)==DIGEST,'frozen source')
    with ZipFile(BASE) as src, TemporaryDirectory(dir=WORK) as tmp:
        root=Path(tmp)
        src.extractall(root)
        for name,(old,new) in revisions.items():
            require(sha(root/name)==old,'unexpected original')
            (root/name).write_bytes((ROOT/name).read_bytes())
            require(sha(root/name)==new,'unexpected result')
        env={k:v for k,v in os.environ.items() if not k.startswith('PYTHON')}
        env.update(PYTHON=sys.executable,PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1')
        result=run(['sh','n7/check_eight.sh','audit'],cwd=root,env=env,capture_output=True,text=True)
        require(result.returncode==0 and '[FAIL]' not in result.stdout+result.stderr,'control driver')
        log=WORK/'audit01'/'check_eight--audit'/'replay.log'
        with log.open() as f:records=[s.strip() for s in f if s.startswith('[PASS]')]
        markers=[s.strip() for s in result.stdout.splitlines() if s.startswith('[PASS]')]
        require(markers==records and len(markers)==18,'control outputs')
        print('[PASS] fresh amended control driver, 18 matching outputs',sha256(result.stdout.encode()).hexdigest())

if __name__=='__main__':
    try:
        revisions=changes()
        for name in EDITS:
            print('[PASS]',name,revisions[name][1],flush=True)
        if '--fresh' in sys.argv:fresh(revisions)
    except (OSError,KeyError,ValueError) as error:
        print('[FAIL]',str(error)[:140])
        raise SystemExit(1)
