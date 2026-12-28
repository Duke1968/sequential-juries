"""Exhaust the permutations and all alternatives of the proof, independent of ability sampling."""
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path
from fractions import Fraction as Q
import csv, io, sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from verify import exact

C = ('23410', '13420')
E = {'01432':'02431','02431':'12430','03421':'13420','12430':'13420'}
orders = tuple(''.join(p) for p in permutations('01234'))
def pair(x,y): return min(x,y)+max(x,y)
def graph(p):
    x,y,h,z,w = p
    if z<w: return 'last', {'reverse':p[:3]+w+z}
    if z=='4': return 'middle', {'move':x+y+z+h+w}
    if x=='4': return 'first', {'swap':y+x+h+z+w}
    if y=='4':
        assert max(x,h,z,w)=='3'
        choices={'small Y or all herd':C[0], 'large h':pair(x,h)+'4'+z+w}
        if h<z:
            # Both an active h and a copying h with active z give the same final target.
            choices['small h and z>h']=pair(x,z)+'4'+pair(h,w)[::-1]
        elif x=='3':
            assert p=='34210'
            choices['small h and h>z']=C[0]
        else:
            assert h=='3'   # h=Y > 1/2 in the remaining region
        return 'second',choices
    assert h=='4'
    if x>y: return 'third', {'swap':y+x+h+z+w}
    if p in C: return 'candidate',{}
    return 'bitonic', {'ADO':C[0], 'DADO':C[1], 'exchange':E[p]}

def exhaust(p,path=()):
    assert p in orders and p not in path
    if p in C: return {p}
    choices=graph(p)[1]
    assert choices
    return set.union(*(exhaust(q,path+(p,)) for q in set(choices.values())))

def table():
    buf=io.StringIO()
    out=csv.writer(buf,lineterminator='\n')
    out.writerow(('order','reduction','cases and targets','possible endpoints'))
    groups=Counter()
    for p in orders:
        tag,arcs=graph(p)
        ends=exhaust(p)
        assert ends and ends<=set(C)
        groups[tag]+=1
        out.writerow((p,tag,' | '.join(f'{a} -> {b}' for a,b in arcs.items()),' '.join(sorted(ends))))
    assert groups==dict(last=60,middle=24,first=12,second=12,third=6,bitonic=4,candidate=2)
    return buf.getvalue()

def trials():
    # Exact Bayes recursion in physical units. These probes play no role in the continuum proof.
    counts=Counter()
    for row in [(15,16,17,20,25),(38,39,40,52,62),(1,2,4,8,16),(1,25,49,50,99),
                (95,96,97,98,99),(5,7,9,10,20),(10,20,30,40,80),(5,37,39,52,80),
                (9,12,28,59,87),(20,29,34,56,60),(15,31,34,49,90),(5,6,42,45,80),
                (27,29,30,42,81),(1,7,14,28,56),(4,8,9,30,42),(10,17,41,70,98)]:
        a=tuple(Q(i,100) for i in row)
        c=a[-1]
        @lru_cache(None)
        def f(p): return exact(a,p)
        for p in orders:
            group,arcs=graph(p)
            if group=='candidate': continue
            if group=='bitonic':
                q=max(C,key=f)
                assert f(p)<f(q),(row,p,q)
            elif group=='second':
                x,_,h,z,w=[a[int(i)]/c for i in p]
                u=(4-2*x)/(8-c*c*x*(2+x))
                if a[3]*2<=c: q=C[0]
                elif h>=Q(1,2): q=arcs['large h']
                elif max(h,z)<=u: q=C[0]
                elif z>h:
                    q=arcs['small h and z>h']
                    if h<=u:
                        v=p[0]+'4'+p[3]+pair(p[2],p[4])[::-1]
                        assert f(p)<=f(v)<=f(q),(row,p,v,q)
                        counts['copy']+=1
                    else: counts['active']+=1
                else: q=arcs['small h and h>z']
                assert f(p)<=f(q),(row,p,q)
            else:
                q,=arcs.values()
                assert f(p)<=f(q) and (group=='last' or f(p)<f(q)),(row,p,q)
            counts['total']+=1
    assert counts['active'] and counts['copy']
    return counts

if __name__=='__main__':
    try:
        assert __debug__
        data=table()
        dest=Path(__file__).with_name('orders.csv')
        if sys.argv[1:]==['--emit']: dest.write_text(data)
        assert data==dest.read_text()
        n=trials()
        print(f"[PASS] All 120 orders, acyclic exhaustive reductions, {n['total']} exact checks including {n['copy']} copying-third exchanges and {n['active']} active low-third comparisons")
    except Exception as e: sys.exit(f'[FAIL] Assembly {type(e).__name__} {e}')
