"""Strict ordered receipt checks for the seven five-informative batch jobs.

Panel counts refer to launched nonempty roots. There are no empty roots.
A root may contain geometrically empty subboxes. Tail low launches 12
consecutive nonempty roots even though stdout aggregates their leaves.
No receipt asserts that each of those 12 subtrees has a particular size.

Five_third reports no depth, so max_depth=0 is a missing-data sentinel.
Its depth guard is 70 for both traversals. Five_close reports accepted
boxes only. Its visit field is that count, a lower bound on calls. Its
one-sided reciprocal-square clamp can silently discard children. All
other visit fields are reported counts or exact full-binary conversions.

Run python3 -B n7/audit/five_products.py for the rejection tests, the
per-root tail checks and one-sided guard arithmetic. Receipt checks must
be bound separately to the frozen source, driver, clean exit and log.
"""

JOBS=tuple('five_'+k+'/run' for k in ('positions','inc','third','tail','inner','close','last'))

# Sequential C++ reports followed by all and only the script's auxiliary outputs.
# Every body is exact, including punctuation, spelling, counts and order.
_REPORTS={
    JOBS[0]:(
        'fifth 258378 depth30',
        'rotation herd1 997082 depth27',
        'rotation herd0 279036 depth31',
        'mode0 visits 416175 depth35',
        'mode1 visits 545199 depth34',
        'two-vote identity and 37287 exact slope comparisons',
        '384 strict second-place comparisons with and without stopping including 96 copying equalities',
        '16 exact 120-order scans and three local obstructions'),
    JOBS[1]:(
        'curvature 155 boxes depth 11',
        '585 exact first-pair comparisons, 499 with a copying equality'),
    JOBS[2]:(
        'third-fourth swap: 18171 split and 3725595 general nodes',
        '72 likelihood comparisons and the agreement obstruction'),
    JOBS[3]:(
        'low rotation 101621 leaves depth 24',
        'high rotation 73316 leaves depth 22',
        '292 exact rotations including 124 thresholds and three swap counterexamples'),
    JOBS[4]:('five inner 8725063 nodes, depth 35',),
    JOBS[5]:(
        'derivative 1714118 boxes, depth 34',
        '52 five-voter scans, 6240 state likelihoods, 41 exchanges'),
    JOBS[6]:(
        '58673 visits depth 28',
        'fifth rank exclusion, 105664851 visits depth 41 secant 11400285',
        'six strict witnesses, 720 five-vote scores, 22 optimal extensions with five informative voters'),
}


