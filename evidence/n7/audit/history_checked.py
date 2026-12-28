"""Check the published log hashes and the five superseded failure records.

Optionally compare redacted copies with their pre-publication counterparts
using --originals <local project root>. Never write an unredacted path.
"""
import argparse, csv, json, hashlib
from pathlib import Path

def digest(data):
    return hashlib.sha256(data).hexdigest()

def verify(originals=None):
    here=Path(__file__).resolve().parent
    root=here.parents[1]
    table=here/'evidence-bind23.tsv'
    if not __debug__:
        raise ValueError('run without optimization')
    assert digest(table.read_bytes())=='f55c138522e1ebd152a54acff34c6b4a02990e2f72b129c40ff5adeff5b966f8'
    public={'between/check':'54f8fe995095c2cfee2615ec54f42f084618ff5310afea6515c02ab6b17e5201',
            'descending/check':'06dae4bc104082cb2d5907b2254e072ab19e03395dfe5d72d01ef5631ea03c93',
            'late/early_check':'a68b84570c8cebfedb314e2b60ba226d64d662ca06204b73ddca8b2a656ac5f9'}
    accepted=set()
    superseded=set()
    with table.open() as f:
        for row in csv.DictReader(f,delimiter='\t'):
            k=(row['kind'],row['job'])
            tag=row['job'].replace('/','--').replace(':','--')
            base=Path('tmp/n7/independent_audit')/row['batch']/tag
            log=base/'replay.log'
            data=(root/log).read_bytes()
            record=json.loads((root/base/'result.json').read_bytes())
            assert record['job']==row['job'] and record.get('log_sha256',row['log_sha256'])==row['log_sha256']
            if row['status']=='RECHECKED':
                assert record['result']=='FAIL' and k not in superseded
                superseded.add(k)
                if row['batch']=='pydep01':
                    assert row['markers']=='0' and digest(data)==public.pop(row['job'])
                    if originals:
                        orig=(originals/log).read_bytes()
                        path=str(originals.resolve()).encode()
                        assert digest(orig)==row['log_sha256'] and orig.count(path)==6
                        assert orig.replace(path,b'.')==data
                    continue
            else:
                assert record['exit_code']==0 and record['result'] in ('EXECUTED','PASS')
                assert k not in accepted
                accepted.add(k)
            assert digest(data)==row['log_sha256'],k
    assert len(accepted)==351 and len(superseded)==5 and superseded<accepted and not public
    print('[PASS] 351 accepted log digests, five superseded failures with replacements')
    print('[PASS] Three path-redacted failure logs'+(' verified against originals' if originals else ' match release digests'))

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--originals',type=Path)
    verify(ap.parse_args().originals)
