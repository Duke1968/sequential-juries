"""Format and mutation tests only. Synthetic records never enter the evidence ledger."""
from itertools import permutations
from unittest.mock import patch
from six_products import AUX, JOBS, verify
from six_ranks import check_rank_lines
import six_positions

def products():
    examples={}
    def put(tag,lines):
        job=tag if '/' in tag else tag+'/run'
        examples[job]=['[PASS] '+row for row in lines+AUX.get(tag,[])]
    # Dummy guard-respecting fields exercise the grammar and counters only.
    sizes=[3291915,4890827,67065749,9195713,17067637,2376863]
    put('six_all',[f'block{i} orders{235 if i==0 else 1} visits{v} leaves{(v+1)//2} tests{v} depth{35 if i==1 else 42}'
                   for i,v in enumerate(sizes)])
    put('six_front',['first-six 133738077 nodes, depth 39','first-six ascending 81597177 nodes, depth 41'])
    put('six_front/active',['active mode0 1473121 nodes, depth 32','active mode1 2581739 nodes, depth 34'])
    leaves=(3770,4296,313581,68108,90718,159339)
    put('six_late',[f'mode{2-i//2} half{i%2} {v} leaves depth32' for i,v in enumerate(leaves)]+
        [f'slice{i} leaves {300*(i+1) if i<7 else 2459} depth 16' for i in range(8)]+
        ['leaves 2459 depth 16'])
    put('six_positions',['fifth residual 3460955 nodes depth 35','second low 76047901 nodes depth 40'])
    put('six_highz',['high chart 0, 21872839 nodes, depth 41, 6717 by direct comparison',
                     'high chart 1, 35771915 nodes, depth 42, 95657 by direct comparison'])
    put('six_sec_order',['two strong successors, 31 nodes, depth 4'])
    put('six_second',[f'active comparison {i} {v} visits depth {d}' for i,(v,d) in
                      enumerate(zip((1557218,1302080,300391,33599799,5166260,157237937),
                                    (30,27,26,34,30,45)),1)])
    put('six_last',['derivative 3507 intervals','fourth-place suffix comparison, 16611788 continuation nodes depth 46']+
        [f'case {j} n{v} d20' for j,v in enumerate((1355,463,2867,42155))])
    put('six_inc',['six-observation tail bounds, 1319 leaves depth 17','high 3573 24'])
    return examples

def check():
    ex=products()
    assert set(JOBS)==set(ex)
    panels=rejects=0
    for job,rows in ex.items():
        count,V,D,z=verify(job,rows)
        assert 0<count<V and D>0 and not z
        panels+=count
        if job=='six_late/run':assert V==2*(3770+4296+313581+68108+90718+159339+2459)-14
        for i in range(len(rows)):
            for bad in (rows[:i]+rows[i+1:],rows+[rows[i]],rows[:i]+['[PASS] extra']+rows[i+1:]):
                try:verify(job,bad)
                except ValueError:rejects+=1
                else:raise AssertionError(job)
    check_rank_lines(ex['six_all/run'])
    with patch.object(six_positions,'receipt',side_effect=lambda _,job:ex[job]):
        six_positions.replay(None)
    for job in ('six_all/run','six_late/run'):
        ex[job].pop()
        try:
            if job.startswith('six_all'):check_rank_lines(ex[job])
            else:
                with patch.object(six_positions,'receipt',side_effect=lambda _,key:ex[key]):
                    six_positions.replay(None)
        except AssertionError:rejects+=1
        else:raise AssertionError(job)
    # The rank projection keeps exactly four orders for each prefix.
    keep=[w for w in permutations(range(6)) if 0 in w[:3] and min(w[3:])!=w[5]]
    assert len(keep)==240 and len({w[:3] for w in keep})==60
    return panels,rejects

if __name__=='__main__':
    try:
        if not __debug__:raise ValueError('assertions disabled')
        n,r=check()
        print('[PASS] 10 synthetic schemas,',n,'counted roots,',r,'malformed cases rejected, no interval evidence')
    except Exception as exc:
        import traceback
        print('[FAIL]',type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno,str(exc)[:100])
        raise SystemExit(1)
