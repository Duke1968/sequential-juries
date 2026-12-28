"""Refine the five inherited blocks to their cited claims and shared premises."""
from collections import Counter,defaultdict
import csv
from hashlib import file_digest
from pathlib import Path
import re
from shutil import which
from subprocess import run
from zipfile import ZipFile
from replay import BASE, ROOT, sha
from bind import DIGEST

HERE=Path(__file__).resolve().parent
BLOCKS=('sort5','rotation5','open5','exchange5','reflect5')
# Forward reference to hypotheses or to the later application, with no logical input.
FORWARD={('AA',41,'AG'):'conditional slope hypotheses',
         ('AN',28,'AJ'):'application of local B'}
PREFIX={('AK',3,'AJ'):'AJ.setup',('AL',3,'AJ'):'AJ.setup',
        ('AC.quartic',3,'AC.split'):'AC.split.setup',
        ('AH.scalar',3,'AH.unrestricted'):'AH.unrestricted.setup',
        ('AQ.split-endpoints',3,'AQ.fullw'):'AQ.fullw.setup',
        ('V',3,'I'):'I.path'}
# Include textual citations and shared intermediate calculations even without hyperlinks.
TEXT={
 'AA':'U L','AJ':'U','AO':'AI','AM':'AI','AN':'AG',
 'I.path':'F','BD':'I.path','Z':'Q V','AE':'I Q Z','AU.joint':'I.path BD AE',
 'AU.agree-cost':'AE I.path V AU.joint','AV':'AU.joint AU.agree-cost',
 'BE':'R AR AY','BH':'AU.joint AV BD BF BG',
 'BI':'AX','BN':'X','BP':'R X AQ.fullw BA A BB BM AF BC BK BL BN BO',
}
SPLITS={'AJ.setup':('AJ','1–22','AA AG AI U'),
        'AC.split.setup':('AC.split','1–136','AC.center S U'),
        'AH.unrestricted.setup':('AH.unrestricted','1–199','S AC.center AC.split AG'),
        'AQ.fullw.setup':('AQ.fullw','1–82','X AF R'),
        'I.path':('I','1–57','F')}
# Sufficient endpoints of each block, prior to assembly. All pieces must feed an endpoint.
OUTPUTS={'sort5':'A B C D F','rotation5':'K AJ AC.split AH.unrestricted',
         'open5':'Q N P R','exchange5':'I Z AE AS AV AW AX AZ BE BH BI BJ',
         'reflect5':'BP'}

def check(ok,why):
    if not ok:raise ValueError(why)

