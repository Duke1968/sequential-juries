"""Independent finite implications. Every filter assumes the stated inequality."""
from itertools import permutations, product
from collections import Counter


def require(predicate, label):
    if not predicate:
        raise ValueError(label)


def wordsets():
    candidates = set('3456210 2456310 2356410 3456120 3465210 3564210 4563210 3465120'.split())
    numbers = lambda pool: {''.join(map(str, p)) for p in pool}
    initial = {p for p in permutations(range(7)) if 6 in p[2:4] and p[5] > p[6]}
    for q in (1, 2, 3):
        base = {p for p in initial if min(p[1:4]) >= q and (p[2] == 6 or p[4] > p[6])}
        if q == 2:
            base = {p for p in base if p[2] == 6 or p[0] < p[1]}
        removed, keep = Counter(), set()
        for p in base:
            x, y, z, w, c, d, e = p
            if q == 1:
                if x == 0: removed['third first' if z == 6 else 'fourth first'] += 1
                elif c == 0: removed['third fifth'] += 1
                elif x > y: removed['third down' if z == 6 else 'fourth down'] += 1
                else: keep.add(p)
            elif q == 2 and x < 2:
                if z == 6: removed['weak fifth' if c < 2 else 'weak last'] += 1
                elif y > z: removed['middle'] += 1
                elif z < c: removed['promote'] += 1
                else: removed['down'] += 1
            elif q == 2 and z == 6:
                if d >= 2: removed['sixth'] += 1
                elif x > y: removed['reverse'] += 1
                elif y < w and x < c: removed['top'] += 1
                elif w < y and min(x,w) < c: removed['third'] += 1
                else: keep.add(p)
            elif q == 2:
                if d >= 2: removed['late'] += 1
                elif y > z: removed['early'] += 1
                elif c > z: removed['exception'] += 1
                else: keep.add(p)
            elif z == 6:
                if d >= 3: removed['late'] += 1
                elif x < 3: removed['fifth'] += 1
                elif x > y: removed['third pair'] += 1
                elif c < e: removed['acb'] += 1
                elif c < d and w < y: removed['120'] += 1
                else: keep.add(p)
            elif x >= 3:
                if x > y: removed['fourth pair'] += 1
                elif y > z: removed['front'] += 1
                else: keep.add(p)
            elif d >= 3: removed['high sixth'] += 1
            elif y > z: removed['high'] += 1
            elif x < d: removed['up' if z < c else 'down'] += 1
            elif z < c: removed['promote'] += 1
            else: keep.add(p)
        if q == 1:
            require(removed == {'third first':60, 'third fifth':60, 'third down':60,
                                'fourth first':40, 'fourth down':60}, removed)
            expected = {p for p in initial if p[-1] == 0 and p[0] < p[1]}
            require(keep == expected and len(keep)==120, 'q1')
        if q == 2:
            require(removed == {'weak fifth':24,'weak last':48,'middle':24,'promote':8,'down':16,
                                'sixth':48,'reverse':12,'top':3,'third':6,'late':12,'early':8,'exception':1}, removed)
            require(numbers(keep) == {s for s in candidates if s.endswith('10')}, 'q2')
        if q == 3:
            require(removed == {'late':36,'fifth':18,'third pair':9,'acb':3,'120':2,
                                'fourth pair':6,'front':4,'high sixth':18,'high':9,
                                'up':2,'down':4,'promote':1}, removed)
            require(numbers(keep)==candidates,'q3')
        print(f'[PASS] q={q} rank partition, {len(base)} to {len(keep)}')

    sixty = set()
    for p in initial:
        x,y,z,w,c,d,e = p
        if z == 6:
            if y>=4 and w>=4 and e<c: sixty.add(p)
        elif z>=4 and e<c and (max(c,d)>=4 or x<y<z) and d!=5:
            sixty.add(p)
    require(len(sixty)==60, 'sixty')
    pool = set(sixty)
    for count, condition in (
        (44, lambda x,y,z,w,c,d,e: y==4 and w==6 and x<2 or z==5 and d==4),
        (19, lambda x,y,z,w,c,d,e: z==6 and (x<2 or w==4) or w==6 and
             (x>y or (x==2 and y==4 and c<d))),
        (6, lambda x,y,z,w,c,d,e: z==6 and x==2 or w==6 and y<4 and (x<d or z<c)),
    ):
        pool = {p for p in pool if not condition(*p)}
        require(len(pool)==count, numbers(pool))
    require(numbers(pool)==candidates-{'3564210','4563210'}, 'q4')
    print('[PASS] q=4 rank partition, 60 to 44 to 19 to 6')
    half = {p for p in initial if p[0] < p[1] and p[2:4]==(5,6) and p[-1]<p[4]}
    require(len(half)==20, 'half')
    four = {p for p in half if (p[4]>p[5] and p[0]>p[5]) or (p[4]<p[5]<p[0])}
    three = {p for p in four if p[1]==4}
    require(numbers(four)=={p for p in candidates if p[3]=='6'}, 'four')
    require(numbers(three)==numbers(four)-{'2356410'}, 'three')
    print('[PASS] ten openings, two suffixes, four representatives, three when C>=2')


def seams():
    # Indices represent closed cells, not point samples. Axes are 32w,16t,32c.
    cells = set(product(range(16,32),range(16),range(2,16)))
    seen = set()

    def cover(w0,w1,t0,t1,c0=2,c1=16):
        seen.update(product(range(w0,w1),range(t0,t1),range(c0,c1)))

    for j in range(8,14):
        cover(2*j,27 if j==13 else 2*j+2,0,16)
    for k in range(4,15,2):
        for j in range(13,14 if k==4 else 16):
            cover(27 if j==13 else 2*j,2*j+2,k,k+2)
    for j in (27,28):
        for lo, hi in ((2,5),(5,8),(8,16)):
            cover(j,j+1,0,4 if j==27 else 6,lo,hi)
    for j in (29,30):
        for k in range(6):
            cover(j,30 if j==29 else 32,k,k+1)
    require(seen==cells, ('3564120',next(iter(cells^seen),None)))

    # 8x,8z,8d. Cells i>k have x>=d throughout, excluded by x<d.
    need = {(i,j,k) for i,j,k in product(range(4),range(4,8),range(4)) if i<=k}
    lower = set(product(range(2),range(4,8),range(2)))
    upper = {(i,j,k) for i,j,k in product(range(4),range(4,8),(2,3)) if i<=k}
    require(need <= (lower | upper) and len(upper)==28, 'q3up')

    # q2promote. Position m of d among y,z,c,d is zero based.
    for m,i,j,k in product(range(4),range(4),range(4,8),range(4,8)):
        high = k >= (5 if m<2 and i>=2 else 4)
        low = m<2 and i>=2 and k==4
        require(high or low, ('q2promote',m,i,j,k))
    print('[PASS] closed-cell coverage for 3564120, q3up and q2promote')


if __name__=='__main__':
    try:
        wordsets()
        seams()
    except Exception as exc:
        print('[FAIL]', exc)
        raise SystemExit(1)
