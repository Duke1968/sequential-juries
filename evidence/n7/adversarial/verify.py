"""Exact n=7 strict-winner and fixed-ratio reversal certificates."""
from pathlib import Path
import csv,sys
sys.dont_write_bytecode=True
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parents[0]/'core'))
from exact import Q,ORDERS,scores,joint,rho
bits=90
rows=[
 ('eighth',(56,57,58,137,177,178,192),[1127],['3465120']),
 ('ratio',(3697,3796,3797,3798,3799,3800,9348),[13111],['3456120']),
 ('reentry',(76,77,78,164,212,213,226),[7533,3900,1594,830,247,244],
     ['2356410','3465120','3465210','3456210','3456120','3456210']),
 ('disjoint',(4,5,6,1076,1077,1088,1367),[20000,6500,4222,4050,2000],
     ['2356401|2356410','2456301|2456310','4563210','3564201|3564210',
      '3456012|3456021|3456102|3456120|3456201|3456210'])]
def certificate(p,d,names):
    a=tuple(Q(i,d) for i in p)
    vals=dict(scores(a,bits))
    assert tuple(vals)==ORDERS and len(vals)==5040
    ids=names.split('|')
    vl=sorted(((y,o) for o,y in vals.items() if o not in ids),reverse=True)
    lower=min(vals[o] for o in ids)
    gap=lower-vl[0][0]-35
    assert gap>0,(a,names,vl[:2])
    exact=[]
    for o in ids+[vl[0][1]]:
        h=joint(a,o)
        assert h==rho(a,o) and vals[o]<=h*(1<<bits)<vals[o]+35
        exact.append(h)
    assert len(set(exact[:-1]))==1 and exact[0]>exact[-1]
    return gap
def verify():
    if not __debug__: raise RuntimeError('enable assertions')
    table=[]
    for kind,p,ds,alloc in rows:
        assert len(ds)==len(alloc)
        for d,names in zip(ds,alloc):
            gap=certificate(p,d,names)
            table.append([kind,' '.join(map(str,p)),d,names,gap])
    with (base/'certificates.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(['case','ability_numerators','denominator','exact_optima','strict_gap_numerator_denominator_2_pow_90'])
        w.writerows(table)
    print('[PASS]',len(table),'full n=7 scans,',len(table)*5040,'permutations, all optimum sets including reentry verified')
if __name__=='__main__':
    try:verify()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
