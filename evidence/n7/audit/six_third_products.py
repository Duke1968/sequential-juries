"""Receipt validator for all six no-argument third6 drivers. No replay here."""
from itertools import permutations, product
import re

JOBS = ('six_weakop/run', 'six_third_inc/run', 'six_thirdw/run',
        'six_wtail/run', 'six_thirdx/run', 'six_tail12/run')

AUX = (
    ('7 moment, secant and derivative identities',
     '16 rational comparisons, 3 obstructions to stronger rules'),
    ('third position, 192 exact moment and likelihood comparisons',),
    ('orientation, r in [1/2,1], t in [0,1]',
     'ordered two-vote second moment convexity, 11970 positive coefficients',
     '40 profiles in four charts, 40 exact copying thresholds',
     'exact 235641 > 456231 > 345621 witness'),
    ('exact obstructions to both single comparisons',
     '192 exact likelihood comparisons across all eight charts',
     '60 exact copy profiles, both boundaries and one obstruction'),
    ('312 rational profiles, 1014 terminal secants and four local obstructions',
     '114 additional exact profiles with d<x<c'),
    ('seven exact 720-order scans, five tied pairs and both reversal obstructions',
     '408 active tied histories, both signed placements and clipping',
     '120 exact comparisons of both insertion estimates'),
)
TARGET = (229534612, 82228838, 248536385, 767809888, 323537586, 117584528)
INC = ((917565,28), (8045205,36), (2941029,30), (7964501,33),
       (9773141,34), (9221573,32), (23314041,30), (20051783,28))
W = ((71993,23), (117057,28), (28125882,39), (220221453,42))
WTAIL = ((248436399,40), (86970743,37), (305655991,40), (13021243,32),
         (5799423,37), (17117681,39), (77009853,41))
X = ((23951805,41), (27055719,30), (22361191,30), (8000009,27),
     (15362389,32), (16599689,43))
HIGHER = ((2884423,41), (29964847,38), (107483883,34), (69873631,32))
QUARTER = ((13783645, 16190497, 291425, 14021),
           (4453511, 82735727, 106687, 9015))


def _panels(i):
    """Format, visits, published depth if available, cap in millions, depth cap."""
    if i == 0:
        for name, n, d in (('m0',4692741,30), ('m2',3378713,30),
                           ('m0 additional',693715,23), ('joint',1287247,26)):
            yield name + ' nodes # max #', n, d, 30, 85
        for name, ns in (('both',(27745079,2710067)), ('large x',(49122295,545495)),
                         ('large y',(33047315,887733))):
            for side, n in zip(('low','high'), ns):
                yield f'{name} {side} # nodes depth #', n, None, 60, 75
        for k, n in enumerate((56902957,48521255)):
            yield f'intermediate tail {k} nodes # depth #', n, None, 60, 75
    elif i == 1:
        for k, (n,d) in enumerate(INC):
            yield f'case {k} # depth # leaves # # #', n, d, 220, 85
    elif i == 2:
        for k, (n,d) in enumerate(W):
            yield f'chart {k} calls # depth # by comparison # # # # #', n, d, 700, 70
    elif i == 3:
        yield 'copy visits# depth#', 6612847, 32, 300, 65
        yield 'm0 visits# depth#', 1364317, 23, 300, 70
        yield 'm2 visits# depth#', 5821391, 30, 300, 70
        for k in (3,4,5,0,1,2,6):
            n,d = WTAIL[k]
            yield f'chart{k} calls# depth#', n, d, 1500, 66
    elif i == 4:
        for name, table, cap, limit in (('chart',X,100,85), ('tail-c',HIGHER,300,80)):
            for k, (n,d) in enumerate(table):
                yield f'{name} {k} nodes # max #', n, d, cap, limit
    elif i == 5:
        for r, ns in enumerate(QUARTER):
            for k, n in enumerate(ns):
                title = (f'chart{k} cumulative# depth#' if not r else
                         f'346512 chart {k} cumulative # depth #')
                d = ((39,56,56,56), (None,None,None,63))[r][k]
                yield title + ' stats # # # # #', n, d, 90, 74


def _require(ok, label):
    if not ok:
        raise ValueError('third6 ' + label)


