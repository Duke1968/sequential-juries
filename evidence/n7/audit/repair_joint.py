"""Verify the single C++ input revision and replay its sole executable dependency."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import os,sys,subprocess,shutil
from bind import DIGEST,require
from replay import ROOT,BASE,WORK,sha,extract

NAME='n7/q4credit/joint.cpp'
OLD='15f6b995bc60cdda67578acae2ea50399522f7121d83f6e72284360f98733af7'
NEW='62dad92d6e530c1f27e2105c9e37e779e66ed8a941da5b830cc6a20406201e88'
LOG='69919d637a875069060f2415cf3fce69ba5df748b96d3ca10a3fef7daad0fc7c'
def matches(name,old,new):
    return old==new if name!=NAME else (old,new)==(OLD,NEW)
def patch(old):
    require(sha256(old).hexdigest()==OLD,'baseline source')
    new=old.replace(b'int x=strtol(',b'const long x=strtol(').replace(
        b'low=high=x;',b'low=high=static_cast<int>(x);')
    require(sha256(new).hexdigest()==NEW==sha(ROOT/NAME),'joint parser')
    return new
def changes():
    from repair_overview import changes as previous
    revisions=previous()
    require(sha(BASE)==DIGEST and NAME not in revisions,'base')
    with ZipFile(BASE) as z:patch(z.read(NAME))
    revisions[NAME]=(OLD,NEW)
    return revisions

def run():
    from compile_review import FLAGS
    from compile_checks import read,HERE
    from legacy_panels import match
    deps=[(r['job'],r['commands']) for r in read(HERE/'cpp_jobs.tsv') if NAME in r['inputs'].split()]
    require(deps==[('q4credit/joint','default')],'dependencies')
    log=WORK/'full01/q4credit--joint/replay.log'
    require(sha(BASE)==DIGEST and sha(log)==LOG,'reference')
    env=dict(os.environ,PYTHON=sys.executable,PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1',CXX='c++')
    for k in ('CPATH','CPLUS_INCLUDE_PATH','C_INCLUDE_PATH','PYTHONOPTIMIZE','PYTHONHOME','PYTHONPATH','CXXFLAGS'):
        env.pop(k,None)
    opts=['c++','-O3','-std=c++17','-ftrapv']
    if sys.platform=='darwin' and shutil.which('xcrun'):
        opts+=['-isystem',subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()+'/usr/include/c++/v1']
    with extract(BASE) as root:
        def call(cmd,status=0):
            p=subprocess.run(cmd,cwd=root,env=env,capture_output=True,timeout=480)
            require(p.returncode==status and not p.stderr,str(cmd[:3])+' '+str(p.returncode))
            return p.stdout
        def build():
            require(not call([*opts,NAME,'-o','one']),'compile')
        src=root/NAME
        revised=patch(src.read_bytes())
        build()
        baseline=log.read_bytes()
        panels=[s for s in baseline.splitlines(keepends=True) if s.startswith(b'[PASS] joint ')]
        require(len(panels)==14,'panels')
        malformed=['4294967296','-4294967296','4294967297','4294967309']
        for n,j in zip(malformed,[0,0,1,13]):
            require(call(['./one',n])==panels[j],'old narrowing')
        print('[PASS] reproduced 4 incorrect manual selections on original target',flush=True)
        src.write_bytes(revised)
        build()
        require(not call([*opts,*FLAGS,NAME]),'new diagnostics')
        invalid=malformed+['-1','14','1.0','','1x','9'*100,'-'+'9'*100]
        for n in invalid:
            require(not call(['./one',n],2),'invalid '+n[:12])
        require(not call(['./one','0','1'],2),'arity')
        allpanels=call(['sh','n7/q4credit/joint.sh'])
        require(allpanels==baseline,'full transcript')
        result=match('q4credit/joint',allpanels.decode().splitlines())
        print('[PASS] full transcript',LOG,result,flush=True)
        for j,expected in enumerate(panels):
            require(call(['./one',str(j)])==expected,'chart '+str(j))
        print('[PASS] 12 rejected inputs, 14 exact individual transcripts, zero revised compiler warnings')
if __name__=='__main__':
    try:run()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:149])
        raise SystemExit(1)
