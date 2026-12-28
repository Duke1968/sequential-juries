"""Independent, quickly replayable likelihood bounds for the extra ratio profiles."""
from fractions import Fraction as Q
from zipfile import ZipFile
from hashlib import sha256
import sys
from state_enclosure import bounds,strict,S
from q2_late import D,mass
from ratio_witnesses import TIGHT,SEVEN,THREE,check,six,BASE,ROOT,sha

def additional():
    for row,w,s,n in TIGHT:
        f=tuple(Q(x,240) for x in row+(79,80,130))
        b=bounds(f)
        check(b[s][0]>max(v for name,(_,v) in b.items() if name not in (w,s)),('runner-up',s))
        check(n*S<(b[w][0]-b[s][1])*10**18 and (b[w][1]-b[s][0])*10**18<(n+1)*S,('gap',w))
    check(len({w for _,w,s,n in TIGHT})==4,'13/8')
    for nums,p,d,w,n in SEVEN:
        check(strict(tuple(Q(i*p,d) for i in nums),w)*n>1,('7/4 and 91/50',nums))
    check(len({w for nums,p,d,w,n in SEVEN if nums[-1]*4==nums[-2]*7})==4,'distinct 7/4')
    print('[PASS] 45360 global enclosures including four strict margins at 13/8 and four at 7/4',flush=True)
    u=(76309073,77225582,99985011,99999378,99999483,100000000,187625000)
    check(800*u[-1]==1501*u[-2],'fine ratio')
    gap=strict(tuple(Q(1184057*j,10**15) for j in u),'2356410','2456310')
    check(gap*10**14>237,'fine gap')
    for nums,d,w in THREE:
        check(nums[-1]>=2*nums[-2],'domain')
        strict(tuple(Q(x,d) for x in nums),w)
    check(len({w for _,_,w in THREE})==3,'necessity')
    print('[PASS] 20160 global enclosures at 1501/800 and three strict winners above or at two',flush=True)

def selector():
    check(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','archive')
    with ZipFile(BASE) as z:
        for name in ('copy_slots','exact','select_order','six_pool'):
            p='n7/core/'+name+'.py'
            check(sha(ROOT/p)==sha256(z.read(p)).hexdigest(),p)
    sys.path.insert(0,str(ROOT/'n7/core'))
    from select_order import ten_openings
    count=0
    for j,n in enumerate((20,20,15,7,4,1)):
        nums=tuple((432 if i<j else 985)+i for i in range(5))+(1000,1625)
        a=tuple(Q(i,2000) for i in nums)
        b=bounds(a)
        floor=max(l for l,u in b.values())
        exact={}
        M=a[-1]
        for word,(l,u) in b.items():
            if u>=floor:
                r=mass([D(a[int(i)]/M) for i in word],D(M*M)).x
                val=Q(1,2)+M*r/4
                check(l<=S*val<=u,('mass agreement',word,j))
                exact[word]=val
                count+=1
        best=max(exact.values())
        expected=tuple(sorted(w for w,v in exact.items() if v==best))
        names,value,stats=ten_openings(a)
        check(value==best and names==expected and stats['scored']==n,('count',j))
    print('[PASS] 30240 enclosures and',count,'exact finalists, counts 20,20,15,7,4,1 with full ties',flush=True)

if __name__=='__main__':
    try:
        additional()
        selector()
        six()
    except (ValueError,ArithmeticError,KeyError,OSError) as e:
        print('[FAIL]',str(e)[:220])
        raise SystemExit(1)
