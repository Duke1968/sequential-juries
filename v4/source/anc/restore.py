"""Restore the indexed supporting files to a NEW directory using Python 3."""
from pathlib import Path
from hashlib import sha256
from base64 import b64decode
import json, sys

def restore(dst):
    src=Path(__file__).resolve().parent
    dst.mkdir(exist_ok=False)
    count=0
    for name in ('records.jsonl','snapshots.jsonl'):
        with (src/name).open(encoding='utf8') as stream:
            for line in stream:
                row=json.loads(line)
                p=Path(row['path'])
                if p.is_absolute() or '..' in p.parts or ':' in str(p):
                    raise ValueError('nonrelative path')
                if 'base64' in row:
                    data=b64decode(row['base64'],validate=True)
                else:
                    data=row['text'].encode('utf8')
                if sha256(data).hexdigest()!=row['sha256']:
                    raise ValueError('digest mismatch for '+str(p))
                (dst/p).parent.mkdir(parents=True,exist_ok=True)
                with (dst/p).open('xb') as fp:
                    fp.write(data)
                count+=1
    print('[PASS]',count,'supporting files reconstructed and verified')

if __name__=='__main__':
    if len(sys.argv)!=2: raise SystemExit('python3 restore.py NEW_DIRECTORY')
    restore(Path(sys.argv[1]))