def verify(job, lines):
    """Consume a complete sequence of stripped PASS records, or raise ValueError."""
    _require(job in JOBS, 'unknown job')
    i = JOBS.index(job)
    try:
        remaining = list(lines)
    except TypeError as err:
        raise ValueError('invalid receipt') from err
    _require(all(isinstance(v,str) for v in remaining), 'non-text record')

    def take(fmt):
        parts = [re.escape(s) for s in ('[PASS] ' + fmt).split('#')]
        pattern = re.compile(r'(0|[1-9][0-9]{0,9})'.join(parts))
        hits = [m for v in remaining if (m := pattern.fullmatch(v))]
        _require(len(hits) == 1, job + ' missing or duplicate ' + fmt)
        remaining.remove(hits[0][0])
        return tuple(map(int, hits[0].groups()))

    for marker in AUX[i]:
        take(marker)
    count = total = deep = 0
    inc = [0]*3
    for k, (fmt, goal, depth, cap, limit) in enumerate(_panels(i)):
        n,d,*stats = take(fmt)
        _require(0 < n <= cap*10**6 and 0 < d <= limit, fmt + ' guard')
        _require(depth is None or d == depth, fmt + ' published depth')
        new_depth = True
        if i == 5:
            if k % 4 == 0:
                prev, high, base = 0, 0, [0]*5
            _require(d >= high and n > prev, fmt + ' cumulative')
            new_depth = d > high
            n, prev, high = n-prev, n, d
            stats, base = [a-b for a,b in zip(stats,base)], stats
            _require(min(stats) >= 0, fmt + ' cumulative stats')
        _require(n == goal, fmt + ' visit count')
        full = i != 2 and not (i == 3 and k == 0)
        _require(n < 1 << (d+1), fmt + ' tree size')
        _require(not full or n%2, fmt + ' binary parity')
        if new_depth:
            _require(n >= (2 if full else 1)*d+1, fmt + ' tree height')
        if stats:
            leaves = sum(stats)
            _require(0 < 2*leaves <= n+1, fmt + ' terminal count')
            _require(not full or 2*leaves == n+1, fmt + ' binary tree')
        if i == 1:
            _require(k >= 2 or stats[2] == 0, fmt + ' w below 1/4')
            inc = [a+b for a,b in zip(inc,stats)]
        count += 1
        deep = max(deep,d)
        total += n
    _require(i != 1 or inc == [19818523,6123874,15172026], 'inc leaf totals')
    _require(not remaining and total == TARGET[i], job + ' residual or total')
    return count, total, deep, 0


