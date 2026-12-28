"""Verify the derivative repair and replay its dependencies on a one-file revision."""
import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile
from fractions import Fraction as Q
import sympy as sy
from replay import BASE, WORK, ROOT, sha, execute
from earlier import AUDIT

TARGET='n7/critical/interval.md'
OLD='7bf6e223272981ffb1b9ab65c1819908cf15460ee65a8dc70f8098472f4c7a16'
NEW='2e7942daf60efcb4220cec57f78b9d7d4cc69f5918b8d2193e1f08163143b1c1'
TESTS={
    'critical/interval':['algebraic endpoints, exact winners on both sides and 18 interpolation checks'],
    'critical/tied':['sharp suffix, seven differences, two scalar and twelve first-order bounds'],
    'critical/slopes':['sharp suffix envelope, five derivative signs and lower endpoint'],
    'critical/check':[r'both root endpoints against 5,040 permutations, eight near-limit profiles and [1-9]\d* tie tests'],
    'sharp/verify':['scalar root, derivatives and rational endpoint signs',
                    '42 central classes, four copying patterns and six directional signs',
                    r'unique 3456120 at ratio 2\.465197359983933, 5,040 competitors and both state likelihoods'],
    'descending/coefficients':['descending suffix at 5/2, seven rational differences and two univariate bounds'],
    'core/check_selection':[r'58 exact full scans, [1-9]\d* completion checks,',
                            r'[1-9]\d* two-suffix checks, 4 one-bit regional scans,'],
    **AUDIT,
}

def require(c,why):
    if not c:raise ValueError(why)

def algebra():
    w,m,v,A,B=sy.symbols('w m v A B')
    delta=-m*(w-v)**2/(4*w)
    require(sy.cancel(delta.diff(w)+m*(1-v*v/w**2)/4)==0,'joint correction')
    L=(A*w+B/w)/4
    require(sy.cancel((L+delta).diff(w,2)-(B-m*v*v)/(2*w**3))==0,'curvature')
    require(Q('.045')/(2-2*Q('.09'))<Q(1,2),'extrapolated posterior')
    require((Q('.538')+Q('.082')/Q('.91')**2)/4<Q('.16'),'strict slope')
    print('[PASS] correction, second derivative, extrapolated posterior and strict slope',flush=True)

def command(job):
    if job in AUDIT:return ['sh','n7/check_eight.sh','audit']
    return [sys.executable,'-B','n7/'+job+'.py']

def panels(job,lines):
    for pat in TESTS[job]:
        require(sum(bool(re.match(r'\[PASS\] '+pat,s)) for s in lines)==1,'result '+pat)
    return dict(products=len(TESTS[job]))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--batch',required=True)
    batch=ap.parse_args().batch
    require(re.fullmatch(r'[A-Za-z0-9_-]+',batch),'invalid batch')
    algebra()
    root=WORK/batch
    root.mkdir(parents=True)
    archive=root/'revision.zip'
    require(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','baseline')
    require(sha(ROOT/TARGET)==NEW,'unrecognized revision')
    with ZipFile(BASE) as z, ZipFile(archive,'x') as out:
        require(hashlib.sha256(z.read(TARGET)).hexdigest()==OLD,'old text')
        for info in z.infolist():
            src=info.filename
            out.writestr(info,z.read(src) if src!=TARGET else (ROOT/src).read_bytes())
    with ZipFile(BASE) as z, ZipFile(archive) as out:
        require(z.namelist()==out.namelist(),'archive inventory')
        changed=[x for x in z.namelist() if out.read(x)!=z.read(x)]
        require(changed==[TARGET],'revision differences')
        require(hashlib.sha256(out.read(TARGET)).hexdigest()==NEW,'revision data')
    digest=sha(archive)
    (root/'revision.json').write_text(json.dumps(dict(file=TARGET,old=OLD,new=NEW,
        base=sha(BASE),archive=digest,script=sha(Path(__file__)),jobs=list(TESTS)),indent=2)+'\n')
    failed=[]
    with Path(__file__).with_name('ratio-'+batch+'.tsv').open('x',newline='') as output:
        table=csv.writer(output,delimiter='\t',lineterminator='\n')
        table.writerow('job revision_sha256 status driver_sha256 log_sha256 products'.split())
        for job in TESTS:
            ok=execute(job,archive,root,digest,sys.modules[__name__])
            dest=root/job.replace('/','--').replace(':','--')
            data=json.loads((dest/'result.json').read_text())
            table.writerow((job,digest,data['result'],data.get('driver_sha256',''),
                            data.get('log_sha256',''),data.get('products','')))
            output.flush()
            if not ok:failed.append(job)
    require(not failed,'failed jobs '+str(failed))

if __name__=='__main__':
    try:
        main()
    except (OSError,ValueError) as exc:
        print('[FAIL]',str(exc)[:190])
        raise SystemExit(1)
