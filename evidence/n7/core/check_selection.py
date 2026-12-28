"""Audit the prefix upper bounds against all six completions, including ties."""
from exact import scores,rho,abilities,Q
from select_order import solve,select,prefix_limit,fixed_score,k,RANKS,suffix_ties,three_orders
from verify import examples
from itertools import permutations
from pathlib import Path
import csv,sys
from random import Random

def data():
    for o,row,d in examples: yield o,row,d
    for row,d in [((1,2,3,4,5,8,20),21),((95,96,97,98,99,100,250),2000),
        ((5,90,96,97,98,100,251),5000),((95,96,97,98,99,100,255),3000),
        ((95,96,97,98,99,100,260),3000),((1,2,3,4,5,8,21),22),((91,92,93,94,95,96,240),3000),
        ((3697,3796,3797,3798,3799,3800,9348),13111),((91,92,93,94,95,96,252),3000),((1,2,3,4,5,9,24),25),((94,95,96,97,98,99,264),3000),((1,2,3,4,5,8,22),23),((1,2,3,4,5,6,18),19),
        ((95,96,97,98,99,100,275),2000),
        ((5,90,96,97,98,100,275),5000),((95,96,97,98,99,100,280),3000),
        ((95,96,97,98,99,100,287),3000),((1,3,4,6,7,8,23),100),((1,2,4,8,16,32,64),100),
        ((1,2,4,7,8,16,17),18),((1,2,3,4,5,6,7),8),((19,21,27,28,33,39,47),50),
        ((3,19,41,45,88,99,100),101),((1,2,3,1000,1001,1002,1003),1100),
        ((3,5,7,11,13,17,19),1000000),((993,994,995,996,997,998,999),1000),
        ((95,96,97,98,99,100,200),2000),((95,96,97,98,99,100,199),2000),
        ((1,2,970,980,990,1000,2500),100000),((1,900,970,980,990,1000,2500),100000),
        ((950,960,970,980,990,1000,2499),5000),((1,3,4,7,8,11,22),23),
        ((115,116,117,118,120,170,340),10000),((125,126,127,128,130,170,361),10000),
        ((90,95,99,100,169,170,340),10000),((95,98,100,101,169,170,340),10000)]:
        yield '',row,d
    for den in (10000,12000,30000,1000000): yield '',tuple(range(9993,10000)),den
    rng=Random(734712)
    for i in range(10):
        yield '',tuple(sorted(rng.sample(range(1,131),7))),131

def tied_boundaries():
    """Live 2-2 history. Exercise each copying equality from both sides."""
    x,y,p,C=(Q(i,100000) for i in (980,990,1000,2500))
    ell=k(-k(k(-x/2,y),p),C)
    c=Q(970,100000)
    assert 0<ell<c
    v,w=k(-ell,c),k(ell,c)
    a=k(-v,w)
    for lo,mid,count in [(v/2,3*v/4,4),(v/2,v,4),(v/2,5*v/4,1),
                        (a/3,(v+w)/2,2),(a/2,w,2),(a/2,(w+c)/2,1),
                        (a,w,2),((a+w)/2,w,1)]:
        profile=(lo,mid,c,x,y,p,C)
        test={'3456'+''.join(s) for s in permutations('012')}
        vals={o:rho(profile,o) for o in test}
        best=max(vals.values())
        want=tuple(sorted(o for o,u in vals.items() if u==best))
        top={o[4:] for o in want if o[4:] in ('210','120')}
        assert {'3456'+s for s in suffix_ties(profile,'3456',top)}==set(want)
        names,value,stats=solve(profile)
        assert names==want and value==best and len(names)==count and stats['scored']==1,(lo,mid,'live ties')