def readrows(name):
    with (HERE/name).open(newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def closure(parents,top):
    left=list(parents[top])
    result=set()
    while left:
        a=left.pop()
        if a not in result:
            result.add(a)
            left.extend(parents[a])
    return result

def verify(write=False):
    check(sha(BASE)==DIGEST,'initial archive')
    entries=readrows('inherited.tsv')
    counts=Counter(row['section'] for row in entries)
    lookup={}
    blocks={}
    sources={}
    with ZipFile(BASE) as z:
        for row in entries:
            path=ROOT/row['source']
            term=row['section']
            if counts[term]>1 and path.stem!='README':
                term+='.'+path.stem
            check(path not in lookup and term not in blocks,'duplicate input')
            lookup[path]=term
            block=Path(row['analysis']).stem
            check(block in BLOCKS and row['independent_check']==block+'.py',term)
            blocks[term]=block
            sources[term]=path
        external={s for s in z.namelist() if not s.startswith('n7/')}
        other=external-{str(p.relative_to(ROOT)) for p in lookup}
        check(other=={'abbreviated/'+n for n in ('CHANGES.md','README.md','ordering-argument.pdf','ordering-proof.pdf')},'external sources')
        for p in list(lookup)+[ROOT/'abbreviated/README.md']:
            with z.open(str(p.relative_to(ROOT))) as f:
                check(sha(p)==file_digest(f,'sha256').hexdigest(),p.name)
    check((len(lookup),len(counts))==(65,57),'inventory')
    raw={k:set() for k in blocks}
    deps={k:{'A'} if k!='A' else set() for k in blocks}
    for node,(key,_,premises) in SPLITS.items():
        blocks[node]=blocks[key]
        sources[node]=sources[key]
        deps[node]={'A'}|set(premises.split())
        deps[key].add(node)
    evidence=[]
    touched=set()
    for path,key in lookup.items():
        cmd=['rg','--no-config','--no-heading','--no-filename','-n',r'\]\('] if which('rg') else ['grep','-nF','](']
        row=run(cmd+[str(path)],capture_output=True,text=True)
        check(row.returncode in (0,1),key+' lookup')
        for s in row.stdout.splitlines():
            no,line=s.split(':',1)
            for ref in re.findall(r'\]\(([^()#]*\.md)(?:#[^()]*)?\)',line):
                actual=lookup[(path.parent/ref).resolve()]
                edge=(key,int(no),actual)
                raw[key].add(actual)
                touched.add(edge)
                dest=PREFIX.get(edge,actual)
                if edge in FORWARD:
                    dest=''
                else:
                    deps[key].add(dest)
                evidence.append(dict(user=key,line=no,target=actual,prerequisite=dest,
                                     basis=FORWARD.get(edge,'prior part' if edge in PREFIX else 'cited calculation')))
    check(set(PREFIX)|set(FORWARD)<=touched,'unrecognized citation locations')
    for k,parents in TEXT.items():deps[k].update(parents.split())
    loops={(k,p) for k in raw for p in raw[k] if k in closure(raw,p)}
    check(len(loops)==18 and sum(map(len,raw.values()))==125,'hyperlink inventory')
    check({(x,y) for x,_,y in set(PREFIX)|set(FORWARD)}<=loops,'back reference')
    graph={r['stage']:set(r['prerequisites'].split()) for r in readrows('obligations.tsv')}
    for owner,ends in OUTPUTS.items():
        nodes=set(ends.split())
        used=nodes|set.union(*(closure(deps,x) for x in nodes))
        left={x for x,k in blocks.items() if k==owner}-used
        check(not left,'unconsumed '+str(sorted(left)))
        outside={blocks[k] for k in used}-{owner}
        check(outside<=closure(graph,owner),'missing block ancestors '+str(outside))
    checked=set()
    rows=[]
    while left:=set(deps)-checked:
        ready=sorted(k for k in left if deps[k]<=checked)
        check(ready,'cycle '+str(sorted(left)))
        for k in ready:
            path=sources[k]
            rows.append(dict(number=str(len(rows)+1),part=k,block=blocks[k],source=str(path.relative_to(ROOT)),
                             scope=SPLITS[k][1] if k in SPLITS else 'result',
                             prerequisites=' '.join(sorted(deps[k])),sha256=sha(path)))
        checked.update(ready)
    evidence.sort(key=lambda a:(a['user'],int(a['line']),a['target']))
    for name,result in [('inherited_order.tsv',rows),('inherited_citations.tsv',evidence)]:
        if write and not (HERE/name).exists():
            with (HERE/name).open('x',newline='') as f:
                writer=csv.DictWriter(f,fieldnames=list(result[0]),delimiter='\t')
                writer.writeheader()
                writer.writerows(result)
        else:
            check(result==readrows(name),'drift '+name)
    return len(evidence),len(checked),sum(map(len,deps.values()))

if __name__=='__main__':
    import sys
    try:
        if not __debug__:raise ValueError('disable optimization')
        m,n,total=verify(sys.argv[1:]==['--create'])
        print('[PASS] 65 inherited inputs, 57 labels,',m,'citations, 18 edges in reference cycles,',n,'ordered parts,',total,'precedences')
    except Exception as e:
        print('[FAIL]',type(e).__name__,str(e)[:140])
        sys.exit(1)
