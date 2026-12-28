"""Verify the 2^40 fixed-point certificates and reconcile all 2^24 driver panels."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run,check_output
from fractions import Fraction as F
import re,shutil
from zipfile import ZipFile
from legacy_panels import match
from replay import WORK,ROOT,BASE,sha

def require(test,why):
    if not test:raise ValueError(why)

def sharp():
    C,c,t,s,u,v=F(7,4),F(13,8),F('.38'),F('.3'),F(25,32),F(19,40)
    D=lambda x,h,t:2-t*x*(h+x)
    K=lambda x,h,t:(h-x)/D(x,h,t)
    require(t>F(64,169) and D(u,C,t)>F('1.24') and c-u>F('.84'),'Sharp dissent mass')
    require(K(u,c,s)>F('.55') and K(v,C,t)<F('.80'),'Sharp incoming prior')
    require(K(F('.55'),1,t)<F('.27') and F('.2')*D(F('.8'),1,t)/4>F('.072'),'Sharp dissent')
    require(F('.84')*F('1.24')*F('.072')*F('.53')**2/(16*F('.8'))>F(1,640),'Sharp loss')
    print('[PASS] Sharp constants with exact rational endpoints')

def old():
    with ZipFile(BASE) as z:
        for f in ('small_open/pair.cpp','small_open/pair.sh','small_close/verify.cpp','small_close/run.sh'):
            require(z.read('n7/'+f)==(ROOT/'n7'/f).read_bytes(),'source '+f)
    for name,expected in [('small_open/pair',(2,25760,37,0)),('small_close/run',(9,70649,44,0))]:
        with (WORK/'full01'/name.replace('/','--')/'replay.log').open() as f:
            rows=[s.strip() for s in f if s.startswith('[PASS]')]
        require(match(name,rows)==expected,'receipt '+name)
    print('[PASS] 11 original opening and tie panels with 96409 positive leaves')

def rerun():
    code=Path(__file__).with_suffix('.cpp')
    require(sha(code)=='538f00640225cce7f456b035f2a1f1b8db01358468aaa2b75d21d7a3ead89cec','independent source')
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/'run'
        cmd=['clang++','-std=c++17','-ftrapv','-O3']
        if shutil.which('xcrun'):
            sdk=check_output(['xcrun','--show-sdk-path'],text=True).strip()
            cmd+=['-isystem',sdk+'/usr/include/c++/v1']
        r=run(cmd+[str(code),'-o',str(exe)],capture_output=True,text=True)
        if r.returncode:
            for line in r.stderr.splitlines():
                if 'error:' in line:print(line)
            raise ValueError('compilation')
        r=run([str(exe)],capture_output=True,text=True)
        require(r.returncode==0 and len(r.stdout.splitlines())==11,'independent traversal')
        data=[]
        for i,line in enumerate(r.stdout.splitlines()):
            m=re.fullmatch(r'\[PASS\] case (\d+) positive (\d+) empty (\d+) depth (\d+) slack (\d+)',line)
            require(m is not None,'case markers')
            tag,positive,empty,d,slack=map(int,m.groups())
            require(tag==i and positive>0 and d<85 and slack>0,'nonpositive case')
            data.append((positive,empty,d,slack))
        n,e,d,g=zip(*data)
        require((sum(n),sum(e),max(d),min(g))==(90171,46,44,76258),'new certificate totals')
        print('[PASS] independent traversal',sum(n),'positive leaves,',sum(e),'empty, depth',max(d),'minimum slack',min(g),'/ 2^40')

if __name__=='__main__':
    try:sharp();old();rerun()
    except (ValueError,OSError,AssertionError) as e:
        print('[FAIL]',str(e)[:180])
        raise SystemExit(1)
