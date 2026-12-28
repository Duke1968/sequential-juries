"""Check the post-dissent clipping convention and reconstruct the three-text revision."""
import argparse
import csv
import hashlib
import json
import re
import sys
from zipfile import ZipFile
from fractions import Fraction as Q
from pathlib import Path
import sympy as sy
import repair_ratio as prior
from legacy_panels import match
from replay import BASE, WORK, ROOT, sha, execute
from repair_ratio import require

CHANGES={
    prior.TARGET:(prior.OLD,prior.NEW),
    'n7/core/README.md':('9f3fee741b7345d6967ae047c1c593a578316e964ec894043bf9fc55db96a5ef',
                         '153c6cd00fcbf166f5b8b727bacbc47b42b83a964909951b58dc51d8b9726534'),
    'n7/suffix_half/bounds.md':('0b5541a6f56a01932bc9797a9b2f227eaee3f2e337afbb8146669e4d9c9d0fb7',
                               'e6dd4840ad2635756d01887ecadf2df91519faf8007226baaae0730ae22e701a')}
SHELL='suffix_half/run'
JOBS=(SHELL,'core/check_selection','check_eight:audit')

def sign():
    a,b,V,L,J,p,fa,fb,U=sy.symbols('a b V L J p fa fb U')
    A=V+L*(2+L/V)
    extrapolated=(L/b)*(V+L)**2/V
    require(sy.cancel(L*A/b-extrapolated)==0,'signed gain')
    # The only dissent endpoint varied is the one in the descending suffix.
    sec=(p*(fb-fa)/(1-a)+U)/16
    require(sy.cancel(sec.diff(fb)-p/(16*(1-a)))==0,'gain multiplier')
    require(2-Q(1,4)*1*(1+1)>0,'V/a positive')
    for r,a,b,t in [(Q(1,4),Q(3,10),Q(1,3),Q(1,4)),
                     (Q(1,4),Q(3,10),Q(16,41),Q(1,4))]:
        J=(1-r)/(2-t*r*(1+r))
        L=b-J
        V=a*(2-t*J*(b+J))
        require(r<a<b<1 and L<=0<V and L*(V+L)**2/(b*V)<=0,'copying sign')
        require((L==0)==(b==Q(16,41)),'threshold')
    print('[PASS] dissent extrapolation, multiplier, strict copying and equality',flush=True)

def command(job):
    return ['sh','n7/suffix_half/run.sh'] if job==SHELL else prior.command(job)

def panels(job,lines):
    if job!=SHELL:
        return prior.panels(job,lines)
    n,visits,d,zero=match(job,lines)
    require(n==52 and zero==0,'slab coverage')
    require((visits,d)==(330091342,46),'replay difference')
    return dict(products=n,visits=visits,depth=d)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--batch',required=True)
    batch=p.parse_args().batch
    require(re.fullmatch('[A-Za-z0-9_-]+',batch),'batch name')
    sign()
    prior.algebra()
    dest=WORK/batch
    dest.mkdir(parents=True)
    archive=dest/'revision.zip'
    require(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','baseline')
    with ZipFile(BASE) as z, ZipFile(archive,'x') as out:
        for info in z.infolist():
            src=info.filename
            data=z.read(src)
            if src in CHANGES:
                require(hashlib.sha256(data).hexdigest()==CHANGES[src][0],'old '+src)
                data=(ROOT/src).read_bytes()
                require(hashlib.sha256(data).hexdigest()==CHANGES[src][1],'new '+src)
            out.writestr(info,data)
    with ZipFile(BASE) as z, ZipFile(archive) as out:
        require(z.namelist()==out.namelist(),'inventory')
        require({x for x in z.namelist() if out.read(x)!=z.read(x)}==set(CHANGES),'revision diff')
    digest=sha(archive)
    (dest/'revision.json').write_text(json.dumps(dict(changes=CHANGES,base=sha(BASE),archive=digest,
        script=sha(Path(__file__)),jobs=JOBS),indent=2)+'\n')
    failed=[]
    with Path(__file__).with_name('half-'+batch+'.tsv').open('x',newline='') as out:
        writer=csv.writer(out,delimiter='\t',lineterminator='\n')
        writer.writerow('job revision_sha256 status driver_sha256 log_sha256 products'.split())
        for job in JOBS:
            ok=execute(job,archive,dest,digest,sys.modules[__name__])
            path=dest/job.replace('/','--').replace(':','--')
            obj=json.loads((path/'result.json').read_text())
            name=command(job)[-1] if job!=JOBS[-1] else 'n7/check_eight.sh'
            with ZipFile(archive) as z:
                driver=hashlib.sha256(z.read(name)).hexdigest()
            writer.writerow((job,digest,obj['result'],driver,obj.get('log_sha256',''),obj.get('products','')))
            out.flush()
            if not ok:failed.append(job)
    require(not failed,'failed jobs '+str(failed))

if __name__=='__main__':
    try:
        main()
    except (OSError,ValueError) as exc:
        print('[FAIL]',str(exc)[:180])
        raise SystemExit(1)
