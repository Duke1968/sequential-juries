"""Check frozen diagnostic and parser replays and independently test the finite index bounds."""
from pathlib import Path
import csv,subprocess,sys,argparse
from replay import sha,WORK,ROOT
from bind import require
from six_review import dependencies

HERE=Path(__file__).resolve().parent
ITEMS=[('cc01','compile_checks','',1),('parser01','repair_joint','',3),
       ('scopefix01','cpp_scope','',1),('suffixfix01','q4_suffix','$D',9),
       ('tailgate12','six_tail','',6)]

def bounds():
    total=0
    for n in [32,64,128,256,512]:
        L=7*n//8
        for i in range(L):
            for h in range(i+1,L+1):
                k=(h-i).bit_length()-1
                b=1<<k
                require(0<=k<12 and 0<=i<=h-b<=i+b<=h<=L,'sparse blocks')
                total+=1
    require(total==134106,'table length')
    count=0
    for K in [4,8,16,32]:
        for i in range(K):
            for j in range(2*K,4*K,2):
                for Y in range(17):
                    a=(i+1)*(4*K-j+Y)
                    q=min(i,(a+j-1)//j-1)
                    require(0<=q<=i<32,'prefix')
                    count+=1
    S=1<<24
    require((53*S//100)-(8*S//100)-7*S//16==209715,'lower grid')
    require(1+S//(S//100000)<101000 and 1+S//512<33000,'grid caps')
    print('[PASS]',total,'sparse intervals and',count,'prefix indices')

def validate(create,mode):
    data=[['log','source','argv','markers','output_sha256','sources']]
    reruns=0
    for label,name,args,markers in ITEMS:
        path=WORK/(label+'.out')
        with path.open() as f:ls=[s.strip() for s in f if s.strip()]
        require(len(ls)==markers and all(s.startswith('[PASS]') for s in ls),label)
        data.append([label,name,args,str(markers),sha(path),dependencies(name)])
        if mode=='all' or (mode=='short' and name!='repair_joint'):
            cmd=[sys.executable,'-B','n7/audit/'+name+'.py',*args.replace('$D',str(WORK.relative_to(ROOT))).split()]
            proc=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
            require(not proc.returncode and '[FAIL]' not in proc.stderr and
                    [s.strip() for s in proc.stdout.splitlines() if s.strip()]==ls,label+' readback')
            reruns+=1
    receipt=HERE/'compiler_evidence.tsv'
    if create:
        with receipt.open('x',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(data)
    else:
        with receipt.open(newline='') as f:require(data==list(csv.reader(f,delimiter='\t')),'receipts changed')
    print('[PASS]',len(ITEMS),'review records,',reruns,'fresh comparisons')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--create',action='store_true')
    ap.add_argument('--replay',choices=['all','short'],default='none')
    args=ap.parse_args()
    try:
        require(__debug__,'assertions')
        bounds()
        validate(args.create,args.replay)
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:130])
        raise SystemExit(1)
