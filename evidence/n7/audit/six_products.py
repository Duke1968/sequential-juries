"""Six-observation position and opening receipts. Diagnostics regenerated separately."""
import re

JOBS=tuple(n+'/run' for n in ('six_all','six_front','six_late','six_positions','six_highz',
                               'six_sec_order','six_second','six_last','six_inc'))+('six_front/active',)
AUX={
    "six_all": [
        "30 full rank and truncation scans, 96 global maximizers, 11 interleavings with an interior copier, all four lengths"
    ],
    "six_late": [
        "361 sixth-position exchanges, 241 thresholds, two failures of stronger local claims",
        "392 fifth-position exchanges, 240 boundary cases and 150 relaxed pairs"
    ],
    "six_positions": [
        "28 full 720-order checks, 17 tied profiles, 9 direct likelihood scans, second-position obstruction",
        "opening comparison, clipped and active paths, divided moment identity"
    ],
    "six_highz": [
        "120 exact likelihood comparisons, insertion and sorting bounds"
    ],
    "six_sec_order": [
        "216 rational profiles, 26 with fourth-vote copying, 91 positive reversal bounds, one local obstruction"
    ],
    "six_second": [
        "26172 closed-grid coverage checks including chart boundaries",
        "192 active rational profiles, 16 full six-voter scans",
        "two rational obstructions to simple exchanges"
    ],
    "six_last": [
        "312 independent final-pair comparisons, 96 copying equalities, 80 ties"
    ],
    "six_inc": [
        "1380 exact opening swaps and four obstructions"
    ]
}

def require(ok,label):
    if not ok:raise ValueError(label)

def verify(job,lines):
    require(job in JOBS,'unknown six-voter job')
    name=job.split('/')[0]
    markers=list(lines)
    def take(pattern):
        hits=[m for row in markers if (m:=re.fullmatch(r'\[PASS\] '+pattern,row))]
        require(len(hits)==1,'missing or duplicate '+pattern)
        markers.remove(hits[0].group(0))
        return tuple(map(int,hits[0].groups()))
    for diag in AUX.get(name,[]):take(re.escape(diag))
    products=total=depth=0
    def add(v,d,count=1):
        nonlocal products,total,depth
        require(v>=count and d>=0,'counts')
        products+=count
        total+=v
        depth=max(depth,d)
    if name=='six_all':
        for i,(visits,D) in enumerate(zip((3291915,4890827,67065749,9195713,17067637,2376863),
                                         (42,35,42,42,42,42))):
            n,v,l,t,d=take(rf'block{i} orders(\d+) visits(\d+) leaves(\d+) tests(\d+) depth(\d+)')
            require(n==(1 if i else 235) and v==visits==2*l-1 and d==D and v<=t<=2*n*v,'ranks')
            add(v,d)
    elif job=='six_front/run':
        take('first-six 133738077 nodes, depth 39')
        take('first-six ascending 81597177 nodes, depth 41')
        add(133738077,39)
        add(81597177,41)
    elif job=='six_front/active':
        for i,(v,d) in enumerate([(1473121,32),(2581739,34)]):
            take(f'active mode{i} {v} nodes, depth {d}')
            add(v,d)
    elif name=='six_late':
        for m,i,n in [(2,0,3770),(2,1,4296),(1,0,313581),(1,1,68108),(0,0,90718),(0,1,159339)]:
            d,=take(rf'mode{m} half{i} {n} leaves depth(\d+)')
            require(0<d<=69 and 2*n-1<5000000,'sixth traversal')
            add(2*n-1,d)
        leaves=previous=0
        for j in range(8):
            l,d=take(rf'slice{j} leaves (\d+) depth (\d+)')
            require(l>leaves and max(previous,3)<=d<=16,'slice ordering')
            add(2*(l-leaves)-1,d)
            leaves,previous=l,d
        take('leaves 2459 depth 16')
        require((leaves,previous)==(2459,16),'slice totals')
    elif name=='six_positions':
        for label,v,d in [('fifth residual',3460955,35),('second low',76047901,40)]:
            take(f'{label} {v} nodes depth {d}')
            add(v,d)
    elif name=='six_highz':
        for j,(v,d,r) in enumerate([(21872839,41,6717),(35771915,42,95657)]):
            take(f'high chart {j}, {v} nodes, depth {d}, {r} by direct comparison')
            add(v,d)
    elif name=='six_sec_order':
        v,d=take(r'two strong successors, (\d+) nodes, depth (\d+)')
        require(1<=d<=75 and 2*d+1<=v<=150000000 and v%2==1,'two strong successors')
        add(v,d)
    elif name=='six_second':
        for j,(v,d) in enumerate([(1557218,30),(1302080,27),(300391,26),
                                  (33599799,34),(5166260,30),(157237937,45)],1):
            take(f'active comparison {j} {v} visits depth {d}')
            add(v,d)
    elif name=='six_last':
        take('derivative 3507 intervals')
        add(3507,0)
        take('fourth-place suffix comparison, 16611788 continuation nodes depth 46')
        add(16611788,46,4*17+10)
        for j,v in enumerate((1355,463,2867,42155)):
            d,=take(rf'case {j} n{v} d(\d+)')
            require(0<d<=73 and 2*d+1<=v,'case tree')
            add(v,d)
    elif name=='six_inc':
        take('six-observation tail bounds, 1319 leaves depth 17')
        take('high 3573 24')
        add(2*1319-3,17,3)
        add(2*3573-1,24)
    require(not markers and products,'unrecognized or incomplete '+job)
    return products,total,depth,0
