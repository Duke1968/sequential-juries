"""Seventh-vote exchange. Verify the correction and replay the four affected roots."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from tempfile import TemporaryDirectory
from subprocess import run
from sympy import symbols,cancel
from replay import BASE,ROOT,WORK,sha
from repair_ranks import changes as previous
import os,sys

FILE='n7/unit_below/README.md'
OLD='d7534b705cc374a2f1df340702e931ea6c51abdc28c6ce819702eb3b4404ac09'
BEFORE=r"""Indeed it is nonpositive for $e\le x$, and otherwise equals
$$
 \frac{e-x}{4e}\left[(A-2Ns)(e-x)-Ns(x-y)\right].
$$
Use $(e-x)/e\le f$.""".encode()
AFTER=r"""Indeed the difference is nonpositive for $e\le x$. Otherwise $z=e-x\in(0,1]$ and $y\le x$, so
$$
 [Og(e,x)]=\frac{Az^2-Ns(2z+x-y)}{4e}
 \le \frac{z}{4e}\left[(A-2Ns)z-Ns(x-y)\right].
$$
The slack is $Ns(1-z)(2z+x-y)/(4e)\ge0$. Use $z/e\le f$ and $z\le f$.""".encode()

def require(ok,what):
    if not ok:raise ValueError(what)

def changes():
    with ZipFile(BASE) as source:
        data=source.read(FILE)
    require(sha256(data).hexdigest()==OLD and data.count(BEFORE)==1,'archived unit argument')
    new=sha256(data.replace(BEFORE,AFTER)).hexdigest()
    require(sha(ROOT/FILE)==new,'replacement unit argument')
    return {**previous(), FILE:(OLD,new)}

def algebra():
    A,N,s,x,e,h=symbols('A N s x e h')
    O=N+A*h
    y=x-s*h
    z=e-x
    actual=(O*z**2-N*(e-y)**2)/(4*e*h)
    bound=z*((A-2*N*s)*z-N*s*(x-y))/(4*e)
    require(cancel(actual-(A*z**2-N*s*(2*z+x-y))/(4*e))==0,'active identity')
    require(cancel(bound-actual-N*s*(1-z)*(2*z+x-y)/(4*e))==0,'slack')
    require(cancel(actual.subs(e,x)+N*h*s**2/(4*x))==0,'threshold')
    print('[PASS] exact terminal identity, slack and clipping threshold',flush=True)

def fresh(revisions):
    require(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','frozen source')
    with ZipFile(BASE) as src, TemporaryDirectory() as tmp:
        folder=Path(tmp)
        src.extractall(folder)
        for name,(old,new) in revisions.items():
            require(sha(folder/name)==old and sha(ROOT/name)==new,'repair '+name)
            (folder/name).write_bytes((ROOT/name).read_bytes())
        env={k:v for k,v in os.environ.items() if not k.startswith('PYTHON')}
        env.update(PYTHON=sys.executable,PYTHONNOUSERSITE='1',PYTHONDONTWRITEBYTECODE='1')
        result=run(['sh','n7/unit_below/run.sh'],cwd=folder,env=env,capture_output=True,text=True)
        require(result.returncode==0 and '[FAIL]' not in result.stdout+result.stderr,'unit_below execution')
        old=WORK/'full01/unit_below--run/replay.log'
        with old.open() as f:prior=[x.strip() for x in f if x.startswith('[PASS]')]
        new=[x.strip() for x in result.stdout.splitlines() if x.startswith('[PASS]')]
        require(new==prior and len(new)==6,'unit_below records')
        from legacy_panels import match
        require(match('unit_below/run',new)==(4,1812742,42,0),'unit_below coverage')
        print('[PASS] all six replay records from the revised source, 1812742 leaves, depth 42')

if __name__=='__main__':
    try:
        algebra()
        repairs=changes()
        print('[PASS] eighth correction pinned',repairs[FILE][1],flush=True)
        if '--fresh' in sys.argv:fresh(repairs)
    except (ValueError,OSError,KeyError) as e:
        print('[FAIL]',str(e)[:160])
        raise SystemExit(1)
