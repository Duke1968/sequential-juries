"""Large-ratio lower bounds. No sorting rule or tolerance in the reference scores."""
from itertools import permutations
from fractions import Fraction as Q
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import sys
from likelihood import exhaustive
from replay import BASE,ROOT,sha

TIGHT=[
 ((33,51,54,59),'3456210','3456120',57647097240939),
 ((42,43,44,45),'3456120','3456210',1792553547411),
 ((28,48,54,70),'2456310','2546310',80675650964425),
 ((54,56,57,77),'2356410','2456310',13769510170816)]
SEVEN=[
 ((74,80,91,98,99,100,175),57,10000,'3456210',56062),
 ((57,60,69,85,98,100,175),23,10000,'2456310',92422),
 ((78,80,82,90,93,100,175),57,10000,'3456120',223525),
 ((70,74,76,98,99,100,175),1,10000,'2356410',6756985),
 ((700,740,760,990,995,1000,1820),1,100000,'2356410',8599558)]
THREE=[
 ((100,768,769,895,896,1000,2000),100000,'3456210'),
 ((742,747,827,897,986,1000,2000),10000,'2456310'),
 ((9800,9996,9997,9998,9999,10000,23000),23923,'3456120')]
SIX=[((10,41,61),'345621'),((31,52,69),'245631'),((49,52,78),'235641')]

def check(ok,why):
    if not ok: raise ValueError(why)

def best(nums,den,winner,runner=None):
    check(len(nums)==7 and all(x<y for x,y in zip((0,)+nums,nums+(den,))),'domain')
    result,_=exhaustive(nums,den)
    check(len(result)==5040,'coverage')
    w,s,q=sorted(result,key=result.get,reverse=True)[:3]
    check(w==winner and result[w]>result[s],('winner',nums,winner,w,s))
    if runner:
        check(s==runner and result[s]>result[q],('runner',nums,s,q))
    return result[w]-result[s]

def seven():
    for row,w,s,n in TIGHT:
        gap=best(row+(79,80,130),240,w,s)
        check(n<gap*10**18<n+1,('tight',w))
    check(len({w for _,w,_,_ in TIGHT})==4,'four distinct')
    print('[PASS] C=13/8 four margins and unique runners-up',flush=True)
    for nums,p,d,w,n in SEVEN:
        gap=best(tuple(p*i for i in nums),d,w)
        check(n*gap>1,('strict reciprocal gap',w,nums))
    check({w for _,w,_,_ in TIGHT}=={w for nums,_,_,w,_ in SEVEN if 4*nums[-1]==7*nums[-2]},'7/4 set')
    print('[PASS] four distinct winners at 7/4, five global reciprocal margins',flush=True)
    u=(76309073,77225582,99985011,99999378,99999483,100000000,187625000)
    check(800*u[-1]==1501*u[-2],'ratio')
    gap=best(tuple(1184057*i for i in u),10**15,'2356410','2456310')
    check(10**14*gap>237,'fine margin')
    print('[PASS] C=1501/800 exact margin above 237/10^14',flush=True)
    for nums,d,w in THREE:
        check(nums[-1]>=2*nums[-2],'three domain')
        best(nums,d,w)
    check(len({w for _,_,w in THREE})==3,'three distinct')
    print('[PASS] three distinct global winners at ratio at least two',flush=True)

def six_scores(nums):
    a={str(j+1):Q(x,1000) for j,x in enumerate(nums)}
    scores={}
    # Prior-weighted joint likelihoods. Stop at 4 or select the favorite after 6.
    def visit(prefix,remaining,rows,reward):
        if not remaining:
            scores[prefix]=reward+sum(max(p,q) for p,q,k in rows)
            return
        i=len(prefix)+1
        for j in remaining:
            live=[]
            h=a[j]
            r=reward
            for p,q,k in rows:
                cut=min(1,max(-1,(q-p)/((p+q)*h)))
                U=(1-cut)*Q(1,2)
                V=h*(1-cut**2)/4
                A,B=p*(U+V),q*(U-V)
                for x,y,l in ((A,B,k+1),(p-A,q-B,k)):
                    if x+y==0:continue
                    check(min(x,y)>0 and (x>y)==(l>k),'state orientation')
                    if l==4:r+=x
                    elif i-l==4:r+=y
                    else:live.append((x,y,l))
            visit(prefix+j,remaining.replace(j,''),live,r)
    visit('','123456',[(Q(1,2),Q(1,2),0)],Q(0))
    check(set(scores)=={''.join(s) for s in permutations('123456')},'six words')
    return scores

def six():
    for ns,w in SIX:
        scores=six_scores(ns+(79,80,130))
        check({u for u,v in scores.items() if v>=scores[w]}=={w},('six optimum',ns,w))
    print('[PASS] three strict six-list witnesses at 13/8, 2160 exact scores',flush=True)

def counts():
    check(sha(BASE)=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','archive')
    with ZipFile(BASE) as z:
        for name in ('copy_slots','exact','select_order','six_pool'):
            p='n7/core/'+name+'.py'
            check(sha(ROOT/p)==sha256(z.read(p)).hexdigest(),p)
    sys.path.insert(0,str(ROOT/'n7/core'))
    from select_order import ten_openings
    for j,n in enumerate((20,20,15,7,4,1)):
        nums=tuple((432 if i<j else 985)+i for i in range(5))+(1000,1625)
        scores,_=exhaustive(nums,2000)
        want=max(scores.values())
        tops=tuple(sorted(w for w,v in scores.items() if v==want))
        names,value,stats=ten_openings(tuple(Q(x,2000) for x in nums))
        check(value==want and names==tops and stats['scored']==n,('counts',j))
    print('[PASS] 20,20,15,7,4,1 selector counts, all winners, 30240 exact scores',flush=True)

if __name__=='__main__':
    try:
        seven()
        six()
        counts()
    except (ValueError,ArithmeticError,KeyError,OSError) as e:
        print('[FAIL]',str(e)[:220])
        raise SystemExit(1)
