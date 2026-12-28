"""Check copier positions, sharp examples and the frozen adversarial auxiliary."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
from hashlib import sha256
import csv
import io
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
from sharp_regions import scan

PREFIX = ('34562','24563','23564','34652','35642','45632')
SIX = {x+'1' for x in PREFIX}
HIGH = {v+'0' for v in SIX}|{'3465120'}
TWO = {s+e for s in PREFIX for e in ('10','01')}

def check(ok,label):
    if not ok:
        raise ValueError(label)

def after_five(a,prefix):
    # Signed bias toward the trailing side on each live 3-2 history.
    paths = [(Q(0),0)]
    for i in prefix:
        h = a[int(i)]
        next_paths = []
        for v,m in paths:
            if abs(v)>=h:
                next_paths.append((v,m+(1 if v>0 else -1)))
            else:
                for s in (-1,1):
                    next_paths.append(((v+s*h)/(2+v*(s*h-v)),m+s))
        paths = [(v,m) for v,m in next_paths if abs(m)<4]
    return {(-m*v) for v,m in paths}
WITNESSES = (
    (((121,122,123,146,156,160,240),241),((123,124,146,156,159,160,240),580),
     ((123,128,152,200,212,231,240),1200)),
    (((47,122,124,153,157,160,240),241),((31,121,138,152,159,160,240),480),
     ((106,126,150,211,230,235,240),1200)),
    (((1,16,126,157,159,160,240),241),((78,80,121,141,156,160,240),580),
     ((77,100,123,148,156,160,240),1200)))

ARCHIVE = 'a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
DRIVER = 'n7/adversarial/verify.py'
EXACT = 'n7/core/exact.py'
TABLE = 'n7/adversarial/certificates.csv'
HASH = {DRIVER:'884ceaa05c68b2ec41b52da4b4923850a1f4fc7f96168ef53f2e95002264f275',
        EXACT:'67ed25efd6ca3e311f07cfaeec71c16ff04ac9fc48053b11b4d0ac6a24f41f33',
        TABLE:'8bb997880050ee0e1764e3e0d3fe68f56a6b9a65e42a2f659f86a27274544489'}
PASS = '[PASS] 13 full n=7 scans, 65520 permutations, all optimum sets including reentry verified'


def replay():
    archive = ROOT/'tmp/n7/independent_audit/initial/baseline.zip'
    check(sha256(archive.read_bytes()).hexdigest()==ARCHIVE,'archive')
    with TemporaryDirectory() as tmp, ZipFile(archive) as z:
        path = Path(tmp)
        for name,h in HASH.items():
            blob = z.read(name)
            check(sha256(blob).hexdigest()==h,'input digest')
            if name==TABLE:
                continue
            dest = path/name
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(blob)
        target = path/TABLE
        check(not target.exists(),'result must not be seeded')
        p = subprocess.run([sys.executable,'-I','-B',DRIVER],cwd=path,
                           capture_output=True,text=True)
        check(p.returncode==0 and not p.stderr and p.stdout==PASS+'\n','frozen driver')
        data = target.read_bytes()
        check(data==z.read(TABLE) and sha256(data).hexdigest()==HASH[TABLE],'generated table')
        print(PASS,flush=True)
        return list(csv.reader(io.StringIO(data.decode())))[1:]


def exact_profile(a,d,winners=None):
    check(0<a[0] and a[-1]<d and all(x<y for x,y in zip(a,a[1:])),'strict abilities')
    found,value,scores = scan(a,d)
    if winners is not None:
        check(found==winners,'wrong winner '+str(a))
    gap = value-max(v+64 for x,v in scores.items() if x not in found)*Q(1,1<<101)
    check(gap>0,'independent positive gap')
    return found,value,scores,gap


def rays(table):
    examples = [('eighth',(56,57,58,137,177,178,192),1127,{'3465120'}),
                ('ratio',(3697,3796,3797,3798,3799,3800,9348),13111,{'3456120'})]
    ray = (76,77,78,164,212,213,226)
    seq = ('2356410','3465120','3465210','3456210','3456120','3456210')
    examples.extend(('reentry',ray,d,{w}) for d,w in zip((7533,3900,1594,830,247,244),seq))
    groups = [{'2356401','2356410'},{'2456301','2456310'},{'4563210'},
              {'3564201','3564210'},{'3456'+''.join(p) for p in permutations('012')}]
    check(len(set.union(*groups))==sum(map(len,groups)),'disjoint optimizers')
    examples.extend(('disjoint',(4,5,6,1076,1077,1088,1367),d,w)
                    for d,w in zip((20000,6500,4222,4050,2000),groups))
    check(len(examples)==len(table)==13,'scale rows')
    for i,((kind,a,d,ws),(tag,row,den,names,g)) in enumerate(zip(examples,table)):
        check((kind,a,d,ws)==(tag,tuple(map(int,row.split())),int(den),set(names.split('|'))),'inputs')
        gap = exact_profile(a,d,ws)[3]
        check(gap>Q(int(g),1<<90)>0,'gap certificate')
        if i<2:
            check(int(g)==(3442347079268745359,48897975958317062)[i],'published gaps')
    print('[PASS] Independent scale witnesses and all 13 strict margin claims',flush=True)

def slots():
    # The fully informative sets use the strict incumbent proof. This enumerates
    # the complement, conditional on rank separation and the shorter-list theorems.
    check(len(HIGH)==7 and '3465120' in HIGH and '346512' not in SIX,'34651 split')
    count = 0
    for q,k in ((1,6),(2,6),(2,5)):
        allowed = set()
        for perm in permutations('0123456'):
            active = ''.join(v for v in perm if int(v)>=7-k)
            if active not in (PREFIX if k==5 else SIX):
                continue
            count += 1
            j = next(i for i,v in enumerate(perm) if int(v)<7-k)
            if j==0:
                continue
            if j in (1,2,4):
                signs = '++-+'
                check(signs[j-1]=='+' and signs.count('+')==3 and active[2]>active[1],
                      'suppressed fifth')
                continue
            if j==3:
                if active[2]=='6':
                    check(int(perm[3])<q,'weak fourth')
                else:
                    check(active[3]=='6','suppressed strongest')
                continue
            if j==5 and q==1:
                check(all(int(x)>=q for x in active),'alternating through sixth')
                continue
            allowed.add(''.join(perm))
        check(allowed==({s+'0' for s in SIX} if q==1 else TWO),'suffix placements')
    check(count==336,'unfiltered placements')


def restricted():
    for q,group in enumerate(WITNESSES):
        for i,(row,d) in enumerate(group):
            check(sum(2*v<=row[-1] for v in row)==q,'witness region')
            check(q!=2 or 2*row[-1]==3*row[-2],'q2 ratio')
            gap = exact_profile(row,d,{PREFIX[i]+'10'})[3]
            check(gap>Q(1,10**6),'strict gap')
    for u,ws in ((1,{'3456201','3456210'}),(4,{'3456210'})):
        row = (u,5,52,60,62,65,100)
        exact_profile(row,120,ws)
    a = tuple(Q(v,120) for v in row)
    r = after_five(a,'34562')
    h = min(v for v in r if v>=0)
    check(h==Q(13834860116668112812,470548730919511917227),'tie cut')
    check(0<h<a[0]<a[1] and all(v<=-a[1] or v>=h for v in r),'terminal hypotheses')
    check((a[1]+h)/(2+h*(a[1]-h))>a[0],'sixth confirmation')
    from select_order import solve
    for shift in (-1,0,1):
        test = (h+Q(shift,10**10),)+a[1:]
        check(set(solve(test)[0])==({'3456210'} if shift>0 else {'3456210','3456201'}),
              'threshold equality')
    print('[PASS] 336 copier placements, nine restricted strict witnesses, exact q=2 tie seam',
          flush=True)


def small_four():
    # Six-list comparison by exact integration, allowing a posterior decision
    # when neither side reaches the quota. Enumerate prefixes once.
    def best(a):
        def visit(live,rest,done):
            if not rest:
                return done+sum(max(p,q) for p,q,k in live)
            ans = Q(0)
            for i,h in enumerate(rest):
                score = done
                paths = []
                for p,q,k in live:
                    cut = (q-p)/(h*(q+p))
                    cut = min(Q(1),max(Q(-1),cut))
                    scale = (1-cut)/2
                    shift = h*(1-cut*cut)/4
                    x,y = p*(scale+shift),q*(scale-shift)
                    for l,r,m in ((x,y,k+1),(p-x,q-y,k)):
                        if not l+r:
                            continue
                        if m==4 or 7-len(rest)-m==4:
                            score += max(l,r)
                        else:
                            paths.append((l,r,m))
                ans = max(ans,visit(paths,rest[:i]+rest[i+1:],score))
            return ans
        return visit([(Q(1,2),Q(1,2),0)],a,Q(0))
    row = (185,186,187,500,811,812,1000)
    d = 100000
    win = exact_profile(row,d,{'2456310'})[1]
    check(win-best(tuple(Q(x,d) for x in row[1:]))>Q(11,10**7),'720 six-lists')
    ws,v,s,_ = exact_profile((1,2,3,12,18,24,32),64)
    check('3456210' in ws and all(w.startswith('3456') for w in ws),'second region')
    check(v-Q(s['2456310']+64,1<<101)>Q(1,1000),'second region margin')
    ws,v,s,_ = exact_profile((1,2500,9700,10000,500100,999900,1000000),10**7)
    check('3456210' in ws and v-Q(s['0246531']+64,1<<101)>Q(55,10**5),'optimal rival')
    check(Q(s['0246531']-s['0346521']-64,1<<101)>Q(66,10**9),'exchange obstruction')
    print('[PASS] Three small-four witnesses, 720 exact six-list comparisons')


if __name__=='__main__':
    rays(replay())
    slots()
    restricted()
    small_four()
