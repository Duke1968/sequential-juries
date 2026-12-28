"""Replay the auxiliary split threshold with a different arithmetic and recursion."""
from zipfile import ZipFile
import shutil
import subprocess
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
import sympy as sy
from replay import BASE,ROOT,WORK,sha
from legacy_panels import match

def require(ok,msg):
    if not ok:raise ValueError(msg)

def algebra():
    x,y,z,v,h,t,q,r=sy.symbols('x y z v h t q r')
    d=2+t*v*(h-v)
    K=(h+v)/d
    P=(h+v)*d/(4*h)
    J=K.subs({v:-v})
    def phys(a,b):
        return (b+a)/(2+a*(b-a))
    plus=phys(x/2,y)
    minus=phys(-x/2,y)
    clear=(2+q*(z-q))*(2+r*(z-r))
    tests=[
        d*d*K.diff(h)-2*(1-t*v*v),
        d*d*K.diff(v)-(2-2*t*h*h+t*(v+h)**2),
        d*d*K.diff(t)+v*(h*h-v*v),
        d*d*(2*K.diff(v)-1)-2*t*(3*v*v-h*h)+t*t*v*v*(h-v)**2,
        P*K-(1-P)*J-v,
        P*K+(1-P)*J-(h*h+v*v)/(2*h),
        plus+minus-y*(1+x*x*plus*minus/4),
        (q+r)**2-q*r-(q*q+q*r+r*r),
        (y*(1+x*x*q*r/4))**2-q*r-y*y-q*r*(y*y*(x*x/2+x**4*q*r/16)-1),
        clear*((q-r)-2*(phys(q,z)-phys(r,z)))
          -(q-r)*(2*(z*z-q*q-q*r-r*r)+q*r*(z-q)*(z-r))]
    for i,e in enumerate(tests):
        require(sy.cancel(e)==0,'identity '+str(i))
    print('[PASS]',len(tests),'posterior, mean, derivative and split threshold identities',flush=True)

def inputs():
    with ZipFile(BASE) as z:
        for part in ('weak_threshold/separation.cpp','weak_threshold/separation.sh',
                     'weak_threshold/separation.md','early_two/verify.cpp'):
            path='n7/'+part
            require(sha(ROOT/path)==sha256(z.read(path)).hexdigest(),path)
    folder=WORK/'full01'/'weak_threshold--separation'
    with (folder/'replay.log').open() as f:
        markers=[s.strip() for s in f if s.startswith('[PASS]')]
    require(markers==['[PASS] four-vote separation, 9904324 visits, 4952162 leaves, depth 43']
            and match('weak_threshold/separation',markers)==(1,9904324,43,0),'original cover')
    print('[PASS] four frozen sources and original 4952162 leaves at scale 2^26',flush=True)

def run():
    cpp=Path(__file__).resolve().with_suffix('.cpp')
    require(sha(cpp)=='45938f621d1edb3582357c74e189c22437e934e70e3a39eb8614cc904ea94633','independent source')
    with TemporaryDirectory(dir=WORK) as tmp:
        cmd=['clang++' if shutil.which('clang++') else 'c++','-std=c++17','-O3','-ftrapv','-Wall','-Wextra','-Werror']
        if shutil.which('xcrun'):
            sdk=subprocess.check_output(['xcrun','--show-sdk-path'],text=True).strip()
            cmd+=['-isystem',sdk+'/usr/include/c++/v1']
        exe=str(Path(tmp)/'verify')
        result=subprocess.run(cmd+[str(cpp),'-o',exe],capture_output=True,text=True)
        if result.returncode:
            for s in result.stderr.splitlines():
                if 'error:' in s:print(s)
            raise ValueError('compile failure')
        result=subprocess.run([exe],capture_output=True,text=True)
        require(result.returncode==0 and result.stdout.strip()==
                '[PASS] 2^30 magnitude 10654991 visited 5327496 strict 0 empty depth 44 least 1','fresh traversal')
        print(result.stdout.strip())

if __name__=='__main__':
    try:
        algebra()
        inputs()
        run()
    except Exception as e:
        print('[FAIL]',type(e).__name__,str(e)[:130])
        raise SystemExit(1)
