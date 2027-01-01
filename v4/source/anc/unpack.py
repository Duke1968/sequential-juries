"""Restore the additional v4 evidence, verifying every payload with SHA-256."""
import argparse
import base64
import hashlib
import json
from pathlib import Path, PurePosixPath
from restore import restore as load_honest_evidence

def restore(dst,tables):
    count=external=missing=0
    dst.parent.mkdir(parents=True,exist_ok=True)
    load_honest_evidence(dst)
    with Path(__file__).with_name('additions.jsonl').open(encoding='utf-8') as f:
        for line in f:
            item=json.loads(line)
            path=PurePosixPath(item['file'])
            if not path.parts or path.is_absolute() or '..' in path.parts or '\\' in item['file']:
                raise ValueError('Invalid relative path')
            if 'text' in item:
                data=item['text'].encode()
            elif 'bytes' in item:
                data=base64.b64decode(item['bytes'],validate=True)
            else:
                if tables is None:
                    missing+=1
                    continue
                data=(tables/path).read_bytes()
                external+=1
            if hashlib.sha256(data).hexdigest()!=item['sha256']:
                raise ValueError('Checksum mismatch on '+str(path))
            dest=dst/path
            dest.parent.mkdir(parents=True,exist_ok=True)
            inherited={'n9/'+s for s in ('README.md','results.txt','conjecture.py','profiles.txt','verify_profile.cpp')}
            inherited.add('scripts/verify.py')
            # This directory was created by this invocation. Only these legacy records overlap.
            with dest.open('wb' if item['file'] in inherited else 'xb') as target:
                target.write(data)
            if item['executable']:
                dest.chmod(0o755)
            count+=1
    # The second audit invokes the consolidation check by its old relative path.
    local_check = dst / 'audit' / 'anc' / 'check_consolidation.py'
    local_check.parent.mkdir(parents=True, exist_ok=True)
    with local_check.open('xb') as target:
        target.write(Path(__file__).with_name(local_check.name).read_bytes())
    print('[PASS] Restored and verified',count,'files including',external,'external tables')
    if missing:
        print('[UNVERIFIED]',missing,'large tables omitted. For the historical Model II replay, pass --tables pointing to v4/tables in the v4.0.0 checkout.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination',type=Path,help='a new directory')
    parser.add_argument('--tables',type=Path,help='v4/tables from the full repository')
    args=parser.parse_args()
    restore(args.destination,args.tables)
