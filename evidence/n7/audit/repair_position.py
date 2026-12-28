"""Rebuild the diagnostic revision from the immutable baseline and retest both paths."""
import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile
import repair_half
from repair_ratio import command, require
from replay import BASE, WORK, ROOT, sha, execute

TARGET='positions/check'
CHANGES={**repair_half.CHANGES,
    'n7/positions/check.py':('aa0f0835afe2cc408fa9914c7893e17c520f52ca78b71d28b4d1cc0b041791b3',
                             '70368cd45025e78dc3d6ff4e035867ab27e1cdf930e874ed586ff6fc7aae15f5'),
    'n7/late_dp/README.md':('077f19f98a88931dd937c0c89cd99ab1a10c057a0afab8d70421f482acf4e4be',
                            'f9f2e16c1000c00a610ceedbaf28388217879d38767defd32739f429731944c1')}
JOBS=(TARGET,'core/check_selection','check_eight:audit')

def panels(job,lines):
    if job!=TARGET:
        return repair_half.panels(job,lines)
    # Four-vote cutoff excludes three late positions. Fourteen samples have C<6/5.
    require(lines==[f'[PASS] 83 full position scans including ties at two precisions, '
                    f'{83*3*720} late-order comparisons, {(83-14)*3} direct likelihood checks'],
            'coverage mismatch')
    return dict(products=1)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--batch',required=True)
    batch=p.parse_args().batch
    require(re.fullmatch('[A-Za-z0-9_-]+',batch),'batch name')
    dest=WORK/batch
    dest.mkdir(parents=True)
    archive=dest/'revision.zip'
    require(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','baseline')
    with ZipFile(BASE) as z, ZipFile(archive,'x') as out:
        require(set(CHANGES)<=set(z.namelist()),'revision inputs')
        for info in z.infolist():
            path=info.filename
            data=z.read(path)
            if path in CHANGES:
                require(hashlib.sha256(data).hexdigest()==CHANGES[path][0],'original '+path)
                data=(ROOT/path).read_bytes()
                require(hashlib.sha256(data).hexdigest()==CHANGES[path][1],'new '+path)
            out.writestr(info,data)
    digest=sha(archive)
    (dest/'revision.json').write_text(json.dumps(dict(changes=CHANGES,base=sha(BASE),archive=digest,
        script=sha(Path(__file__)),jobs=JOBS),indent=2)+'\n')
    with Path(__file__).with_name('position-'+batch+'.tsv').open('x',newline='') as out:
        writer=csv.writer(out,delimiter='\t',lineterminator='\n')
        writer.writerow('job revision_sha256 status driver_sha256 log_sha256 products'.split())
        for job in JOBS:
            ok=execute(job,archive,dest,digest,sys.modules[__name__])
            path=dest/job.replace('/','--').replace(':','--')
            obj=json.loads((path/'result.json').read_text())
            writer.writerow((job,digest,obj['result'],obj['driver_sha256'],obj.get('log_sha256',''),obj.get('products','')))
            out.flush()
            require(ok,'failed '+job)

if __name__=='__main__':
    try:
        main()
    except (OSError,ValueError) as exc:
        print('[FAIL]',str(exc)[:180])
        raise SystemExit(1)
