"""Match baseline driver outputs to independently derived finite products."""
from itertools import product
import re

def require(assertion,label):
    if not assertion:
        raise ValueError(label)

def seven_fourinc(mode):
    # Only k=96 permits a tail above 5/8. Never conflate this with ordinary 7/3/1.
    domain=[(7,3,1)] if mode else list(product(range(8),range(4),range(3)))
    for i,j,s in domain:
        # Before processing the box, max(x,z,c,d) has to reach 8/13.
        cap=max(4*(i+1),8*(j+1),32 if mode else 20 if i>=6 else 16)
        empty=13*cap<8*32
        yield f'{i}/{j}/{s} visits '+r'(\d+) depth (\d+) swaps (\d+) direct (\d+)',empty

def match(job,lines):
    import third_products, five_products, six_products, six_third_products, six_four_products
    for module in (third_products, five_products, six_products, six_third_products, six_four_products):
        if job in module.JOBS:
            return module.verify(job,lines)
    tests=[]
    auxiliary=[]
    if job=='small_open/pair':
        tests=[(tag+r', (\d+) leaves, depth (\d+)',False)
               for tag in ('small pair 17/32','second voter above one half')]
    elif job=='seven_second/run':
        tests=[(rf'second chart {i}, (\d+) nodes, depth (\d+)',False) for i in range(3)]
        auxiliary=[r'weak-tail insertion, \d+ exact comparisons',r'\d+ independent packet checks .*']
    elif job in ('seven_fourinc/run','seven_fourinc/run:96'):
        tests=list(seven_fourinc(job.endswith(':96')))
        auxiliary=[r'\d+ rational secants and enclosures, .*',r'exact seven-informative obstruction .*']
    elif job=='q3top/run':
        tests=[(rf'{i} (\d+) nodes (\d+) depth',False) for i in (0,1)]
        tests.extend((rf'3564120 w {w} t {j} visits (\d+) depth (\d+) '
                      r'secant (\d+) direct sort (\d+) quadratic (\d+)',False)
                     for w,j in product((29,30),range(6)))
        auxiliary=[r'\d+ joint-likelihood secants, \d+ successful comparisons']
    elif job=='seven_first/run':
        tests=[(rf'{p} quarter {i} tail {j} nodes (\d+) depth (\d+)'+
                (r' direct (\d+) swap (\d+)' if p=='fourth' else ''),False)
               for p,n in (('third',3),('fourth',4)) for i,j in product(range(n),range(3))]
        auxiliary=[r'384 rational profiles, \d+ direct, \d+ swap, \d+ third and \d+ fourth moment checks',
                   'fully informative obstruction to a uniform opening exchange',
                   'both rounding regression profiles at both dyadic precisions']
    elif job in ('thirdlast/run','midseven/run'):
        tags=['trailer','tied'] if job=='thirdlast/run' else ['middle']
        tests=[(tag+r' (\d+) nodes (\d+) leaves depth (\d+)',False) for tag in tags]
    elif job=='u7bca/run':
        tests=[(rf'z panel {j} visits (\d+) maximum depth (\d+)',False) for j in (6,7)]
        auxiliary=['252 exact likelihood comparisons, 56 fifth-vote thresholds']
    elif job=='suffix_half/run':
        tests=[(rf'slab{j} check{k} visits(\d+) leaves(\d+) depth(\d+)',False)
               for j in range(4,32) for k in range(1+(j>=8))]
        auxiliary=[re.escape('two probability comparisons with nonnegative coefficients [(10, 6, 5), (10, 11, 5)]'),
                   r'1088 complete suffix scans, \d+ strict, \d+ threshold equalities, \d+ two live splits, \d+ low tied inputs']
    elif job=='seven_highz/run':
        tests=[(rf'seven chart {j}, (\d+) nodes, depth (\d+), (\d+) by splitting the last ability',False)
               for j in range(2)]
        auxiliary=['192 exact seven-voter comparisons by joint likelihoods']
    elif job=='q3mid/run':
        tests=[(rf'{i} (\d+) nodes (\d+) depth',False) for i in (0,1)]
        tests.extend((rf'3564120 w{w} c{lo}-{hi} visits (\d+) depth (\d+) '
                      r'quadratic (\d+) swap (\d+) center (\d+) sort (\d+)',False)
                     for w,(lo,hi) in product((27,28),((2,5),(5,8),(8,16))))
        auxiliary=[r'q3mid, 450 suffix bounds, 280 boxes, \d+ quadratic, \d+ swap, \d+ prior tests']
    elif job=='half_second/run':
        tests=[(rf'{tag} slab{j} visits(\d+) leaves(\d+) depth(\d+)',False)
               for tag,j in product(('small','exchange'),range(9,16))]
        auxiliary=[r'636 exchanges, \d+ direct improvements, 873 copying comparisons including 162 threshold equalities']
    elif job=='half_firstd/run':
        tests=[(r'small visits(\d+) depth(\d+)',False)]
        tests.extend((rf'sector{j} visits(\d+) leaves(\d+) depth(\d+)',False) for j in range(12))
        auxiliary=['8 300 292 exact comparisons for small c, exchange and small y']
    elif job=='v3front/run':
        tests=[(rf'y{j} visits(\d+) leaves(\d+) depth(\d+)',False) for j in range(4,8)]
        tests.extend((rf'copy{j} visits(\d+) direct(\d+) center(\d+) depth(\d+)',False)
                     for j in range(4))
        auxiliary=['ordered pair from a biased prior, 2250 positive coefficients',
                   r'v3front 544 exchange bounds, 136 copy comparisons, 80 shared thresholds, \d+ fully informative, one obstruction']
    elif job=='seven_deep/run':
        lines=list(lines)
        for offset,mode in enumerate(('agreement copying','extension')):
            diagnostic='[PASS] 600 enclosures against integrated signal tails, 120 old-score checks, copying boundaries and two exact counterexamples'
            require(len(lines)>=3+offset and lines[offset]==diagnostic,'deep diagnostic')
            lines.pop(offset)
            pat=rf'n7 strongest second {mode}, (\d+) nodes, depth (\d+)'
            m=re.fullmatch(r'\[PASS\] '+pat,lines[offset])
            leaf=re.fullmatch(r'\[PASS\] leaves (\d+) \+ (\d+) \+ (\d+) \+ (\d+) strict, 0 discarded',lines.pop(offset+1))
            require(m and leaf and int(m[1])+1==2*sum(map(int,leaf.groups())),'deep tree '+mode)
            tests.append((pat,False))
        tests.extend((rf'middle chart {j}, (\d+) visits depth (\d+)',False) for j in (0,4,3))
        tests.append((r'large opening chart, (\d+) visits depth (\d+)',False))
    elif job=='seven_adjacent/run':
        tests=[(rf'{tag}{j} tail{s} nodes(\d+) depth(\d+) direct(\d+) swapped(\d+)',False)
               for tag in ('small opening w','three high c') for j,s in product(range(4),range(3))]
        auxiliary=[rf'residual divided by t\^{i} in \[0,{u}\] via {n} Bernstein coefficients'
                   for i,(u,n) in enumerate((('5/3',2736),('2/1',2592),('10/1',2448)))]
        auxiliary+=['600 exact two-stage moment comparisons, 35 independent rational identities',
                    r'3108 C\+\+ interval bounds checked against rational minima',
                    r'960 rational profiles, \d+ direct, \d+ swap, 960 third and \d+ fourth moment checks']
    elif job=='seven_middlez/run':
        tests=[(rf'chart{j} visits(\d+) exchange(\d+) direct(\d+) depth(\d+)',False)
               for j in range(48)]
        auxiliary=['144 exact checks of moments, opening secants and improvements over 48 charts']
    elif job=='half_firstb/run':
        tests=[(rf'first-sixth panel {j} visits (\d+) leaves (\d+) depth (\d+)',False)
               for j in range(3)]
        auxiliary=[r'699 exact comparisons, \d+ strict exchanges, \d+ with x>b, 65 copy equalities, 130 adjacent inputs']
    elif job=='cmove/run':
        tests=[(rf'third-fifth {s} (\d+) nodes (\d+) leaves depth (\d+)',False)
               for s in ('agreement','split')]
    elif job=='weak_threshold/separation':
        tests=[(r'four-vote separation, (\d+) visits, (\d+) leaves, depth (\d+)',False)]
    elif job=='v3reverse/run' or job=='v3late/run':
        reverse=job=='v3reverse/run'
        label='v3reverse sorting' if reverse else 'v3late'
        tests=[(label+r' 2\.\.15 histories (\d+) panels (\d+) cells (\d+) depth (\d+)',False)]
        if reverse:
            tests.extend((rf'v3reverse mode {j} visits (\d+) accepted (\d+) depth (\d+)',False)
                         for j in range(5))
            auxiliary=['v3reverse 181 exact gaps and secants, 4 third copies on agreement']
        else:
            auxiliary=[r'v3late 3840 conditional bounds, 160 likelihood pairs, \d+ strict on activity']
    elif job=='copyseven/run':
        tests=[(r'(\d+) \+ (\d+) \+ (\d+) \+ (\d+) scalar boxes, depth (\d+)',False)]
        auxiliary=['1080 exact copying comparisons, 432 at thresholds, and one fixed-suffix counterexample']
    elif job=='dmove/run':
        tests=[(rf'dmove {mode} (\d+) nodes (\d+) leaves depth (\d+)',False) for mode in (0,1)]
        auxiliary=['240 rational tree derivatives including 32 with e>d and 120 exact seven-voter exchanges']
    elif job=='half_middle/run':
        tests=[(r'half middle opening (\d+) boxes, depth (\d+)',False),
               (r'half middle conditional (\d+) boxes, depth (\d+), [1-9]\d* cells',False)]
        auxiliary=[r'half middle exact b below, equal, above r0 \[90, 27, 33\]']
    elif job=='seven_fifth/run':
        tests=[(rf'm{m} chart{j} (\d+) nodes depth (\d+)',False)
               for m in (3,1,-1) for j in range(4 if m==1 else 1)]
        tests.extend((rf'widened m{m} (\d+) nodes depth (\d+)',False) for m in (3,1,-1))
        tests.extend((rf'extra {j} (\d+) nodes depth (\d+)',False) for j in range(8))
        auxiliary=['exact rational bounds combining the two opening histories',
                   'strong third voter, 203 rational boxes',
                   '30 exact comparisons on b=9/20',
                   '42 exact comparisons on b=1/2 in the widened region',
                   'exact rotation obstruction, 36 rivals, all seven informative',
                   '1710 conditional rational comparisons on chart, clipping and zero-gain boundaries',
                   r'648 whole-order rational comparisons including u=z, u=\.3, P=\.7, z=\.375']
    elif job=='v3high/run':
        tests=[(r'high suffix copy visits(\d+) leaves(\d+) depth(\d+)',False)]
        tests.extend((rf'high suffix y{j} visits(\d+) leaves(\d+) depth(\d+)',False) for j in range(4,8))
        auxiliary=['ordered pair from a biased prior, 2250 positive coefficients',
                   r'v3high 378 exchange bounds, 193 copy comparisons, 95 shared thresholds, \d+ fully informative']
    elif job=='seven_lowfour/run':
        tests=[(rf'{s},{j} visits (\d+) direct (\d+) depth (\d+) cpu [0-9.e+-]+',False)
               for s,j in product(range(3),range(2))]
        auxiliary=['622 exact component comparisons']
    elif job=='seven_midlows/run':
        tests=[(rf'{s} {j} visits (\d+) insertion (\d+) depth (\d+) cpu [0-9.e+-]+',False)
               for s,j in product(range(3),range(4,16))]
        auxiliary=['1500 exact insertion and continuation comparisons',
                   '240 independent exact joint-likelihood identities',
                   '570 exact profiles and boxes, four insertion bounds per profile']
    elif job=='smallpair/run':
        tests=[(r'small-pair (\d+) nodes (\d+) leaves depth (\d+)',False)]
    elif job=='q4thirda/run':
        tests=[(rf'q4thirda {tag} visits (\d+) leaves (\d+) depth (\d+)',False)
               for tag in ('lower-band-mass','mass','trailer','tie')]
        auxiliary=[r'lower-w obstruction and 4513 exact profiles, \d+ informative, 1342 copying thresholds']
    elif job in ('v3six/run','q3down/run'):
        tests=[(r'curvature (\d+) depth(\d+)',False)]
        start=0 if job=='v3six/run' else 4
        tests.extend((rf'slab{i} visits(\d+) exchange(\d+) direct(\d+) depth(\d+)',False)
                     for i in range(start,start+4))
        auxiliary=[r'v3six 494 exchanges, 6 direct, 0 other, \d+ fully informative, one obstruction' if not start
                   else r'q3down 480 profiles, 1440 slope checks, 476 exchanges, 4 direct, 0 other, 67 switches, 401 fully informative']
    elif job=='u3thirdedge/run':
        tests=[(r'(\d+) visits (\d+) swap (\d+) middle (\d+) depth',False)]
        auxiliary=['640 independent secants and two broader exchange obstructions']
    elif job=='seven_highfour/run':
        tests=[(rf'chart{j} visits(\d+) depth(\d+) swaps(\d+) prefix(\d+) cpu[0-9.e+-]+',False)
               for j in range(27)]
        auxiliary=[r'600 moment and containment checks, 600 exchanges, 590 prefix comparisons',
                   r'1160 box containments and raw secant lower endpoints, 967 strict exchanges, 920 direct wins']
    elif job=='seven_latest/run':
        tests=[(rf'chart{j} mode{k} (\d+) visits depth(\d+)',False) for j,k in product(range(4),range(3))]
        tests.extend((rf'secant mode{k} (\d+) visits depth(\d+)',False) for k in range(3))
        auxiliary=[r'[1-9]\d* exact exchanges and [1-9]\d* conditional inequalities',
                   '480 exact terminal secants including copying knots']
    elif job=='q2early/run':
        # copy.cpp prints no side. Its main() evaluates 0 and then 1 in that order.
        require(len(lines)==18,'q2early complete run')
        lines=list(lines)
        for k in range(2):
            lines[6+k]+=f' side{k}'
        tests=[(rf'high suffix y{i} visits(\d+) leaves(\d+) depth(\d+)',False) for i in range(4,8)]
        tests+=[(rf'high suffix copy visits(\d+) leaves(\d+) depth(\d+) side{k}',False) for k in range(2)]
        tests+=[(rf'{i} {j} 0 (\d+) visits (\d+) center (\d+) direct (\d+) secant (\d+) depth',False)
                for i in range(4,8) for j in range(i,8)]
        auxiliary=['ordered pair from a biased prior, 2250 positive coefficients',
                   '278 active margins, 150 copied comparisons, 72 common thresholds, 504 promotion margins, one obstruction']
    elif job=='r4small/run':
        tests=[(rf'p{i} s{j} visits(\d+) depth(\d+)',False) for i in range(5) for j in range(2)]
        auxiliary=[r'[1-9]\d* full scans against 44 ranks, \d+ tied, [1-9]\d* in two-score region',
                   'both representatives needed, unique 2456310 beats all 720 six-lists',
                   'second-sixth exchange obstruction and 3456210 optimum']
    elif job=='q2sixlow/run':
        tests=[(rf'q2sixlow {j} {s} {k} visits (\d+) depth (\d+)',False)
               for j in range(4,7) for s in range(2) for k in range(2)]
        auxiliary=[r'[1-9]\d* likelihood boxes, [1-9]\d* gradient secants, [1-9]\d* direct wins']
    elif job=='strong_suffix/run':
        tests=[(rf'{part} (\d+) visits (\d+) leaves depth (\d+)',False) for part in ('leader','trailer','active tie')]
        auxiliary=[r'[1-9]\d* prefixes, [1-9]\d* active ties, [1-9]\d* active \+\+--, [1-9]\d* paired, [1-9]\d* copying equalities']
    elif job=='low_b_below/run':
        tests=[(rf'low b {part} (\d+) boxes depth (\d+)',False)
               for part in ('conditional gap','ratios','opening')]
        tests.append((r'low b (\d+) boxes, depth (\d+), (\d+) cells',False))
        auxiliary=['four exact counterexamples to stronger opening estimates',
                   '189 low-ratio comparisons, 3 threshold equalities, 104 informative ties']
    elif job=='q2sixhigh/run':
        tests=[(rf'suffix {j} (\d+) nodes (\d+) depth',False) for j in range(3)]
        tests+=[(rf'panel {j} visits (\d+) depth (\d+) swap (\d+) center (\d+) sort (\d+)',False)
                for j in range(32)]
        auxiliary=['1800 exact conditional comparisons','128 exact directional comparisons, 202 sorts, 208 swaps']
    elif job=='r4last/run':
        tests=[(rf'chart{j} m{k} cells(\d+) boxes(\d+) parts(\d+) depth(\d+)',False)
               for j in range(69,88) for k in ((0,) if j<83 else (1,2) if j<85 else (3,))]
        auxiliary=['700 sorting profiles, 2100 bounds, 529 inactive second ties, 140 exact full comparisons']
        cells_sum=parts_sum=0
    elif job=='weak_triple/run':
        tests=[(rf'sector{j} visits(\d+) depth(\d+) resolved(\d+)',False) for j in range(5)]
        auxiliary=[r'[1-9]\d* joint comparisons, [1-9]\d* fully informative, [1-9]\d* at half strength']
    elif job=='small_close/run':
        tests=[(r'joint tie theorem (\d+) boxes depth (\d+) slack (\d+)',False)]
        tests+=[(rf'small opening {j}, (\d+) boxes depth (\d+) slack (\d+)',False) for j in range(8)]
        auxiliary=['eight opening exclusions 6048 576 864 1152 108 72 1440 168 and 182 joint scores']
        results=[]
    elif job=='r4lastpromote/run':
        tests=[(rf'last promotion slab {i} visits (\d+) leaves (\d+) depth (\d+)',False)
               for i in range(4,16)]
        auxiliary=['600 exact promotions, 120 independent joint-likelihood checks']
    elif job=='u7x/run':
        tests=[(rf'u7x panel {i} visits (\d+) leaves (\d+) depth (\d+)',False) for i in range(1,11)]
        auxiliary=[r'u7x [1-9]\d* exact comparisons, [1-9]\d* fully informative, [1-9]\d* at half, [1-9]\d* at 8/13']
    elif job=='q2open/run':
        tests=[(rf'q2open x{i} w{j} visits (\d+) depth (\d+) swap (\d+) centered (\d+)',False)
               for i in range(4,8) for j in range(4,8)]
        auxiliary=['q2open 64 exact secant boxes, 128 gradients, 8 fourth-copy switches']
    elif job=='q2top/run':
        tests=[(rf'q2top low m{m} j{j} visits (\d+) max (\d+)',False)
               for m in (2,0) for j in range(5)]
        tests+=[(rf'q2top high m{m} visits (\d+) max (\d+)',False) for m in (2,0)]
        auxiliary=[r'q2top [1-9]\d* exact conditional differences and slopes',
                   r'q2top [1-9]\d* exact conditional exchange lower bounds']
    elif job=='s4two/run':
        require(len(lines)==3,'two reversal panels')
        lines=[lines[0],lines[1]+' panel0',lines[2]+' panel1']
        tests=[(rf'opening reversal or direct, visits (\d+) depth (\d+) swap (\d+) direct (\d+) panel{i}',False) for i in (0,1)]
        auxiliary=[r'[1-9]\d* exact secant bounds, [1-9]\d* positive bounds, [1-9]\d* direct decisions']
    elif job=='middle_close/run':
        auxiliary=['1320 third-voter copy comparisons including both thresholds',
                   '648 decreasing-pair cases, 72 second and 216 third copying equalities',
                   'scalar estimates and exact negative secant example',
                   '180 unit-second exchanges, 67 suffix sorts, 38 fifth-copy thresholds after third dissent and C confirmation',
                   r'probability and moment coefficients \[240, 240, 9504\]',
                   'unit second 22357669 leaves depth 41']
        tests=[(rf'copying case {j}, reversed={i}, cumulative (\d+) leaves, depth (\d+)',False)
               for i,first in ((0,1),(1,0)) for j in (first,3)]
        tests+=[(rf'unit subdomain {j},{k} cumulative (\d+) leaves depth (\d+)',False)
                for j in (2,1,0) for k in (0,1)]
    elif job=='pair_close/run':
        tests=[(rf'unit={j} leaves (\d+) depth (\d+)',False) for j in (0,1)]
        tests+=[(s+r' (\d+) boxes depth (\d+)',False) for s in
                ('forward curvature > 6/5','reverse curvature > 49/50',r'signed slope deficit < \.023,')]
        auxiliary=['pair-close endpoints and 256 small-opening rectangles',
                   r'pair-close [1-9]\d* exact swaps, [1-9]\d* third-vote equalities, [1-9]\d* suffix equalities, [1-9]\d* small openings, [1-9]\d* sorted suffixes']
    elif job=='unit_close/run':
        tests=[(rf'sixth ag={j} boxes=(\d+) depth=(\d+)',False) for j in (0,1)]
        tests+=[(rf'unit fifth, part={j} boxes=(\d+) depth=(\d+)',False) for j in range(6)]
        auxiliary=[r'[1-9]\d* conditional sixth comparisons, [1-9]\d* joint fifth comparisons, two unrestricted counterexamples']
    elif job in ('u7xy/run','u7xy/run:high'):
        tests=[(rf'mode{j} visits (\d+) centered (\d+) direct (\d+) depth (\d+)',False) for j in range(12)]
        auxiliary=[r'[1-9]\d* boxes, [1-9]\d* secants, [1-9]\d* direct and [1-9]\d* center tests']
    elif job in ('u7yx/run','u7yx/run:high','u7yx/run:both'):
        tests=[(rf'mode {j} visits (\d+) swaps (\d+) center (\d+) direct (\d+) depth (\d+)',False)
                for j in range(12)]
        auxiliary=[r'[1-9]\d* boxes, [1-9]\d* secants, [1-9]\d* swaps, [1-9]\d* direct and [1-9]\d* center tests']
    elif job in ('u3weak/run','u3weak/run:high'):
        tests=[(rf'mode={i} slab={j} visits=(\d+) direct=(\d+) center=(\d+) face=(\d+) depth=(\d+)',False)
               for i in range(12) for j in range(4,8)]
        direct,six=(460,0) if job.endswith(':high') else (459,460)
        auxiliary=[f'480 exact comparisons, 1440 directional secants, {direct} direct, '
                   f'{six} six-vote centered, 480 seven-vote centered']
    elif job=='q2third/run':
        tests=[(rf'q2third low m{i} w{j} visits (\d+) depth (\d+) centered (\d+)',False)
               for i in (0,1) for j in (4,5,6)]
        tests+=[(rf'q2third high j{j} visits (\d+) depth (\d+) rotate (\d+) centered (\d+)',False)
                for j in range(4)]
        auxiliary=['q2third 108 centered wins, 36 integrated bounds, 6 zero terminal pairs']
    elif job=='q2swap/run':
        tests=[(rf'{i} (\d+) depth(\d+)',False) for i in range(8,16)]
        auxiliary=['320 exact exchanges and normalized lower bounds']
    elif job=='s4third/run':
        tests=[(rf'{part} visits (\d+) leaves (\d+) depth (\d+)',False)
               for part in ('descending curvature','descending','bca curvature','bca')]
        auxiliary=['exact strongest-third checks b<r0 15, b=r0 6, b>r0 69']
    elif job=='s4swap/run':
        tests=[(r'low 108 visits(\d+) depth(\d+)',False)]
        tests+=[(rf'second-fourth panel{j} suffix{i} visits(\d+) depth(\d+)',False)
                for j in range(27,32) for i in (0,1)]
        auxiliary=[r'600 paired likelihood checks including [1-9]\d* secant bounds',
                   'second-fourth swap failure below 27/32 with strict fourth-place improvement']
    elif job=='suffix_close/run':
        tests=[(rf'{size} sixth ability (\d+) boxes depth (\d+)',False) for size in ('large','small')]
        tests+=[(rf'suffix check {i} leaves (\d+) depth (\d+)',False) for i in range(4)]
        auxiliary=['2661 six-suffix comparisons, 2162 strict exclusions, 837 threshold equalities, '
                   '942 state scores, 24 low active ties, 8 terminal copies']
    elif job=='t4cba/run':
        tests=[(rf'cba slab {j} visits (\d+) leaves (\d+) depth (\d+)',False) for j in range(26,32)]
        auxiliary=['descending swap, 106 rational bounds, 3 fifth-ballot threshold equalities']
    elif job=='t4bca/run':
        tests=[(rf'bca {j} visits (\d+) accepted (\d+) depth (\d+)',False) for j in range(26,32)]
        auxiliary=['360 exact swaps, 720 independent likelihood checks and 360 secant bounds',
                   'reversed comparison outside x<c']
    elif job=='q1third/run':
        tests=[(rf'q1third x{i} w{j} visits (\d+) depth (\d+) accepted (\d+)',False)
               for i in range(4) for j in range(4,8)]
        auxiliary=['q1third 60 orders, 16 copying thresholds, 168 directional slopes, 36 swaps']
    elif job=='q1fifth/run':
        tests=[(rf'suffix {i} (\d+) nodes (\d+) depth',False) for i in range(3)]
        tests+=[(rf'w{j} mode{i} visits (\d+) depth (\d+)',False) for i in (0,1) for j in range(4,7)]
        tests+=[(rf'{j} visits (\d+) depth (\d+)',False) for j in range(8,16)]
        auxiliary=['98 likelihood boxes, 136 gradient secants, 98 direct wins',
                   '96 exact upper profiles, 60 suffix and 63 middle exchanges']
    elif job=='first_d_close/run':
        tests=[(rf'first-sixth part {k} ?, (\d+) boxes depth (\d+)',False)
               for k in ('0','1','2','3','4a','4b','4c','4d','5','6')]
        auxiliary=[r'396 rational exchanges, \d+ extra active, \d+ exact thresholds, \d+ near equal, H″ limit −9/256']
    elif job=='second_d_close/run':
        tests=[(r'second-d-close (\d+) nodes (\d+) leaves depth (\d+)',False)]
        auxiliary=[r'second-d-close [1-9]\d* exact swaps and four-order probes, [1-9]\d* dual derivatives, '
                   r'\d+ active after C confirmation, \d+ small fifth voters, \d+ with e>d']
    elif job=='q1down/run':
        # Reversed x>y with x>2/3 and w>=7/8 is excluded before the visit counter.
        tests=[(rf'x{i} w{j} visits (\d+) depth (\d+) swap (\d+) centered (\d+)',i>=6 and j==7)
               for i in range(4,8) for j in range(4,8)]
        auxiliary=['q2open 128 exact secant boxes, 256 gradients, 8 fourth-copy switches']
    elif job=='t4weak/run':
        tests=[(rf'sixth promotion panel {j} visits (\d+) direct (\d+) depth (\d+) centered (\d+)',False)
               for j in range(4)]
        auxiliary=['576 secants, 534 positive, 532 direct, 285 centered and exact swap obstruction']
    elif job=='late_high/run':
        tests=[(rf'late high direct {i} visits (\d+) leaves (\d+) depth (\d+)',False) for i in (0,1)]
        tests+=[(rf'slab {i} visits (\d+) leaves (\d+) depth (\d+)',False) for i in range(16)]
        auxiliary=[r'360 profiles, 1440 continuations, [1-9]\d* strict tests']
    elif job=='third_high5/run':
        tests=[(rf'low {i} visits (\d+) direct (\d+) alternative (\d+) depth (\d+)',False) for i in (0,1)]
        tests+=[(rf'high {i} visits (\d+) leaves (\d+) depth (\d+)',False) for i in range(4)]
        auxiliary=[r'third-high5 exact checks, direct [1-9]\d*, alternative [1-9]\d*, conditional 576']
    elif job=='sixthird/run':
        tests=[(rf'third-fifth branch {i}, (\d+) leaves, depth (\d+)',False) for i in (-1,1,0)]
        auxiliary=['unsorted third-fifth reversal and strict loss to 345621',
                   '1024 exact third-fifth exchanges, both final ranks and both opening directions']
    elif job=='sixsecond/run':
        tests=[(r'second-fifth exchange, (\d+) leaves, depth (\d+)',False)]
        auxiliary=['512 exact second-fifth exchanges, including small and clustered abilities']
    elif job=='sixend/run':
        tests=[(r'sixth gain derivative cost below \.227d on (\d+) boxes, depth (\d+)',False)]
        auxiliary=['fifth-gain curvature, sixth-gain derivative and low-ability endpoints',
                   '84 rational first-sixth comparisons, including C=2, small scale and equality at y=1/2']
    elif job=='q1four/run':
        tests=[(rf'm{i} y{j} visits (\d+) center (\d+) swaps (\d+) first-last (\d+) depth (\d+)',False)
               for i in (0,1) for j in range(4,8)]
        auxiliary=[r'ordered pair from a biased prior, [1-9]\d* positive coefficients',
                   r'238 rational values and slopes, 81 first–last comparisons, 115 middle bounds \(30 thresholds\), one obstruction']
    elif job=='q1open/run':
        tests=[(rf'q1open m{i} j{j} visits (\d+) max (\d+) center (\d+) reversal (\d+)',False)
               for i in (0,1) for j in range(4,8)]
        auxiliary=['q1open 280 exact likelihood differences, gradient secants and opening lower bounds']
    elif job=='t4zc/run':
        tests=[(rf'y={j} z={k} visits (\d+) direct (\d+) centered (\d+) promotion (\d+) depth (\d+)',False)
               for j in range(1,4) for k in range(4,8)]
        auxiliary=['936 exact directional secants, 312 promotion bounds, 624 terminal corrections, 312 winning boxes']
    elif job=='first_b_close/run':
        tests=[(r'close bca (\d+) boxes depth (\d+)',False)]
        tests+=[(rf'close high {i},{j} cumulative (\d+) boxes depth (\d+)',False)
                for i in (1,0) for j in range(4,-1,-1)]
        auxiliary=['first-b-close 220 exact exchanges, 12 fifth-vote threshold equalities, 40 high-ratio endpoints']
    elif job=='low_b_close/run':
        tests=[(rf'B{i} r{j} (\d+) boxes depth (\d+)',False)
               for i,j in ((0,850),(800,850),(830,790),(830,760))]
        tests+=[(rf'low-b-close tied lower B {k}/100 cumulative (\d+) boxes, depth (\d+), (\d+) cells',False)
                for k in (83,80,45)]
        auxiliary=['low-b-close 327 exact comparisons, 9 threshold equalities, 240 informative ties']
    elif job=='first_d_below/run':
        tests=[(rf'{s} (\d+) boxes depth (\d+)',False) for s in
               ('fifth contribution curvature','first-sixth')]
        auxiliary=['627 exact comparisons, 392 e>x, 158 d>y, 159 near equality, 9 copying equalities',
                   'limiting cost 1214063981/4294967296 > 9/32, tangent slope 355/4096']
    elif job=='first_b_below/run':
        tests=[(rf'first-sixth {s} (\d+) boxes depth (\d+)',False) for s in ('bca','high')]
        auxiliary=['first-b-below 220 exact exchanges, 12 fifth-vote threshold equalities, 36 high-ratio endpoints']
    elif job=='second_d_below/run':
        tests=[(r'second-d-below (\d+) nodes (\d+) leaves depth (\d+)',False)]
        auxiliary=['second-d-below 241 exact swaps, 241 derivatives, 37 with e>d, 11 active after C confirmation',
                   'five strict 5040-order scans, four necessary winners at C=7/4, two failed second-fifth exchanges']
    elif job=='q2late/run':
        tests=[(r'q2late sorting 2\.\.15 histories (\d+) panels (\d+) cells (\d+) depth (\d+)',False)]
        tests+=[(rf'q2late center s{k} j{j} visits (\d+) accepted (\d+) depth (\d+)',False)
                for k in range(2) for j in range(8,16)]
        auxiliary=[r'3840 suffix bounds, 144 sorting checks \(118 active\), 192 direct values and slopes \(61 copies on agreement\), one obstruction']
    elif job=='eight7middle/run':
        tests=[(rf'supplemental {k} visits (\d+) leaves (\d+) depth (\d+)',False) for k in ('trailer','tie')]
        tests+=[(rf'joint slab {i} visits (\d+) leaves (\d+) depth (\d+)',False) for i in range(14)]
        auxiliary=['joint 360, b<J 174, b=J 77, b>J 109, negative ties 267, physical b>1/2 98, 72 dual exact profiles']
    elif job=='first_d/run':
        tests=[(rf'{s} (\d+) boxes depth (\d+)',False) for s in
               ('fifth contribution curvature','first-sixth')]
    elif job=='q4thirddirect/run':
        tests=[(rf'third direct chart {j} visits (\d+) leaves (\d+) depth (\d+)',False)
               for j in range(3)]
        auxiliary=[r'likelihood intervals 500, direct comparisons 114']
    elif job=='first_b/run':
        # The low and high binaries each run the same curvature test.
        require(len(lines)==6 and lines[2]==lines[4] and
                re.fullmatch(r'\[PASS\] fifth contribution curvature 518 boxes depth 17',lines[2]),
                'first_b curvature labels')
        lines=list(lines)
        for k in (2,4):
            lines[k]+=f' source{k}'
        tests=[(rf'fifth contribution curvature (\d+) boxes depth (\d+) source{k}',False) for k in (2,4)]
        tests+=[(r'first-sixth \(b,c,a\) (\d+) boxes depth (\d+)',False),
                (r'first-sixth \(b/c >= \.85, x>b\) (\d+) boxes depth (\d+)',False)]
        auxiliary=[r'166 exact first-sixth comparisons, including 37 with x<a, and two exact obstructions',
                   r'135 exact comparisons, 56 at b/c=\.85, 2 tie crossings and one exact obstruction at b/c>\.8']
    elif job in ('q4suffix/run','q4credit/tie','t4leader/run','q4credit/joint'):
        label,parts={'q4suffix/run':('q4suffix',('trailer','tie')),
                     'q4credit/tie':('q4suffix',('trailer','tie')),
                     't4leader/run':('leader',('copy','active')),
                     'q4credit/joint':('joint',range(14))}[job]
        tests=[(rf'{label} {part} visits (\d+) leaves (\d+) depth (\d+)',False) for part in parts]
        if job=='q4suffix/run':
            auxiliary=['q4suffix 2128 exact profiles, 1177 informative, 322 copying thresholds']
        if job=='q4credit/joint':
            auxiliary=[r'180 exact path tests, [1-9]\d* negative J terms, [1-9]\d* high-prefix extensions']
    elif job=='seven_nofifth/run':
        tests=[(rf'{part}{i} {mark}(\d+) depth(\d+)',False)
               for part,n,mark in [('direct ',8,'visits'),('i',6,'nodes'),('region',3,'count'),
                                   ('effects',6,'visits'),('combine',6,'visits')]
               for i in range(n)]
        auxiliary=['Two all-informative obstructions, best third and fourth exchanges and rank rescue',
                   'exact projection and endpoint checks 5992 copy bins 9692 active bins',
                   '150 score enclosures via gains and joint likelihoods, 146 easy acceptances',
                   '1080 conditional bounds, 540 agreement comparisons, 538 strict full-order exchanges',
                   'exact paired-path secants on 222 histories',
                   '108 boundary comparisons via gains and joint likelihoods',
                   'four exact, fully informative obstructions below the opening cutoff']
    elif job=='q4opener/run':
        tests=[(rf'{s}/{i}/{j} visits (\d+) swaps (\d+) direct (\d+) depth (\d+)',False)
               for s in range(3) for i in range(4,8) for j in range(4,8)]
        auxiliary=['576 exact secants, 572 strict swaps, 576 direct wins']
    elif job=='seven_halffifth/run':
        tests=[(rf'chart{i} margin{m} calls(\d+) depth(\d+)',False)
               for i in range(5) for m in (0,2)]
        auxiliary=['315 exact second-moment checks',
                   '264 strict exact rotation comparisons by gains and joint probabilities',
                   'exact obstruction to the unrestricted rotation, all voters informative']
    elif job=='second_d/run':
        tests=[(r'second-d (\d+) nodes (\d+) leaves depth (\d+)',False)]
        auxiliary=['scalar endpoints, 180 exact order comparisons, 94 tree derivatives including 24 with e>d']
    elif job=='seven_thirdlow/run':
        from third_low_receipt import match as complete_partition
        return complete_partition(lines)
    elif job=='middle_below/run':
        tests=[(rf'copying case {j}, reversed={i}, cumulative (\d+) leaves, depth (\d+)',False)
               for i,first in ((0,1),(1,0)) for j in (first,3)]
        tests.extend((rf'{tag} (\d+) leaves depth (\d+)',False) for tag in ('active','unit second'))
        auxiliary=[r'probability and moment coefficients \[240, 240, 9504\]',
                   '1320 third-voter copy comparisons including both thresholds',
                   '252 active comparisons, 102 suffix sorts, 69 copy equalities and 85 active fifth votes after confirmation',
                   '180 unit-second exchanges, 75 suffix sorts, 30 fifth-copy thresholds after third dissent and C confirmation']
    elif job=='unit_below/run':
        tests=[(rf'{tag} ag={i} boxes=(\d+) depth=(\d+)',False)
               for tag in ('fifth','sixth') for i in (0,1)]
        auxiliary=[r'720 conditional comparisons, [1-9]\d* exact fifth-vote thresholds, two failed intermediate bounds reproduced',
                   r'[1-9]\d* full scans with both strongest in the opening, 360 rivals each']
    elif job=='q4yz/run':
        tests=[(rf'{k} visits (\d+) accepted (\d+) depth (\d+)',False) for k in ('active','copy')]
        auxiliary=['ordered pair from a biased prior, 2250 positive coefficients',
                   '432 exact secants, 135 exact copying comparisons and bounds']
    elif job=='q4zd/run':
        tests=[(rf'sector{k} visits(\d+) covered(\d+) depth(\d+)',False) for k in range(2)]
        auxiliary=[r'[1-9]\d* conditional secants, [1-9]\d* fifth and [1-9]\d* sixth threshold cases']
    elif job=='q2middle/run':
        tests=[(rf'q2 y{j} visits (\d+) swap (\d+) center (\d+) depth (\d+)',False) for j in range(4,8)]
        auxiliary=['ordered pair from a biased prior, 2250 positive coefficients',
                   'q2middle 280 boxes, 1120 secants, 416 active reversals, 280 centered, 144 copies, 87 truncated']
    elif job=='q2promote/run':
        tests=[(rf'm{m} i{i} j{j} (\d+) visits (\d+) center (\d+) direct (\d+) depth',False)
               for m in range(4) for i in range(4) for j in range(4,8)]
        tests.extend((rf'i{i} j{j} (\d+) visits (\d+) center (\d+) swaps (\d+) depth',False)
                     for i in (2,3) for j in range(4,8))
        auxiliary=[r'[1-9]\d* rational profiles and slopes, [1-9]\d* terminal and exchange bounds, one obstruction']
    elif job=='q2down/run':
        tests=[(rf'down {i} {j} visits (\d+) exchange (\d+) center (\d+) direct (\d+) depth (\d+)',False)
               for i in range(8) for j in range(2)]
        auxiliary=[r'q2down [1-9]\d* exact secants and [1-9]\d* direct wins']
    elif job in ('suffix_below/run','suffix_ordered/run'):
        tests=[(rf'{s} (\d+) nodes (\d+) leaves depth (\d+)',False) for s in ('trailer','tied')]
        auxiliary=([r'[1-9]\d* profiles, [1-9]\d* informative acb, [1-9]\d* active \+\+--, [1-9]\d* \+\+-- equalities, [1-9]\d* active \+--\+, [1-9]\d* direct likelihood scores']
                   if job=='suffix_below/run' else
                   [r'[1-9]\d* orders, [1-9]\d* informative acb, [1-9]\d* exact copying thresholds, [1-9]\d* independent scores'])
    elif job=='r4middle/run':
        auxiliary=[r'[1-9]\d* exact secants including [1-9]\d* with a>y, [1-9]\d* with x>y and [1-9]\d* with x=2y, [1-9]\d* sorting checks at the tie threshold']
        tests=[(rf'panel {i} visits (\d+) accepted (\d+) depth (\d+)',False) for i in range(32)]
    elif job=='r4first/run':
        auxiliary=['unique 2456310, descending exchanges 1934 strict sorts 260 copy thresholds 214 other exchanges 412']
        tests=[(rf'{key} visits (\d+) leaves (\d+) depth (\d+)',False) for key in ('curvature','descending')]
        tests+= [(r'distance visits(\d+) leaves(\d+) depth(\d+)',False),
                 (r'sorting visits (\d+) leaves (\d+) depth (\d+) cells 8309807',False)]
        tests.extend((rf'other slab {k} visits (\d+) leaves (\d+) depth (\d+)',False) for k in range(4,16))
    elif job=='r4third/run':
        tests=[(rf'exchange extension {i} visits (\d+) depth (\d+)',False) for i in range(3)]
        tests.extend((rf'low successor {i} visits (\d+) leaves (\d+) depth (\d+)',False) for i in (0,1))
        auxiliary=['three strict, fully informative exchange obstructions','exact extension comparisons 300',
                   r'score and bound checks [1-9]\d*, including [1-9]\d* with x>c']
    elif job=='q2low/run':
        tests=[(rf'q2low {j} {m} visits (\d+) depth (\d+)',False)
               for j in range(8,13) for m in (0,1)]
        auxiliary=['240 likelihood boxes, 1440 component checks, 240 strict boxes']
    elif job=='q2weak/run':
        tests=[(rf'weak opener lead{m} visits(\d+) leaves(\d+) depth(\d+)',False) for m in (0,2)]
        auxiliary=['ordered pair from a biased prior, 2250 positive coefficients',
                   'extended q2 pair region, 2250 positive coefficients',
                   'q2 upper, 480 conditional secants, 130 copying thresholds, 264 increasing pairs']
    elif job=='third_pair/run':
        tests=[(rf'lead {m} visits (\d+) depth (\d+)',False) for m in (0,2)]
        tests.append((r'strongest third, weak opening visits (\d+) depth (\d+) resolved (\d+)',False))
        auxiliary=['54 complete scans, 9720 excluded words, 54 exact joint comparisons']
    elif job=='q4third/run':
        tests=[(rf'exchange case {k} lead {m} visits (\d+) depth (\d+)',False)
               for k in (0,1) for m in (0,2)]
        tests.extend((rf'direct case {k} visits (\d+) depth (\d+)',False) for k in (0,1))
        auxiliary=['third-place scans 54, excluded words 11376']
    elif job=='q4thirdinc/run':
        tests=[(rf'decreasing opening exchange lead {m} visits (\d+) depth (\d+)',False) for m in (0,2)]
        tests.extend((rf'decreasing opening direct case {k} visits (\d+) depth (\d+)',False) for k in (0,1))
        auxiliary=['decreasing opening scans 54, excluded 2592, exact swaps 144']
    elif job=='high_second/run':
        tests=[(rf'agreement {k} visits (\d+) depth (\d+)',False) for k in (0,1)]
        tests.extend((rf'direct {k} visits (\d+) leaves (\d+) depth (\d+)',False) for k in range(4))
        auxiliary=[r'[1-9]\d* scans, \d+ tied, [1-9]\d* dominated orders, [1-9]\d* exchanges, 2 reversal obstructions']
    elif job=='open_pair/run':
        tests=[(p+r' (\d+) boxes depth (\d+)',False) for p in
               ('forward curvature > 33/25','reverse curvature > 1','z=1 net gap','Y=1 net gap')]
        auxiliary=['640 rational opening comparisons, 208 adverse secants, three exact obstructions',
                   'agreement scalar bounds, 400 rational Jensen tests, 260 above the suffix cutoff',
                   '400 exact opening comparisons, 81 equality tests, 241 tail sorts']
    elif job=='low_b/run':
        tests=[(rf'low b part {k}, (\d+) boxes depth (\d+)',False) for k in range(3)]
    elif job=='t4y/run':
        tests=[(rf'strong second, sector {k} visits (\d+) leaves (\d+) depth (\d+)',False)
               for k in (1,3)]
        auxiliary=[r'360 direct six-vote prefix comparisons at live \+\+--']
    elif job=='q4y/run':
        tests=[(rf'sector{k} nodes(\d+) leaves(\d+) depth(\d+)',False) for k in range(4)]
        auxiliary=['1043 joint comparisons of opening and both tails, 871 thresholds']
    elif job=='q2last/run':
        tests=[(rf'q2last {j} visits (\d+) depth (\d+)',False) for j in range(8,16)]
        auxiliary=[f'q2last band {j} likelihood boxes 126' for j in range(2)]
    elif job=='seven_twohigh/run':
        tests=[(r'visits(\d+) depth(\d+) resolved(\d+) cpu[0-9]+\.[0-9]',False)]
        tests.extend((rf'third exchange {i} visits(\d+) depth(\d+) cpu[0-9]+\.[0-9]',False)
                     for i in range(3))
        tests.extend((rf'sector{i} part{p} visits(\d+) depth(\d+) resolved(\d+)',False)
                     for i in range(10) for p in range(8 if i in (5,9) else 1))
        auxiliary=['7 moment, secant and derivative identities',
                   '864 conditional sign and secant checks','27 direct comparisons using likelihoods',
                   r'27 complete scans, (?:[1-9]|1\d|2[0-6]) tied profiles, two selectors and joint likelihoods']
    elif job=='q3up/run':
        for k in (2,3):
            for i in range(k+1):
                for j in range(4,8):
                    swaps=r' (\d+) swaps' if i>=2 else ''
                    tests.append((rf'{i} {j} {k} (\d+) visits (\d+) center (\d+) direct (\d+) secant'
                                  +swaps+r' (\d+) depth',False))
        auxiliary=['q3up 320 rational profiles, 151 weakest openers, 960 third-fifth bounds, '
                   '164 first-sixth bounds and one reversal obstruction']
    elif job=='v3quarter/run':
        tests=[(rf'weak {i} {j} (\d+) visits (\d+) center (\d+) direct (\d+) secant (\d+) depth',False)
               for i in range(2) for j in (4,7,6,5)]
        auxiliary=['192 mode 1 examples, 87 weakest openers, 576 exact secants']
    elif job=='v3promote/run':
        tests=[(rf'{i} {j} 0 (\d+) visits (\d+) center (\d+) direct (\d+) secant (\d+) depth',False)
               for i in range(4) for j in (4,7,6,5)]
        auxiliary=['v3promote 248 likelihood comparisons, 744 secant tests']
    elif job=='q4xy/run':
        tests=[(rf'{s}/{i}/{j} visits (\d+) accepted (\d+) depth (\d+)',False)
               for s in range(2) for i in range(4,8) for j in range(1,4)]
        auxiliary=['384 exact comparisons and paired bounds']
    elif job=='second_c/run':
        tests=[(r'second-fifth seven-vote exchange, (\d+) \+ (\d+) leaves, depth (\d+)',False)]
        auxiliary=[r"180 exact second-fifth comparisons \{'regular': 128, 'd=x': 16, 'fifth': 12, 'sixth': 12, 'seventh': 12\}"]
    else:
        return None
    unmatched=list(lines)
    def consume(pat):
        matches=[m for line in unmatched if (m:=re.fullmatch(r'\[PASS\] '+pat,line))]
        require(len(matches)==1,'missing or repeated '+pat)
        unmatched.remove(matches[0].group(0))
        return matches[0].groups()
    for pat in auxiliary:
        consume(pat)
    if job=='eight7middle/run':
        expected=tuple(map(int,consume(r'joint total visits (\d+) leaves (\d+) depth (\d+)')))
        components=[]
    total=depth=empty=0
    if job.startswith('u3weak/run'):
        total=int(consume(r'common derivative comparison (\d+) visits')[0])
        require(0<total<=(500000 if job.endswith(':high') else 400000),'tube traversal')
    cumulative={}
    for pat,skip in tests:
        values=list(map(int,consume(pat)))
        if job=='r4last/run':
            cells,visits,bands,d=values
            roots=8 if ' m0 ' in pat else 2 if ' m3 ' in pat else 4
            require(0<cells<=120000000 and visits>0 and 0<=d<=6 and roots<=bands<=roots*4**d
                    and (bands-roots)%3==0 and (4*bands-roots)//3<=100000,'quadtree '+pat)
            cells_sum+=cells
            parts_sum+=bands
            total+=visits
            depth=max(depth,d)
            continue
        elif job=='small_close/run':
            visits,d,slack=values
            require(slack>0,'nonpositive small opening slack')
            results.append(tuple(values))
            closed=[]
        elif job=='low_b_below/run' and 'cells' in pat:
            visits,d,cells=values
            require(cells==8670040,'low-b range table')
            closed=[]
        elif job in ('copyseven/run','second_c/run'):
            require(min(values)>0,'scalar sector')
            visits,d,closed=sum(values[:-1]),values[-1],[]
        elif 'histories' in pat:
            histories,panels,visits,d=values
            if job=='q2late/run':
                require(histories<=14*2000000 and 14<=panels<=14*16*341 and d<=43,'q2late history guard')
            require(histories>0 and panels>=14 and visits>=panels,'history tables')
            closed=[]
        elif ('leaves' in pat or job in ('r4middle/run','q4yz/run','q4zd/run','q2middle/run','q2promote/run','q2down/run','q2early/run')
              or job.startswith(('u7xy/run','u7yx/run','u3weak/run'))
              or job in ('t4bca/run','t4zc/run','q1four/run','third_high5/run')
              or pat.startswith(('copy','v3reverse mode'))
              or job in ('q4xy/run','v3promote/run','v3quarter/run','q4opener/run','q3up/run','q2late/run')
              or job in ('seven_middlez/run','seven_lowfour/run','seven_midlows/run','u3thirdedge/run') or
              (job in ('v3six/run','q3down/run') and pat.startswith('slab'))):
            visits,*closed,d=values
        elif job=='t4weak/run':
            visits,wins,d,center=values
            closed=[wins,center]
            if pat.startswith(('sixth promotion panel 2','sixth promotion panel 3')):
                require(center==0,'second without centered branch')
        else:
            visits,d,*closed=values
        if job in ('thirdlast/run','midseven/run','smallpair/run','second_d/run','q2weak/run') or (
                job=='third_pair/run' and pat.startswith('strongest')):
            require(visits+1==2*closed[0],'binary tree '+pat)
        guards={'v3quarter/run':(50000000,63),'seven_halffifth/run':(2000000,65),
                'second_d/run':(20000000,120),'q4opener/run':(15000000,67),
                'q4xy/run':(6000000,67),'second_c/run':(240000000,110),'v3promote/run':(50000000,63),
                'first_d/run':(6000000,115),'q4thirddirect/run':(100000000,70),
                'u3thirdedge/run':(2000000,45),'q3down/run':(20000000,68 if 'curvature' in pat else 72),
                'seven_highfour/run':(140000000,65),'seven_latest/run':(350000000,64),
                'seven_lowfour/run':(350000000,75),'seven_midlows/run':(350000000,75),
                'smallpair/run':(6000000,100),'v3six/run':(20000000,68 if 'curvature' in pat else 72),
                'q4thirda/run':(280000000,74) if 'mass' in pat else (960000000,65),
                'v3high/run':(5000000 if 'copy' in pat else 20000000,60),
                'dmove/run':(20000000,120),'seven_fifth/run':(3500000,68),
                'half_middle/run':(9000000,60) if 'opening' in pat else (300000,21),
                'cmove/run':(120000000,105),'half_firstb/run':(100000000,60),
                'seven_adjacent/run':(600000000,73),'seven_middlez/run':(150000000,68),
                'thirdlast/run':(4000000,80),'midseven/run':(15000000,110),
                'u7bca/run':(40000000,54),'seven_first/run':(600000000,72),
                'seven_highz/run':(200000000,89),'suffix_half/run':(90000000,65),
                'seven_deep/run':(2400000000,90) if pat.startswith('n7') else (140000000,76),
                'v3front/run':(5000000 if pat.startswith('copy') else 20000000,60),
                'half_firstd/run':(25000000,65) if pat.startswith('small') else (28000000,84),
                'half_second/run':(100000,58) if pat.startswith('small') else (6000000,64),
                'q3mid/run':(40000000,56) if closed else (6000000,50)}
        guards.update({'low_b/run':(5000000,68),'t4y/run':(65000000,65),'q4y/run':(77000000,65)})
        if job=='q2last/run':
            guards[job]=(9500000 if pat.startswith(('q2last 14 ','q2last 15 ')) else 35000000,65)
        if job=='seven_twohigh/run':
            guards[job]=(180000000 if pat.startswith('sector') else 40000000,
                         70 if pat.startswith('third') else 56)
        if job=='q3up/run':
            guards[job]=(20000000,59) if 'swaps' in pat else (50000000,63)
        guards.update({'q2low/run':(35000000,65),'q2weak/run':(30000000,64),
                       'third_pair/run':(160000000 if pat.startswith('strongest') else 40000000,70),
                       'q4third/run':(50000000 if pat.startswith('direct') else 40000000,70),
                       'q4thirdinc/run':(30000000,65) if 'direct' in pat else (40000000,70),
                       'high_second/run':(350000000,65) if pat.startswith('direct') else (40000000,70)})
        if job=='q2third/run':
            guards[job]=(6000000 if 'low' in pat else 2500000,58)
        if job=='q2swap/run':
            guards[job]=(14000000,54)
        if job=='s4third/run':
            guards[job]=(30000000*(1 if 'curvature' in pat else (31 if 'descending' in pat else 30)),72)
        if job=='s4swap/run':
            guards[job]=(60000000 if pat.startswith('low') else 12000000,62)
        if job=='suffix_close/run':
            guards[job]=(500057,56) if 'ability' in pat else (700000100,64)
            if pat.startswith('small'):
                require((visits,d)==(1,0),'root-only small sixth')
                total+=1
                continue
        if job in ('t4cba/run','t4bca/run','q1third/run'):
            guards[job]=(12000000,58) if job=='q1third/run' else (50000000,62)
            require(0<2*closed[0]<=visits+1,'clipped tree '+pat)
        if job=='q1fifth/run':
            guards[job]=(6000052,51) if pat.startswith('suffix') else (14000000,62 if pat.startswith('w') else 60)
        if job=='first_d_close/run':
            guards[job]=(25000105,104)
        if job=='second_d_close/run':
            guards[job]=(8000121,120)
            require(0<2*closed[0]<=visits+1,'clipped second exchange')
        if job=='t4weak/run':
            guards[job]=(160000000,96)
        if job=='q1down/run':
            guards[job]=(20000000,55)
        if job=='late_high/run':
            if pat.startswith('late'):
                require((visits,d)==[(24226321,45),(1866255,29)][int(pat.split()[3])],'direct products')
                guards[job]=(350000000,65)
            else:
                guards[job]=(50000000,63)
            require(0<2*sum(closed)<=visits+1,'late tree')
        if job=='third_high5/run':
            part,idx=pat.split()[:2]
            target={'low':[20381473,20660253],'high':[16333811,1400177,2670631,3326265]}
            require(visits==target[part][int(idx)] and 0<2*sum(closed)<=visits+1,'third products')
            if part=='low':
                require(d==[38,35][int(idx)],'low depth')
                guards[job]=(110000000,64)
            else:
                require(2*sum(closed)==visits+1,'full high tree')
                guards[job]=(100000000,63)
        if job=='sixthird/run':
            require(visits=={'-1':822231,'1':28159,'0':317808}[pat.split()[2][:-1]],'sixth prefix leaves')
            require(2*visits-1<=80000091 and d<=90,'sixth prefix tree')
        if job=='sixsecond/run':require((visits,d)==(4325774,43),'second-fifth leaves')
        if job=='sixend/run':require((visits,d)==(292286,44),'sixth gain boxes')
        if job=='q1four/run':
            guards[job]=(8000000,54)
            if pat.startswith('m0 '):require(closed[-1]==0,'mode 0 first-last')
        if job=='q1open/run':
            guards[job]=(20000000,58)
        if job=='t4zc/run':
            guards[job]=(120000000,59)
            require(0<2*sum(closed)<=visits+1,'promotion tree '+pat)
        if job in ('first_b_close/run','low_b_close/run'):
            if 'cumulative' in pat:
                before,prev,parts=cumulative.get('closeB',(0,0,0))
                require(d>=prev and visits>=before,'B cumulative ordering')
                if closed:
                    require(len(closed)==1 and closed[0]>parts,'B cumulative cells')
                    parts=closed.pop()
                guards[job]=(650000125,115) if job.startswith('first') else (300027,24)
                require(visits<=guards[job][0],'B cumulative guard')
                cumulative['closeB']=(visits,d,parts)
                visits-=before
                if visits==0:
                    require(prev==d and job.startswith('first'),'empty cumulative B')
                    empty+=1
                    continue
            else:
                guards[job]=(400000116,115) if job.startswith('first') else (5000076,75)
        if job=='middle_close/run':
            key='unit' if pat.startswith('unit') else pat.split('reversed=')[1][0]
            before,prev=cumulative.get(key,(0,0))
            require(before<visits and prev<=d,'close cumulative tree')
            cumulative[key]=(visits,d)
            visits-=before
            guards[job]=(140000000,100) if key=='unit' else (30000000,110)
        if job=='pair_close/run':
            guards[job]=(120000000,97) if pat.startswith('unit=') else (500100,89)
        if job=='unit_close/run':
            guards[job]=(60000000,75) if pat.startswith('sixth') else (30000000,78)
        if job.startswith(('u7xy/run','u7yx/run','u3weak/run')):
            guards[job]={'u7xy':(50000000,74),'u7yx':(30000000,67),'u3weak':(4000000,65)}[job.split('/')[0]]
        if job=='middle_below/run':
            if 'cumulative' in pat:
                orientation=pat.split('reversed=')[1][0]
                last,prev=cumulative.get(orientation,(0,0))
                require(visits>last and d>=prev,'non-increasing cumulative count')
                cumulative[orientation]=(visits,d)
                visits-=last
                guards[job]=(30000001,110)
            else:
                guards[job]=(20000001,100)
        guards.update({'q4yz/run':(3000000,64),'q4zd/run':(25000000,64),
                       'unit_below/run':(12000001 if pat.startswith('fifth') else 60000001,95)})
        guards.update({'q2middle/run':(25000000,56),'q2down/run':(12000000,59),
                       'q2promote/run':(6000000,55) if pat.startswith('m') else (4000000,54),
                       'suffix_below/run':(200000001,84),'suffix_ordered/run':(300000001,60),
                       'r4third/run':(80000000,70) if pat.startswith('low') else (40000000,70)})
        guards.update({'r4small/run':(16000000,59),'q2sixlow/run':(14000000,62),
                       'low_b_below/run':(3000000,29 if 'cells' in pat else 80),
                       'q2sixhigh/run':(6000052,51) if pat.startswith('suffix') else (16000000,55),
                       'weak_triple/run':(180000000,56)})
        guards.update({'small_close/run':(2000061,60) if pat.startswith('joint') else (5000000,89),
                       'r4lastpromote/run':(50000000,60),'q2open/run':(2500000,58),
                       'u7x/run':(180000000,56),'s4two/run':(50000000,64),
                       'q2top/run':(20000000,54) if ' low ' in pat else (30000000,47)})
        if job=='q2early/run':
            guards[job]=((5000000,60) if 'copy' in pat else (20000000,60)
                         if pat.startswith('high') else (12000000,63))
        if job=='strong_suffix/run':
            guards[job]={'leader':(5000000,60),'trailer':(30*7000000,59),'active':(28*80000000,59)}[pat.split()[0]]
        if job=='q2late/run' and 'center' in pat:
            guards[job]=(3000000,55)
        if job=='first_d_below/run':
            guards[job]=(14000000,115)
        if job=='second_d_below/run':
            require(visits%2==1 and 2*closed[0]<=visits+1,'second-d trimmed tree')
            guards[job]=(8000000+120+1,120)
        if job=='first_b_below/run':
            guards[job]=(12000000 if 'bca' in pat else 500000000,115)
        if job=='eight7middle/run':
            if pat.startswith('joint'):
                components.append((visits,closed[0],d))
                guards[job]=(119999999,60)
            else:
                guards[job]=((28 if 'tie' in pat else 30)*(10000000+66),65)
        if job=='r4middle/run':
            guards[job]=(8000000,65)
        if job=='r4first/run':
            guards[job]=next(g for tag,g in [('curvature',(8000000,68)),('descending',(8000000*16,68)),
                ('distance',(3000000,70)),('sorting',(300001,21)),('other',(50000000,60))] if pat.startswith(tag))
        if job=='open_pair/run':
            guards[job]=(500001,86) if 'curvature' in pat else (200001,91)
        if job=='first_b/run':
            guards[job]=(12000000 if 'b/c' in pat else 6000000,115)
        if job=='seven_nofifth/run':
            guards[job]=next(g for p,g in [('direct',(15000000,61)),('i',(65000000,58)),
                ('region',(35000000,65)),('effects',(25000000,60)),('combine',(18000000,72))]
                if pat.startswith(p))
        if job in ('q4suffix/run','q4credit/tie'):
            guards[job]=((28 if ' tie ' in pat else 30)*50000000,65)
        if job=='q4credit/joint':
            guards[job]=(999999999,60)
        if job=='t4leader/run':
            guards[job]=(5000000,60)
        if job in guards:
            limit,maxd=guards[job]
            require(visits<=limit and d<=maxd,'guard '+pat)
        if skip:
            require(visits==d==sum(closed)==0,'empty '+pat)
            empty+=1
            continue
        require(visits>0 and d>0 and sum(closed)<=visits,'count '+pat)
        if job.startswith('seven_fourinc'):
            require(visits<=100000000 and d<=65,'guard '+pat)
        elif job=='q3top/run' and closed:
            require(visits<=3000000 and d<=65,'guard '+pat)
        elif job=='seven_second/run':
            require(visits<=8000000 and d<=78,'guard '+pat)
        total+=visits
        depth=max(d,depth)
    require(not unmatched,'unrecognized markers '+str(unmatched)[:80])
    if job.startswith('seven_fourinc/'):
        from seven_open4 import verify as open4
        require(open4(job,lines)==(len(tests)-empty,total,depth,empty),'opening cross-check')
    if job=='low_b_close/run':
        require(cumulative['closeB']==(21148,18,31100322),'low B totals')
    if job=='q1four/run':require(total==11788276,'q1four total')
    if job=='late_high/run':require((total,depth)==(24226321+1866255+30314884,53),'late products')
    if job=='sixthird/run':require(depth==33,'third-fifth depth')
    if job=='middle_close/run':
        require(cumulative=={'0':(4098940,52),'1':(1827725,51),'unit':(22357669,41)},'close cumulative totals')
    if job.startswith('u3weak/run'):
        return 1+len(tests)-empty,total,depth,empty
    if job=='eight7middle/run':
        v,l,h=zip(*components)
        require((sum(v),sum(l),max(h))==expected,'joint slab aggregate')
    if job=='small_close/run':
        require(results==[(1353,20,16),(319,23,224),(1378,17,63),(1204,24,218),
                    (1673,30,59),(8562,35,3),(35847,44,1),(10051,29,6),(10262,27,1)],'small openings')
    if job=='r4last/run':
        require((cells_sum,total,parts_sum,depth)==(17194560,8421369,416,3),'r4last totals')
    return len(tests)-empty,total,depth,empty