def _products():
    """Finite covering check, retaining strict rank order and all scalar cut faces."""
    # Denominator 4992 contains all cuts and their half-steps.
    s = 4992
    def mesh(*points):
        cuts = sorted(set((0,s) + points))
        return cuts + [(a+b)//2 for a,b in zip(cuts,cuts[1:])]

    q, half, lo, hi, cap = s//4, s//2, 8*s//13, 5*s//8, 2*s//3
    a, b = 13*s//16, 7*s//8
    cells = mesh(q,lo,hi,cap,half)
    for x,y in product(cells,repeat=2):
        _require((x<=half and y<=half) or x>=max(y,half) or y>=max(x,half),
                 'fourth orientation')
        if max(x,y) > cap:
            if y < x:
                _require(5*x>3*s, 'decreasing')
            continue
        for h in cells:
            if max(x,y,h) <= lo or h <= q:
                continue
            mid = h <= lo and (x >= lo or (x <= lo <= y))
            direct = h >= lo and (x >= hi or (x <= hi and y <= hi) or x <= hi <= y)
            _require(mid or direct, 'weak opener')
    knots = half,hi,a,b
    # Three shared cuts for the swap history domains.
    for u in mesh(s//8,q,5*s//16,s//3,15*s//32,half,3*q):
        if u <= s//3:
            _require(u<=5*s//16 or 5*s//16<=u<=s//3, 'split')
        if u <= half:
            _require(u<=15*s//32 or 15*s//32<=u<=half, 'agreement')
        if s//8 <= u <= q:
            step = s//128
            _require(any(s//8+j*step<=u<=s//8+(j+1)*step for j in range(16)), 'mix')
    for grid in (2**24, 2**26):
        for num,den in ((8,13),(3,5),(2,3),(1,3)):
            left = num*grid//den
            right = (num*grid+den-1)//den
            _require(den*left <= num*grid <= den*right, 'rounded cut')
    for z,c,d in product(mesh(*knots),repeat=3):
        _require(z<=a or (z>=a and d>=b) or (z>=a and d<=b), 'direct or swap')
        if z <= half:
            continue
        direct = any(u<=z<=v for u,v in zip(knots,knots[1:])) and (z<=c or c<=z<=d)
        late = z>=b and (c>=b or c<=b and z<=d)
        _require(direct or late or z>max(c,d) and c<b, 'wtail')
    for z in mesh(q,half,3*q):
        _require(any(k*q <= z <= (k+1)*q for k in range(4)), 'quarter')
    survivors, increasing, after_w = set(), set(), 0
    for x,y,w,c,d in permutations(range(1,6)):
        if x > y:
            continue
        if x < d:
            _require(max(x,w)<=d or c<=x<=d<=w or x<=min(c,d) and d<=w, 'x<d')
        if w < max(c,d):
            continue
        after_w += 1
        if x < d:
            continue
        if x < c:
            _require(d<x<c, 'higher')
            continue
        word = f'{x}{y}6{w}{c}{d}'
        if c < d:
            _require(c<d<min(x,w) and max(x,w)<y or c<d<x<y<w, 'tail12')
            increasing.add(word)
            word = word[:4]+word[5]+word[4]
        survivors.add(word)
    _require(after_w == 20 and increasing == {'346512','356412','456312'}
             and survivors == {'346521','356421','456321'}, 'third6 ranks')


def _selftest():
    """Exercise parsing on artificial counts for unpublished statistics only."""
    _products()
    def reject(job, records):
        try:
            verify(job,records)
        except ValueError:
            return
        raise ValueError('accepted malformed receipt')
    reject('unknown', [])
    records = 0
    for i,job in enumerate(JOBS):
        lines = ['[PASS] '+m for m in AUX[i]]
        rem = [19818523,6123874,15172026]
        for k,(fmt,n,d,cap,limit) in enumerate(_panels(i)):
            d = d or limit//2
            left = (n+1)//2
            stats = []
            if i == 1:
                for j,available in enumerate(rem):
                    p = min(available,left)
                    rem[j] -= p
                    left -= p
                    stats.append(p)
            elif i == 2:
                stats = [left,0,0,0,0]
            elif i == 5:
                if k%4 == 0:
                    v = l = 0
                v += n
                l += left
                n, stats = v, [l,0,0,0,0]
            for value in (n,d,*stats):
                fmt = fmt.replace('#',str(value),1)
            lines.append('[PASS] '+fmt)
        panels,visits,maximum,empty = verify(job,lines)
        _require((panels,visits,maximum,empty) ==
                 ((12,8,4,10,10,8)[i],TARGET[i],(37,36,42,41,43,63)[i],0), 'summary')
        for j,line in enumerate(lines):
            reject(job,lines[:j]+lines[j+1:])
            reject(job,lines + [line])
            reject(job,lines[:j]+[line+'!']+lines[j+1:])
        reject(job,lines+['[PASS] extra'])
        first = len(AUX[i])
        def alter(old,new,idx):
            test = lines.copy()
            test[idx] = test[idx].replace(old,new,1)
            _require(test != lines, 'mutation')
            reject(job,test)
        n0 = str(next(_panels(i))[1])
        alter(n0, '0'+n0, first)
        alter(n0, '9999999999', first)
        if i == 0:
            alter('depth 37', 'depth 76', -1)
        if i == 1:
            alter('leaves 458783 0 0','leaves 458782 0 1',first)
        if i == 2:
            alter('35997 0 0 0 0','35998 0 0 0 0',first)
        if i == 5:
            alter('depth 37','depth 36',-3)
            alter(' 0 0 0 0',' 1 0 0 0',-1)
        records += len(lines)
    _require(records == 67, 'marker count')


if __name__ == '__main__':
    _selftest()
    print('[PASS] third6 root products, rank coverage and receipt parser tests (no interval replay)')