def verify(job,lines):
    """Return (nonempty root panels, visits as documented, max_depth, empty roots)."""
    if not isinstance(job,str) or job not in _REPORTS:
        raise ValueError('Unknown five-informative job')
    try:received=tuple(lines)
    except TypeError as exc:raise ValueError('Expected a sequence of PASS lines') from exc
    if received!=tuple('[PASS] '+s for s in _REPORTS[job]):
        raise ValueError(job+' missing, unexpected, reordered or malformed PASS evidence')

    roots=visits=deep=0
    def require(ok):
        if not ok:raise ValueError(job+' inconsistent guard or tree count')
    def tree(number,d,limit,guard,r=1,leaves=False,internal_guard=False):
        nonlocal roots,visits,deep
        n=2*number-r if leaves else number
        require(n>=r and (n+r)%2==0 and 0<=d<=guard)
        internal=(n-r)//2
        require((internal if internal_guard else n)<=limit)
        if d:
            require(d<=internal and internal+r<=r*(1<<d))
        else:
            require(job==JOBS[2] and internal+r<=r*(1<<guard))
        roots+=r
        visits+=n
        deep=max(deep,d)

    if job==JOBS[0]:
        # fifth.cpp:118-136, (X,y,z,w,t) with w>=1/8 and 2Xy<=1.
        # Both upper coordinates are clamped against the opposite lower.
        # Each split midpoint is a grid step below its upper end or less,
        # hence <= floor of the reciprocal cutoff even after upward rounding.
        # Both children's lower corners are feasible. test takes by value.
        tree(258378,30,2000000,92,leaves=True,internal_guard=True)
        # second.cpp:44-61. The roots have z from 1/4 to 3/4, then 7/10.
        tree(997082,27,2000000,63,leaves=True,internal_guard=True)
        tree(279036,31,2000000,63,leaves=True,internal_guard=True)
        # transport.cpp:133-153. Two modes on [0,1] x [1/2,1] x [0,1].
        tree(416175,35,8000000,73)
        tree(545199,34,8000000,73)
    elif job==JOBS[1]:
        # verify.cpp:73-87. One t,e square. nodes counts unresolved internal nodes.
        tree(155,11,200000,30,leaves=True,internal_guard=True)
    elif job==JOBS[2]:
        # verify.cpp:113-137. Negative depth starts at -100, stops at -30.
        # u<=.476,w>=7/8,t<=1/6,e<=3/8. General u<=3/4,w>=4/11.
        # Both increment before any clamp. The node budget is cumulative.
        tree(18171,0,24000000,70)
        tree(3725595,0,24000000,70)
        require(visits<=24000000)
    elif job==JOBS[3]:
        # verify.cpp:125-156. Counter before ok, even for empty intersections.
        # For each i=2..13, w runs from i/16 to (i+1)/16, x,y from i/16
        # to 1 and t over the full unit interval. The 13th root has w,x,y
        # all in [7/8,1]. Neither branch returns before counting a leaf.
        tree(101621,24,1000000,61,r=12,leaves=True)
        tree(73316,22,1000000,61,leaves=True)
    elif job==JOBS[4]:
        # verify.cpp:194-208. One x/w,w,q,t root with w>=floor_grid(2/9).
        # The standalone check.py is outside this shell driver.
        tree(8725063,35,25000000,80)
    elif job==JOBS[5]:
        # verify.cpp:59-85. One root in u,y,e,C,t. C ranges from 13/8 to 2.
        # The accepted count omits discarded t>1/C² cells and internal calls.
        # Even the minimum possible number of binary calls fits the resource cap.
        require(2*1714118-1<=30000000 and 1714118<=1<<34 and 34<90)
        roots,visits,deep=1,1714118,34
    else:
        # pair.cpp:99-119. Root starts at x=floor_grid(.707). Counts before trims.
        tree(58673,28,3000000,81)
        # last.cpp:107-131. Root starts at a=floor_grid(8/13). Both endpoints
        # of each ordered coordinate vector are sorted after the two sweeps.
        # Each half contains at least the lower or upper vector of its parent.
        tree(105664851,41,110000000,75)
        require(0<11400285<=(105664851+1)//2)
    return roots,visits,deep,0


# One path in source root order, low i=2..13 and high i=14, respectively.
# Each pair records the stopping depth and the binary route (right child=1).
_PATHS=((6,56),(9,448),(12,3587),(13,7174),(14,13333),(14,13333),
        (14,13337),(13,5653),(13,5657),(13,3370),(12,1625),(13,2534),(15,3699))


def _root_paths():
    """Follow one exact ordered interior input per root, without redoing the covering."""
    from fractions import Fraction as Q
    from zero_opener import value, kernel, probe
    source=kernel('five_tail/verify.cpp',133)+r"""
#include <iostream>
int main(){
   int i;
   while (std::cin>>i){
      const bool high=i==14;
      Box b={R(i*S/16,high?S:(i+1)*S/16),R(i*S/16,S),R(i*S/16,S),R(0,S)};
      const I W=(2*i+1)*S/32, X=(W+S)/2, Y=(X+S)/2;
      const I target[]={W,X,Y,S/4};
      const int low[]={6,2,3,1}, hi[]={5,5,5,2};
      auto weights=high?hi:low;
      I depth=0, route=0;
      while(!ok(b,high)){
         int k=0;
         for(int j=1;j<=3;++j)
            if((b[j].h-b[j].l)*weights[j]>(b[k].h-b[k].l)*weights[k])k=j;
         I mid=(b[k].h+b[k].l)/2;
         check(mid>b[k].l&&mid<b[k].h&&depth<32);
         if(target[k]>mid){b[k].l=mid;route=2*route+1;}
         else {b[k].h=mid;route*=2;}
         ++depth;
       }
       for(int j=0;j<4;j++)check(b[j].l<=target[j]&&target[j]<=b[j].h);
       std::cout<<depth<<" "<<route<<"\n";
   }
}
"""
    out=probe(list(map(str,range(2,15))),source)
    for i,(depth,code) in enumerate(out,2):
        w=Q(2*i+1,32)
        x=(1+w)/2
        y=(1+x)/2
        assert Q(i,16)<w<Q(i+1,16) and w<x<y<1
        assert 0<depth<=(24 if i<14 else 22) and 0<=code<2**depth
        for e in (w,(x+y)/2):
            new=value((w,x,y,1,e),Q(1,4),stop=True)
            old=value((x,y,1,w,e),Q(1,4),stop=True)
            assert new>old
    return tuple(out)


def _selftest():
    if not __debug__:raise RuntimeError('Assertions required for selftest')
    totals=((5,4030363,35,0),(1,309,11,0),(2,3743766,0,0),(13,349861,24,0),
            (1,8725063,35,0),(1,1714118,34,0),(2,105723524,41,0))
    rejected=0
    for job,target in zip(JOBS,totals):
        payload=['[PASS] '+s for s in _REPORTS[job]]
        assert verify(job,payload)==target
        bad=[(job+'/other',payload),(job,None),(job,payload+['[PASS]'])]
        for i,line in enumerate(payload):
            bad.extend([(job,payload[:i]+payload[i+1:]),(job,payload+[line]),
                        (job,payload[:i]+[line+'0']+payload[i+1:])])
        if len(payload)>1:bad.append((job,list(reversed(payload))))
        for name,lines in bad:
            try:verify(name,lines)
            except ValueError:rejected+=1
            else:raise AssertionError('Rejected payload was accepted')
    # Independently exhaust the symmetric reciprocal clamping argument on
    # smaller fixed grids, including post-clamp box faces touching zero.
    faces=0
    for S in (8,16,32,64):
        for x in range(S+1):
            for y in range(S+1):
                if 2*x*y>S*S:continue
                hi=S if not y else min(S,(S*S+2*y-1)//(2*y))
                for m in range(x+1,hi):
                    assert 2*m*y<=S*S
                    faces+=1
    assert _root_paths()==_PATHS
    return len(totals),rejected,faces,len(_PATHS)


if __name__=='__main__':
    print('[PASS] jobs, malformed cases, reciprocal faces, tail paths',_selftest())
