"""Independent assembly checks at and above C = 13/8. No invocation of interval drivers."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import file_digest
from itertools import combinations,permutations,product
from pathlib import Path
import json
import runpy
import sys
import zipfile

ROOT=Path(__file__).resolve().parents[2]
N=ROOT/'n7'
sys.path[:0]=[str(N/'core'),str(N/'three'),str(N/'audit')]
import select_order as selector
import weakest

SHA='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244'
THREE=('3456210','2456310','3456120')
FOUR=THREE+('2356410',)
FIVE=FOUR+('2456130',)
H=Q(1,2)
R0=Q(13,8)
R1=Q(7,4)
CLOSE=(408881,417452,437863,438177,458592,745212)
SWITCH=tuple(Q(x,10**6) for x in CLOSE)
LEFT='2456310'
RIGHT='3456210'
PREFIX=tuple(i+j+'56' for i,j in combinations('01234',2))


def load(name):
    return runpy.run_path(str(N/(name+'.py')))


def ranks():
    q=Counter()
    allwords={''.join(w) for w in permutations('0123456')}
    assert len(allwords)==5040
    stages=[{o for o in allwords if o[3]=='6'}]
    filters=[lambda o:'5' in o[:3], lambda o:o[0]<o[1], lambda o:o[2]=='5',
             lambda o:o[5]>o[6], lambda o:o[4]>o[6]]
    for f in filters:stages.append(set(filter(f,stages[-1])))
    assert [len(s) for s in stages]==[720,360,180,60,30,20]
    assert {o[:4] for o in stages[3]}==set(PREFIX)
    pool=stages[-1]
    for o in pool:q[o[:4]]+=1
    assert set(q.values())=={2}
    # first_d on descending, second_d on the alternative. Remaining x<b requires
    # first_b or copying order dominance. For C>=2, second_c finishes y<c.
    a={o for o in pool if (o[0] if o[4]>o[5] else o[1])>o[5]}
    b={o for o in a if o[0]>min(o[4:6])}
    assert b==set(FIVE)
    assert b-{'2456130'}==set(FOUR)
    assert {o for o in FOUR if o[1]>max(o[4:])}==set(THREE)
    assert tuple(selector.THREE)==THREE and set(selector.FOUR)==set(FOUR)
    # At m=5 use the uniform test directly. m<=4 counts legal suffix representatives.
    cap=[sum(int(o[1])>=m and (o[4]>o[5] or int(o[4])>=m) for o in pool) for m in range(5)]
    assert cap==[20,20,15,7,4]
    # Count all histories up to reflection that can tie after six (no numerical abilities).
    paths=Counter()
    for i,j,k,l,m in product((1,-1),repeat=5):
        s=[1,i,i*j,i*j*k,i*j*k*l,i*j*k*l*m]
        if sum(s)==0:paths[i,j,k]+=1
    assert [paths[i,j,k] for i,j in product((1,-1),repeat=2) for k in (-1,1)]==[1,0,1,2,2,1,2,1]
    return [len(s) for s in stages]+[len(a),len(b),4,3]


def K(u,b):return (b+u)/(2+u*(b-u))


@lru_cache(maxsize=180)
def tree(row,o):
    """Direct conditional state masses, doubled first-positive history by reflection."""
    if not o:return Q(0),((H,H,0),)
    total,live=tree(row,o[:-1])
    h=row[int(o[-1])]
    new=[]
    for p,q,k in live:
        cut=max(-1,min(1,(q-p)/((p+q)*h)))
        # Integrate (1 +/- h*s)/2 on [cut,1] and its complement.
        base=(1-cut)*H
        diff=h*(1-cut*cut)/4
        u,v=p*(base+diff),q*(base-diff)
        for a,b,j in ([(2*u,2*v,1)] if len(o)==1 else [(u,v,k+1),(p-u,q-v,k)]):
            if not a+b:continue
            if j==4:total+=a
            elif len(o)-j==4:total+=b
            else:new.append((a,b,j))
    return total,tuple(new)


def value(a,o):
    r,states=tree(a,o)
    assert not states and H<r<1
    return r


def tied_min(a,p):
    i,j=map(int,p[:2])
    r=K(-K(K(-a[i]/2,a[j]),a[5]),a[6])
    assert 0<r==min(abs(p-q)/(p+q) for p,q,k in tree(a,p)[1] if k==2)
    return r


def thresholds(a,p,s):
    """Predicates for copying-order equality and last-pair equality, on live likelihoods."""
    lo,mid,hi=(a[int(i)] for i in '0123456' if i not in p)
    x,y,z=(a[int(i)] for i in s)
    assert y>z
    copied=True
    for f,g,k in tree(a,p)[1]:
        u=abs(f-g)/(f+g)
        if u>=hi:continue
        if u<x:copied=False
        elif k!=2:copied&=(f-g)*(2-k)>0
        else:
            v=K(-u,hi)
            copied&=K(u,hi)>=mid and (v>=mid or (x==lo and K(-v,mid)>=lo))
    equal=True
    for f,g,k in tree(a,p+s[0])[1]:
        r=(f-g)/(f+g) if k==2 else (g-f)/(f+g)
        assert k in (2,3)
        equal&=not -y<r<z
    return copied,equal


def table(a,p):
    x,y,z=(i for i in '0123456' if i not in p)
    r=tied_min(a,p)
    vals={''.join(s):value(a,p+''.join(s)) for s in permutations((x,y,z))}
    d=z+y+x
    b=y+z+x
    low=x+z+y
    for s in (d,b,low):
        copies,rev=thresholds(a,p,s)
        assert vals[s]>=vals[s[0]+s[2]+s[1]]
        assert rev==(vals[s]==vals[s[0]+s[2]+s[1]])
        if s==d:continue
        # Sufficient on any profile. Necessary on prefix-optimal omitted orders.
        if copies:assert vals[s]==vals[d]
        if s==b and a[int(y)]<=r:
            assert vals[s]<=vals[d]
            assert (vals[s]==vals[d])==copies
    if a[6]*4>=7*a[5] or 32*a[int(p[1])]>=15*a[5]:
        assert vals[low]<=max(vals[b],vals[d])
        if vals[low]==max(vals.values()):
            assert vals[low]==vals[d] and thresholds(a,p,low)[0]
    return {p+s:r for s,r in vals.items()}


def inspect(a,all10=False):
    assert all(v<u for v,u in zip((0,)+a,a+(1,))) and a[6]>=R0*a[5]
    scores={}
    C=a[6]/a[5]
    for p in PREFIX if all10 else sorted({o[:4] for o in FOUR}):
        scores.update(table(a,p))
    top=max(scores.values())
    winners=tuple(sorted(o for o,x in scores.items() if x==top))
    pool=THREE if C>=2 else FOUR
    assert max(scores[o] for o in pool)==top
    for name in winners:
        assert name[:4] in {o[:4] for o in pool}
        if name[:4]=='2356':assert name[4]!='1'
        if name[:4]=='2456' and name[4]=='1':
            assert a[1]<=tied_min(a,'2456') and thresholds(a,'2456','130')[0]
    checks=[selector.ten_openings,selector.four_orders,selector.solve]
    if C>=2:checks.append(selector.three_orders)
    for fn in checks:
        names,val,stat=fn(a)
        assert (names,val)==(winners,top),(fn.__name__,a,names,winners)
        if fn in [selector.three_orders,selector.four_orders]:
            assert stat['scored']==len(pool)
        if fn==selector.ten_openings:
            count=stat['scored']
            if C>=R1:assert count==len(pool)
            else:assert count<=20
    return winners,count


def edges():
    # Uniform tie boundary at five ratio seams and strict failure with a legal nearby scale.
    nb=0
    for C in [R0,R1,Q(15,8),Q(2),Q(123,50)]:
        p=Q(1,10**6)
        h=Q(97,100)
        for j in (-1,0,1):
            r=(8*C-4-2*h)/17+j*Q(1,10**6)
            row=tuple(p*(r-k*Q(1,10**9)) for k in (3,2,1,0))+(p*h,p,p*C)
            names,count=inspect(row,True)
            if j<=0:
                assert len(names)==6 and all(o.startswith('3456') for o in names)
            else:assert value(row,'3456021')>value(row,'3456012')
            nb+=1
    for m,cap in enumerate([20,20,15,7,4,1]):
        row=tuple(Q((432 if i<m else 985)+i,2000) for i in range(5))+(H,Q(13,16))
        assert inspect(row,True)[1]==cap
        nb+=1
    # Exact copying endpoints on 3456 and signed reversal endpoints on live histories.
    for C in [R0,R1,Q(2)]:
        p=Q(1,4)
        x,y=Q(91,100)*p,Q(98,100)*p
        r=K(-K(K(-x/2,y),p),p*C)
        h=K(-K(K(x/2,y),p),p*C)
        c=(r+x)/2
        assert 0<h<r<c<x<y
        v,u=K(-r,c),K(r,c)
        assert 0<v<r<u<c
        alt=K(h,c)
        assert 0<alt<c
        for a,b,f in [(h/3,h/2,h),(h/3,h,c),(h,(h+c)/2,c),(r,(r+c)/2,c),
                      (r/3,r,c),(r/2,u,c),(v/2,v,c),(K(-v,u),u,c),(alt,(alt+c)/2,c)]:
            row=(a,b,f,x,y,p,p*C)
            inspect(row)
            nb+=1
    return nb


def diagnostics():
    results=[]
    for name,args,total,n in [('three/check','cases',37,None),('four/check','profiles',89,31),
                              ('positions/openings','profiles',144,89)]:
        ties=0
        for i,item in enumerate(load(name)[args](),1):
            want,a=item if args=='cases' else (None,item)
            names,count=inspect(a,name=='positions/openings')
            assert want is None or names==(want,)
            ties+=len(names)>1
        assert i==total and (n is None or ties==n)
        results.append((name,i,ties))
    return results


def partition(strong,orders,knots):
    # Compute active and stopped correct-state likelihood integrals independently.
    row=(strong[0]/2,)+strong
    data={}
    cuts={Q(0),strong[0]}
    for o in orders:
        done,live=tree(row,o[:6])
        data[o]=(done,live)
        for p,q,k in live:
            assert k==3 and p!=q
            u=abs(p-q)/(p+q)
            if u<strong[0]:cuts.add(u)
    assert len(cuts)==knots+2
    if orders!=FIVE:ref=list(weakest.pieces(strong))
    if orders in (FOUR,FIVE):
        aux=list(load('four_close/pieces')['pieces'](strong,orders))
        if orders==FIVE:ref=aux
        else:assert ref==aux
    cuts=sorted(cuts)
    cells=[]
    for lo,hi in zip(cuts,cuts[1:]):
        coefs={}
        w=(lo+hi)/2
        for o,(done,live) in data.items():
            A,B,D=Q(0),4*done,Q(0)
            for p,q,_ in live:
                if abs(p-q)<w*(p+q):
                    A+=p+q
                    B+=2*(p+q)
                    D+=(p-q)**2/(p+q)
                else:B+=4*max(p,q)
            coefs[o]=(A,B,D)
            if cells:
                a,b,d=cells[-1][2][o]
                jump=sum((p+q for p,q,_ in live if abs(p-q)==lo*(p+q)),Q(0))
                assert (A-a,B-b,D-d)==(jump,-2*jump*lo,jump*lo*lo)
        cells.append((lo,hi,coefs))
    assert cells==ref
    return cells


def pieces():
    t=Q(64,169)
    U=lambda t,v:K0(t,K0(t,v,1),R0)
    K0=lambda t,v,b:(b+v)/(2+t*v*(b-v))
    y=Q(19,20)
    assert U(t,0)==Q(169,176)>y
    assert U(Q(1,3),y/4)>1
    assert y/(4-y*y/2)==Q(760,2839)>Q(17,64)
    assert U(t,Q(17,64))==Q(97201,97168)>1
    a=tuple(Q(i,100000) for i in (990,991,997,998,1000,2100))
    b=tuple(Q(i,18000) for i in (9990,9993,9997,9998,10000,17500))
    c=tuple(Q(i*99999,16250*100000) for i in (9190,9200,9210,9999,10000,16250))
    counts=[]
    for strong,family,num in ((a,THREE,18),(b,FOUR,36),(c,FOUR,37),(c,FIVE,46)):
        assert all(x<y for x,y in zip((0,)+strong,strong+(1,)))
        cells=partition(strong,family,num)
        counts.append((len(cells)-1,len(cells)*len(family)))
    return counts


def switches():
    # x=(l+h*u)/(1+u) maps u>0 onto the open interval. Clear (1+u)^2.
    def positive(k):
        c,b,a=k
        assert a>=0 and c>=0 and (a or b or c)
        assert b>=0 or b*b<4*a*c
    cuts=[1316496,2849937,9611765,35777310,36047229]
    signs=[]
    for l,h,T in partition(SWITCH,FOUR,32):
        def transform(i,j):
            a,b,c=[x-y for x,y in zip(T[i],T[j])]
            return (a*l*l+b*l+c,2*a*l*h+b*(l+h)+2*c,a*h*h+b*h+c)
        for i in (LEFT,RIGHT):
            for j in ('2356410','3456120'):
                k=transform(i,j)
                if l:assert k[0]>0
                positive(k)
        c,b,a=transform(LEFT,RIGHT)
        sign=(-1)**len(signs)
        if l:assert c*sign>0
        else:assert c==0 and b>0
        assert a
        if a*sign>0:
            positive((c*sign,b*sign,a*sign))
            continue
        assert a*c<0
        n=cuts[len(signs)]
        for j in (0,1):
            w=Q(n+j,10**8)
            assert l<w<h
            u=(w-l)/(h-w)
            assert (a*u*u+b*u+c)*sign*(-1)**j>0
        signs.append(sign)
    assert signs==[1,-1,1,-1,1]
    for i,n in enumerate([1,250,588,2391,3591,4088]):
        a=(Q(n,10**4),)+SWITCH
        for o in (LEFT,RIGHT):
            r=tied_min(a,o[:4])
            b,c=(a[int(o[k])] for k in (5,4))
            assert 0<r<c and K(r,c)<b
        assert inspect(a,True)[0]==((LEFT,RIGHT)[i%2],)
    return signs


def published():
    # The full 19-profile rank scans are separately bound by ratio_enclosure.
    from ratio_witnesses import TIGHT,SEVEN,THREE as rows
    for v,w,s,n in TIGHT:
        a=tuple(Q(i,240) for i in v+(79,80,130))
        assert a[-1]==R0*a[-2] and inspect(a)[0]==(w,)
        assert n<(value(a,w)-value(a,s))*10**18<n+1
    for nums,k,d,w,n in SEVEN:
        a=tuple(Q(k*i,d) for i in nums)
        assert inspect(a)[0]==(w,)
        assert min(n*(value(a,w)-value(a,o)) for o in FOUR if o!=w)>1
    for nums,d,w in rows:
        a=tuple(Q(i,d) for i in nums)
        assert a[-1]>=2*a[-2] and inspect(a)[0]==(w,)
    a=tuple(Q(j*1184057,10**15) for j in
            (76309073,77225582,99985011,99999378,99999483,100000000,187625000))
    assert a[-1]/a[-2]==Q(1501,800) and inspect(a)[0]==('2356410',)
    assert (value(a,'2356410')-value(a,'2456310'))*10**14>237
    return '13 profiles and direct stated runner gaps'


def switch_global():
    from state_enclosure import strict
    for i,n in enumerate([1,250,588,2391,3591,4088]):
        row=(Q(n,10000),)+SWITCH
        assert strict(row,(LEFT,RIGHT)[i%2])>0
    return '30240 two-state enclosures across six alternating witnesses'


def digest(p):
    with p.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def receipts(path):
    names={
        'three/check':'37 unrestricted 5040-order scans, 444 dual',
        'three/weakest':'786 exact quadratic values',
        'positions/openings':'144 complete scans, 89 with ties',
        'four/check':'89 complete scans, 31 with ties',
        'four/lower':'unique 2356410 at C=1501/800',
        'four/knots':'36 distinct interior copying thresholds, 148',
        'four_close/pieces':'37 and 46 distinct thresholds, 387',
        'four_close/switches':'33 quadratic pieces, 5 isolated roots',
        'four_close/witnesses':'4 strict margins and unique runners-up',
        'positions/counts':'20 20 15 7 4 1'}
    archive=path/'initial'/'baseline.zip'
    assert digest(archive)==SHA
    files=['core/exact.py','core/select_order.py','three/README.md','four/README.md',
           'four_close/README.md','four_close/switches.md','four_close/pieces.md',
           'four_close/witnesses.md','positions/threshold.md','positions/openings.md']
    files.extend(x+'.py' for x in names)
    with zipfile.ZipFile(archive) as z:
        for fn in files:
            with z.open('n7/'+fn) as f:assert digest(N/fn)==file_digest(f,'sha256').hexdigest()
    for name,item in names.items():
        bucket='pyselect01' if name in ('four_close/witnesses','positions/counts') else 'pyextra01'
        folder=path/bucket/name.replace('/','--')
        with (folder/'result.json').open() as f:r=json.load(f)
        driver='n7/'+name+'.py'
        assert r['source_sha256']==SHA and r['driver_sha256']==digest(ROOT/driver)
        assert r['exit_code']==0 and r['command'].endswith(' -B '+driver)
        assert r['log_sha256']==digest(folder/'replay.log')
        with (folder/'replay.log').open() as f:
            lines=[]
            for line in f:
                assert '[FAIL]' not in line
                if line.startswith('[PASS]'):lines.append(line.strip())
        assert lines==r['evidence'] and len(lines)==1 and item in lines[0]
    return len(files),len(names)


if __name__=='__main__':
    stage='assertions'
    try:
        if not __debug__:raise RuntimeError
        checks=(ranks,edges,published,pieces,switches,switch_global)
        if '--profiles' in sys.argv[1:]:checks+=(diagnostics,)
        for f in checks:
            stage=f.__name__
            print('[PASS]',stage,f(),flush=True)
        folders=[x for x in sys.argv[1:] if x!='--profiles']
        if folders:
            stage='source and receipts'
            print('[PASS]',stage,receipts(Path(folders[0])))
    except Exception as exc:
        import traceback
        print('[FAIL]',stage,type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno)
        raise SystemExit(1) from None
