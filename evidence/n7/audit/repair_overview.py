"""Remove the pre-theorem status sentence from the two-score paragraph."""
from hashlib import sha256
from zipfile import ZipFile
from repair_incumbent import changes as prior
from bind import DIGEST, require
from replay import BASE, ROOT, sha

def changes():
    revisions=prior()
    name='n7/README.md'
    require(name not in revisions and sha(BASE)==DIGEST,'base state')
    with ZipFile(BASE) as z:
        src=z.read(name)
    h=sha256(src).hexdigest()
    old=b' The general eight-order conjecture remains open.'
    require(h=='246f66e9bb0d6fc7c58398d5e4f80f4814d0cc422aee4bfc05b44c74e9eab46e'
            and src.count(old)==1,'overview version')
    new=sha256(src.replace(old,b'')).hexdigest()
    require(sha(ROOT/name)==new,'overview edits')
    revisions[name]=(h,new)
    return revisions
if __name__=='__main__':
    try:print('[PASS]',len(changes()),'revisions including one deleted historical status sentence')
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:144])
        raise SystemExit(1)
