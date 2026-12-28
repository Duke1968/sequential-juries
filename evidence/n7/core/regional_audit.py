"""Check full-domain suffix and rank filters independently of the incumbent."""
from itertools import permutations
from exact import Q, RANKS, abilities, scores, rho, joint
from select_order import SEEDS, prefix_limit, fixed_score, solve
from copy_slots import informative
from verify import examples

def check():
    if not __debug__:raise RuntimeError('enable assertions')
    cases=[(row,den) for name,row,den in examples]
    cases.extend([((497,740,1179,2068,2100,2372,3090),10000),
                  ((200,240,325,390,402,480,500),600),
                  ((2,3,4,5,6,7,8),1000),
                  ((95,96,97,98,99,100,101),102),
                  ((1,2,3,4,21,50,53),70)])
    for m in (-1,0,1):
        cases.append(((150,230+m,300,343,361,387,411),515))
    removed=adverse=rank=prefixes=covered=0
    for row,den in cases:
        a=tuple(Q(v,den) for v in row)
        ab=abilities(a)
        bits=60
        data=dict(scores(a,bits))
        floor=max(data.values())
        exact={o:rho(a,o) for o,v in data.items() if v+35>floor}
        best=max(exact.values())
        names={o for o,v in exact.items() if v==best}
        got,value,_=solve(a,1)
        assert best==value and set(got)==names
        seed_words={informative(a,o) for o in SEEDS if o in names}
        assert all(len(informative(a,o))==7 or informative(a,o) in seed_words for o in names)
        for seq in permutations(RANKS,4):
            pref=''.join(seq)
            rem=''.join(j for j in RANKS if j not in pref)
            old=prefix_limit(pref,ab,a,rem,bits)
            if old is None:continue
            prefixes+=1
            new=prefix_limit(pref,ab,a,rem,bits,regions=True)
            assert old[0]==new[0] and set(new[1])<=set(old[1])
            for suffix in set(old[1])-set(new[1]):
                cand=pref+suffix
                assert suffix==rem[0]+rem[2]+rem[1]
                removed+=1
                x,y,z=(a[int(i)] for i in rem)
                if 15*y<7*x+8*z:adverse+=1
                alt=[pref+j for j in new[1]]
                if data[cand]+35>max(data[o] for o in alt):
                    assert joint(a,cand)<max(joint(a,o) for o in alt)
                assert cand not in names
            for tail in permutations(rem):
                o=pref+''.join(tail)
                v=fixed_score(o,ab,bits,check_ranks=a,regions=True)
                if o not in SEEDS:
                    live=fixed_score(o,ab,bits,require_all=True)
                    if live is None:
                        covered+=1
                        if o in names:
                            assert informative(a,o) in seed_words
                    else:
                        assert live==v==data[o]
                if v is None:
                    rank+=1
                    assert o not in names,(row,o)
                else:
                    assert v==data[o]
            if row[0]==497 and pref=='5643':
                assert '021' in new[1]
                assert all(joint(a,pref+'021')>joint(a,pref+''.join(q))
                    for q in permutations('012') if ''.join(q)!='021')
    assert removed>adverse>0 and rank and covered
    print('[PASS]',len(cases),'profiles,',prefixes,'informative prefixes,',removed,
          'suffix exclusions,',adverse,'below the spacing cutoff,',rank,'rank exclusions,',
          covered,'nonseed orders containing a copier')

if __name__=='__main__':
    try:check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:120])
        raise SystemExit(1)
