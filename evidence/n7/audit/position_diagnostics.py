"""Freeze the auxiliary lines of the six-observation shell drivers independently."""
import subprocess
import sys
from replay import BASE, sha, extract
from bind import DIGEST

FOLDERS=('six_all','six_late','six_positions','six_highz','six_sec_order',
         'six_second','six_last','six_inc')

def markers():
    if not __debug__ or sha(BASE)!=DIGEST:
        raise ValueError('archive or interpreter')
    with extract(BASE) as home:
        for name in FOLDERS:
            files=['check.py']+(['symbolic.py'] if name=='six_positions' else [])
            for script in files:
                p=subprocess.run([sys.executable,'-B',script],cwd=home/'n7'/name,
                                 text=True,capture_output=True)
                rows=tuple(x[7:] for x in p.stdout.splitlines() if x.startswith('[PASS] '))
                if not rows or p.returncode or '[FAIL]' in p.stdout+p.stderr:
                    raise ValueError(name+'/'+script)
                for row in rows:
                    yield name,row

if __name__=='__main__':
    try:
        for folder,line in markers():
            print('[PASS]',folder,line,flush=True)
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:128])
        sys.exit(1)
