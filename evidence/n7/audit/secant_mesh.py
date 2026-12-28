"""Small denominators in the weighted probability secant. Conclude only for checked depths."""
from hashlib import file_digest
import json, re, sys
from zipfile import ZipFile
from bind import DIGEST, require
from replay import ROOT, WORK, BASE, sha

S=1<<24
U=769
def row(cap,weight,*groups,extra=0):
    counts=[]
    for width,w in groups:
        k=0
        while w*width>weight*U:
            width//=2;k+=1
        counts.append(k)
    return cap,counts,sum(counts)+extra+1
def cases():
    return {
    'front_active':row(34,2,(S,2),(S,1),(3*S//8,1),(3*S//8,2)),
    'sec_order':row(34,2,(S,2),(S//4,4),(S,3)),
    'fourinc':row(34,5,(S//2,6),(S,5),(S,2)),
    'midcopy':row(36,5,(S//2,5),(S,2),(S,3)),
    'weakop':row(30,3,(S*3//16,6),(S,2),(S,3)),
    'third_inc':row(36,2,(S*2//5,4),(S//2,3),(S,1)),
    'third_x0':row(41,4,(S//3,8),(S//2,7),(S,2)),
    'third_x4':row(32,3,(S//3,4),(S//2,4),(S,1)),
    'third_x5_small':row(43,4,(S//3,8),(S//2,7),(S,2)),
    'third_x5_large':row(43,4,(S//3,8),(S//2,4),(S,2),extra=1),
    'higher':row(41,3,(S//3,3),(S//2,5),(S,2)),
    'latest':row(46,4,(S*3//4,5),(S//4,3),(S,4),(S,3)),
    }

def jobs():
    return [
     ('front_active','six_front/active',r'active mode[01] \d+ nodes, depth (\d+)',2),
     ('sec_order','six_sec_order/run',r'two strong successors, \d+ nodes, depth (\d+)',1),
     ('fourinc','six_fourinc/run',r'high last \d+ visits depth (\d+)',1),
     ('midcopy','six_midcopy/active',r'active third exchange or rank comparison, \d+ visits depth (\d+)',1),
     ('weakop','six_weakop/run',r'(?:m0|m2|m0 additional|joint) nodes \d+ max (\d+)',4),
     ('third_inc','six_third_inc/run',r'case [0-7] \d+ depth (\d+) leaves \d+ \d+ \d+',8),
     ('third_x0','six_thirdx/run',r'chart 0 nodes \d+ max (\d+)',1),
     ('third_x4','six_thirdx/run',r'chart 4 nodes \d+ max (\d+)',1),
     ('third_x5_small','six_thirdx/run',r'chart 5 nodes \d+ max (\d+)',1),
     ('third_x5_large','six_thirdx/run',r'chart 5 nodes \d+ max (\d+)',1),
     ('higher','six_thirdx/run',r'tail-c [0-3] nodes \d+ max (\d+)',4),
     ('latest','seven_latest/run',r'secant mode[012] \d+ visits depth(\d+)',3),
    ]

def proof():
    require(sha(BASE)==DIGEST,'frozen input')
    def worst(m):return S*((3*S*S+4*m-1)//(4*m))
    require(worst(385)<2**63<=worst(384) and U==2*384+1,'scale')
    require(set(cases())=={r[0] for r in jobs()},'branch list')
    for key,(cap,groups,d) in cases().items():
        require(cap<d,key+' has insufficient depth margin')
    names=('five_positions/fifth six_front/verify six_front/active six_sec_order/verify '
           'six_fourinc/verify six_midcopy/active six_weakop/swap six_third_inc/verify '
           'six_thirdx/verify six_thirdx/higher seven_latest/secant').split()
    with ZipFile(BASE) as z:
        for stem in names:
            name='n7/'+stem+'.cpp'
            with z.open(name) as stream:
                require(file_digest(stream,'sha256').hexdigest()==sha(ROOT/name),name)
    print('[PASS] 385 ticks sufficient, 12 split bounds, 11 frozen C++ inputs')

def receipts(partial):
    unused=set()
    used=set()
    for key,job,pattern,count in jobs():
        p=WORK/'full01'/job.replace('/','--')
        if not (p/'result.json').is_file():
            unused.add(job)
            continue
        result=json.loads((p/'result.json').read_bytes())
        if result['result']=='INCOMPLETE':
            unused.add(job)
            continue
        require(result['result']=='EXECUTED' and result['job']==job and result['exit_code']==0
                and result['source_sha256']==DIGEST and result['driver_sha256']==sha(ROOT/'n7'/(job+'.sh'))
                and result['log_sha256']==sha(p/'replay.log'),job)
        with (p/'replay.log').open() as log:
            matches=[int(m[1]) for s in log if (m:=re.fullmatch(r'\[PASS\] '+pattern,s.strip()))]
        require(len(matches)==count and max(matches)<=cases()[key][0],key+' reported depths '+str(matches))
        used.add(job)
    require(partial or not unused,'pending '+str(sorted(unused)))
    print('[PASS]',len(used),'depth records by driver, pending',sorted(unused))

if __name__=='__main__':
    try:
        proof()
        if '--geometry' not in sys.argv:receipts('--partial' in sys.argv)
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:192])
        raise SystemExit(1)