def check():
    if not __debug__: raise RuntimeError('enable assertions')
    tied_boundaries()
    out=[]
    total=excluded=two_suffix_tests=0
    three_tests=[]
    separated_costs=set()
    for j,(want,row,d) in enumerate(data()):
        a=tuple(Q(x,d) for x in row)
        bits=90
        ab=abilities(a)
        ties,val,stats=solve(a,bits,regions=False)
        assert 'position' not in stats and 'first_pair' not in stats
        got=ties[0]
        vals=dict(scores(a,bits))
        best=max(vals.values())
        good={o:rho(a,o) for o,v in vals.items() if v+35>best}
        assert good[got]==val==max(good.values()),(a,got,'maximum')
        assert not want or got==want,(a,want,got)
        assert ties==tuple(sorted(o for o,v in good.items() if v==val)),(a,ties,'ties')
        tt,v,regions=solve(a)
        assert (tt,v)==(ties,val),(a,'regions')
        if a[-1]>=2*a[-2]:
            assert three_orders(a)[:2]==(ties,val)
            assert regions['scored']<=3 and not regions.get('additional_tie_tests',0)
            assert all(o[:4] in ('3456','2456') for o in tt)
        if a[-1]>=2*a[-2] or 100*a[0]>=99*a[-1] or a[-1]*100==199*a[-2]:
            oo,vv,single=solve(a,all_ties=False)
            assert vv==val and len(oo)==1 and oo[0] in ties,(a,'one order')
            if a[6]>=2*a[5] and 8*a[6]>=min(4*a[5]+17*a[4],6*a[5]+17*a[3]):
                assert oo==('3456210',) and regions['weakfive']==1 and regions['scored']==1
                assert all(o[:4]=='3456' for o in tt)
                if 8*a[6]>=min(4*a[5]+19*a[4],6*a[5]+17*a[3]):
                    assert len(tt)==6
            elif 2*a[-1]>=5*a[-2]:
                assert oo==('3456210',) and single['scored']==1
                assert all(o[:4]=='3456' for o in tt)
                separated_costs.add(regions['scored'])
            elif 50*a[-1]>=123*a[-2]:
                assert oo[0] in ('3456210','3456120') and single['scored']<=2
                assert all(o[:4]=='3456' for o in tt)
                separated_costs.add(regions['scored'])
            elif a[-1]>=2*a[-2]:
                assert regions['three']==1 and single['scored']==3
                coarse,cv,cc=solve(a,1)
                assert (coarse,cv)==(ties,val) and cc['scored']==3 and cc['additional_tie_tests']==0
                three_tests.append(cc['scored'])
            else:
                assert 'position' not in regions
        if j in (0,7,9):
            r,t,u=select(a,20)
            assert t==val,(a,r,got,'coarse')
        if j==0:
            low_ties,low_val,low_stats=solve(a,12,regions=False)
            assert low_stats['rank']>0 and (low_ties,low_val)==(ties,val),(a,'rank fallback')
        for names in permutations(RANKS,4):
            pref=''.join(names)
            rem=''.join(x for x in RANKS if x not in pref)
            bound=prefix_limit(pref,ab,a,rem,bits)
            if bound is None: continue
            limit,choices=bound
            possible=max(vals[pref+s] for s in choices)
            if 8*a[-1]>=15*a[-2] and pref[3]=='6':
                restricted,small=prefix_limit(pref,ab,a,rem,bits,regions=True)
                assert restricted==limit and small==[s for s in choices if s[2]==rem[0]]
                assert 1<=len(small)<=2
                floor=max(vals[pref+s] for s in small)
                near=[pref+''.join(s) for s in permutations(rem)
                      if ''.join(s) not in small and vals[pref+''.join(s)]+35>floor]
                if near:
                    best_small=max(rho(a,pref+s) for s in small)
                    assert all(rho(a,o)<=best_small for o in near),(a,pref,'two suffixes')
                two_suffix_tests+=1
            for tail in permutations(rem):
                o=pref+''.join(tail)
                if j in (0,2,5,8,10,15,24) or o in ties:
                    ranked=fixed_score(o,ab,bits,check_ranks=a)
                    if ranked is None:
                        assert o not in ties,(a,o,'rank')
                        excluded+=1
                    else:
                        assert ranked==vals[o],(a,o,'screened score')
                assert vals[o]<limit,(a,o,'bound')
                assert vals[o]<possible+35,(a,o,'choices')
                if vals[o]+35>limit:
                    assert rho(a,o)*(1<<bits)<limit,(a,o,'near bound')
                total+=1
        out.append([got,d,' '.join(map(str,row))]+[stats.get(k,0) for k in ('deferred','bounded','retained','rank','scored','refined','additional_tie_tests')]
                   +[regions.get(k,0) for k in ('three','scored','additional_tie_tests')])
    assert excluded>0 and separated_costs=={1,2} and three_tests and two_suffix_tests
    with Path(__file__).with_name('screen.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(['selected','den','numerators','deferred_prefixes','excluded_by_bound','surviving_prefixes','excluded_by_rank','fixed_orders_scored','exact_finalists','additional_tie_tests',
                    'default_three_order_rule','default_fixed_orders_scored','default_additional_tie_tests'])
        w.writerows(out)
    print('[PASS]',len(out),'exact full scans,',total,'completion checks,',excluded,'rank exclusions checked, general scores range',min(r[7] for r in out),max(r[7] for r in out))
    print('[PASS]',two_suffix_tests,'two-suffix checks,',len(three_tests),'one-bit regional scans, maximum',max(three_tests),'scores')
if __name__=='__main__':
    try: check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
