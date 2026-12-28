"""Independently trace each claim to five-voter sections and typed invocations."""
from collections import Counter,defaultdict,deque
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import csv,sys,re
from replay import BASE,sha
from bind import require,DIGEST

HERE=Path(__file__).resolve().parent
OPEN={'INCOMPLETE','QUEUED'}
OUTSIDE={'earlierEdge':'u3thirdedge/run','earlierFifth':'seven_fifth/run',
         'earlierSecond':'seven_second/run','suffixBelow':'suffix_below/run',
         'fourthProjection':'weakfive/fourth_below','earlierFourth':'weakfive/fourth_bounds',
         'optionalSpacing':'suffix_refined/run','boundarySeparation':'weak_threshold/separation'}
def table(key):
    with (HERE/(key+'.tsv')).open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))

def reach(parents,root):
    found=set()
    q=deque([root])
    while q:
        node=q.popleft()
        if node in found:continue
        found.add(node)
        q.extend(parents[node])
    require(all(root not in parents[n] for n in found),'cycle at '+root)
    return found

def inherited(ancestry):
    records=table('inherited_order')
    p={r['part']:r['prerequisites'].split() for r in records}
    block={r['part']:r['block'] for r in records}
    names={r['source'] for r in records}
    require(len(p)==len(records)==70 and len(names)==65,'inherited scope')
    with ZipFile(BASE) as z:
        outside={x for x in z.namelist() if not x.startswith('n7/')}
        require(outside-names=={'abbreviated/'+x for x in
            ('README.md','CHANGES.md','ordering-argument.pdf','ordering-proof.pdf')},'outside files')
        for r in records:
            require(sha256(z.read(r['source'])).hexdigest()==r['sha256'],'inheritance '+r['part'])
    require(set(block.values())<=ancestry['suffices'],'inherited ancestry')
    for part in p:
        require({block[n] for n in reach(p,part)}<=ancestry[block[part]],'contraction '+part)
    refs=table('inherited_citations')
    exceptions={('AA','41','AG','conditional slope hypotheses'),('AN','28','AJ','application of local B')}
    seen=set()
    for r in refs:
        if r['prerequisite']:
            require(r['prerequisite'] in p[r['user']],'earlier citation '+r['user'])
        else:
            seen.add(tuple(r[x] for x in ['user','line','target','basis']))
    require(len(refs)==163 and seen==exceptions,'conditional citations')
    print('[PASS] 65 earlier texts, 70 parts, 163 citation roles, five compatible blocks')

def verify(snap,partial):
    require(sha(BASE)==DIGEST and re.fullmatch('bind[0-9]+',snap),'input')
    graph=table('obligations')
    stage=table('stages-'+snap)
    parents={r['stage']:r['prerequisites'].split() for r in graph}
    require(len(graph)==len(parents)==len(stage),'stages')
    path={k:reach(parents,k) for k in parents}
    inherited(path)
    require({'copier','largeRatio','q2Late'}<=path['q2High4'],'q2 exceptions')
    require({'copier','largeRatio','q2','q0','q1','q3f','q3t','q4','q56'}<=path['suffices'],'strata')
    require(path['necessary']=={'model','necessary'} and 'necessary' not in path['suffices'],'witnesses')
    require({'cutoffNecessity','necessary','ties','suffices'}<=path['sharpRegions'],'claims')
    require(not {'position7','copier'}&path['largeRatio'] and 'third' in path['largeRatio'],'ratio direction')
    require('strictIncumbent' in parents['regionalGuards'] and 'necessary' in parents['fallback'],'selector edges')
    controls=set()
    retries=set()
    jobs={}
    for row in table('evidence-'+snap):
        key=(row['kind'],row['job'])
        if row['stage']=='additional control':
            require(key not in controls and row['status']=='PASS','control')
            controls.add(key)
        elif row['status']=='RECHECKED':
            require(key not in retries,'retry')
            retries.add(key)
        else:
            require(key not in jobs,'duplicate evidence')
            jobs[key]=row
    require(len(controls)==len(retries)==5 and not controls&jobs.keys(),'extra jobs')
    require(all(jobs[k]['status']=='PASS' for k in retries),'replacements')
    auxiliary={r['job']:r for f in ('products-bind09','extra_roles') for r in table(f)}
    require(len(auxiliary)==116,'secondary readers')
    for name,r in auxiliary.items():
        entry=jobs[('py',name)]
        require(entry['status']=='EXECUTED' and r['log_sha256']==entry['log_sha256'] and
                r['batch']==entry['batch'],'execution '+name)
    require({k for k,d in jobs.items() if d['status']=='EXECUTED'}=={('py',x) for x in auxiliary},'readers')
    lookup={(r['stage'],r['job']):key for key,r in jobs.items()}
    require(len(lookup)==len(jobs)==346,'stage assignment')
    direct=defaultdict(set)
    extra=defaultdict(set)
    seen=set()
    for r,s in zip(graph,stage):
        k=r['stage']
        require(all(s[t]==r[t] for t in r) and sha(HERE/r['reference'])==s['reference_sha256'],k)
        for field,basket in [('assigned_drivers',direct),('additional_python',extra)]:
            for name in r[field].split():
                code=lookup[(k,name)]
                require(code not in seen,'two owners '+name)
                seen.add(code)
                basket[k].add(code)
                if basket is direct:
                    require(jobs[code]['status'] in OPEN|{'PASS','PANELS','SYMBOLIC'},'unreviewed '+name)
                else:
                    require(code[0]=='py' and jobs[code]['status'] in ('PASS','EXECUTED'),'auxiliary '+name)
    require(seen==jobs.keys(),'missing evidence')
    allkeys=set.union(*direct.values())
    require(Counter(kind for kind,_ in allkeys)=={'sh':199,'py':20},'primary distribution')
    cpp=table('cpp_jobs')
    require(len(cpp)==375 and {n for kind,n in allkeys if kind=='sh'}-
            {r['job'] for r in cpp}=={'early_close/run','open_pair/run','suffix_refined/run'}
            and all(('sh',r['job']) in allkeys for r in cpp),'shell mapping')
    pending={k for k in jobs if jobs[k]['status'] in OPEN}
    closure={k:set.union(*(direct[u] for u in path[k])) for k in path}
    for r in stage:
        k=r['stage']
        require(len(path[k])==int(r['stages_including_self']) and len(closure[k])==
                int(r['transitive_driver_count']) and not r['transitive_execution_only'],k+' ancestry')
        require({'/'.join(x) for x in closure[k]&pending}==set(r['transitive_pending'].split()),'pending '+k)
    require({(jobs[k]['stage'],k[1]) for k in allkeys-closure['sharpRegions']}==set(OUTSIDE.items()),'earlier')
    require(closure['sharpRegions']-closure['suffices']=={('py','descending/coefficients')},'ties')
    require(len(closure['suffices'])==210 and closure['suffices']<=closure['sharpRegions'],'sufficiency')
    print('[PASS]',len(graph),'stages, 219 primary, 127 additional, 5 controls, 5 retries')
    for k in ['largeRatio','copier','suffices','ties','sharpRegions']:
        print('[PASS] scope',k,len(path[k]),'stages',len(closure[k]),'drivers',
              len(closure[k]&pending),'open')
    require(partial or not pending,'outstanding '+str(sorted(pending)))
    print('[PASS] separate earlier drivers',len(OUTSIDE),'total pending',len(pending))
if __name__=='__main__':
    try:
        require(sys.argv[2:] in ([],['--partial']),'arguments')
        verify(sys.argv[1],bool(sys.argv[2:]))
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:141])
        raise SystemExit(1)
