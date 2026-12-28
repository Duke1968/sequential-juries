"""Finite receipt products for the six-observation, strongest-fourth exclusions."""
from itertools import permutations, product
import re

JOBS=('six_fourinc/run','six_midcopy/run','six_midcopy/active',
      'six_zd/run','six_zc/run','six_xd/run')

ZD=((32629,101715,118115),(5502063,6033819,1180235))
ZC=((519,25569,15104023,81680817),(571,25697,10655117,48437185),
    (591,24567,889613,2137839))
XD=((926,149208,666996,4710076),(593,172573,1659011,37028345),
    (41057,495890,2217630,12363610))

AUX=(
    ('270 exact decreasing openings, both knot surfaces and a failed local exchange',),
    ('400 exact agreement copiers, including 231 analytical comparisons',
     'sorting alone can lose, alternative strictly wins'),
    ('ordered pair from a biased prior, 2250 positive coefficients',
     '240 exact active profiles including 99 with d>z'),
    ('320 conditional, 96 small-third, three exact swap obstructions',),
    ('120 trials per rank region, 312 copying equalities, 46 local swap failures',),
    ('eight contact profiles, 240 rational tests, 28 uninformative last ballots',))

# Each item encodes the reporter's literal label, visits, depth, visit and depth limits.
BASE=(
    (('d>=3x/2, ',4381119,34,100000000,66),
     ('copied second, ',484843,24,100000000,66),
     ('high last ',29119829,32,100000000,70)),
    (('always copies, ',4512074,31,300000000,68),
     ('copies on agreement, ',47168577,38,300000000,68)),
    (('active third exchange or rank comparison, ',33449315,36,220000000,72),))
POS=r'([1-9][0-9]{0,8})'
ZERO=r'(0|[1-9][0-9]{0,8})'


def verify(job,lines):
    """Consume stripped [PASS] lines in the order emitted by the shell driver."""
    def require(test,detail):
        if not test:
            raise ValueError(f'{job}: {detail}')
    require(isinstance(job,str) and job in JOBS,'unknown six-four job')
    try:
        remaining=iter(lines)
    except TypeError as exc:
        raise ValueError(f'{job}: malformed lines') from exc
    def take(pattern):
        row=next(remaining,None)
        require(isinstance(row,str),'missing or malformed row')
        m=re.fullmatch(r'\[PASS\] '+pattern,row)
        require(m is not None,'invalid row '+row[:155])
        return tuple(map(int,m.groups()))
    def label(text):
        take(re.escape(text))

    total=count=depth=0
    def tree(n,d,N,D,leaves=None,full=False):
        nonlocal total,count,depth
        require(0<d<=D and d<n<=N and n<(1<<(d+1)),'visit/depth bounds')
        if leaves is not None:
            require(0<leaves and 2*leaves<=n+1,'accepted leaves')
        if full:
            require(n%2==1 and n>=2*d+1,'binary height')
            if leaves is not None:
                require(2*leaves==n+1,'unpruned binary tree')
        total+=n
        depth=max(d,depth)
        count+=1

    k=JOBS.index(job)
    if k==2 or k>=3:
        label(AUX[k][0])
    if k<3:
        for prefix,n,d,N,D in BASE[k]:
            label(f'{prefix}{n} visits depth {d}')
            tree(n,d,N,D)
        for s in AUX[k][1 if k==2 else 0:]:
            label(s)
    elif k==3:
        label('small third visits 195410 depth 28')
        tree(195410,28,90000000,72)
        for j,i in product(range(2),range(1,4)):
            n=ZD[j][i-1]
            d,=take(f'third-sixth {j} {i} visits {n} depth '+POS)
            tree(n,d,90000000,72,full=True)
    else:
        zc=k==4
        table=ZC if zc else XD
        for r,i in product(range(3),range(4)):
            n=table[r][i]
            d,a,b,c=take(f'rank {r} chart {i} {n} visits depth '+POS+
                         ' direct '+ZERO+' local '+ZERO+' centered '+ZERO)
            tree(n,d,250000000,85,a+b+c,full=zc)
            if zc and i==0:
                require(b==c==0,'third-fifth first chart only permits direct leaves')
            if not zc:
                # Every nonterminal surviving visit has two attempted children.
                # Rejected children are outside the visit counter.
                require(n-(a+b+c)>=d,'path requires enough internal vertices')
        require((total,depth)==((158982108,44) if zc else (59505915,43)),'rank totals')
    end=object()
    require(next(remaining,end) is end,'unexpected extra row')
    return count,total,depth,0


def finite_products():
    """Derive every rank family independently and compare source rank maps."""
    from pathlib import Path
    from itertools import islice
    from fractions import Fraction as Q
    root=Path(__file__).resolve().parents[1]
    def section(name,a,b):
        with (root/name).open() as f:
            return ''.join(islice(f,a-1,b))

    words=[''.join(v[:3])+'6'+''.join(v[3:]) for v in permutations('12345')]
    suffix=[o for o in words if o[4]>o[5]]
    pair=[o for o in suffix if o[0]<o[1]]
    triple=[o for o in pair if o[1]<o[2]]
    assert tuple(map(len,(words,suffix,pair,triple)))==(120,60,30,10)
    zd={o for o in triple if o[2]<o[5]}
    zc={o for o in triple if o[5]<o[2]<o[4]}
    xd={o for o in triple if o[2]>o[4] and o[0]<o[5]}
    remainder=set(triple)-zd-zc-xd
    assert zd=={'123654'} and remainder=={'345621','245631','235641'}
    assert zc=={'234651','134652','124653'} and xd=={'125643','135642','145632'}
    for folder,line,words,rows,lo in [('six_zc',184,zc,ZC,15),('six_xd',56,xd,XD,11)]:
        got=set()
        maps=re.findall(r'\{([0-4](?:,[0-4]){4})\}',section(folder+'/verify.cpp',line,line))
        assert len(maps)==3
        for row in maps:
            order=list(map(int,row.split(',')))
            p=''.join(str(order.index(j)+1) for j in range(5))
            got.add(p[:3]+'6'+p[3:])
        assert got==words
        data=section(folder+'/README.md',lo,lo+2).replace(',','').splitlines()
        for j,row in enumerate(data):
            assert tuple(map(int,re.findall('[0-9]+',row)))==(j,)+rows[j]
    zdrows=section('six_zd/README.md',68,70).splitlines()
    for i,row in enumerate(zdrows):
        counts=[int(x.strip().replace(',','')) for x in row.split('|')[2:4]]
        assert counts==[ZD[0][i],ZD[1][i]]
    assert all(n%2 for row in ZD+ZC for n in row)
    assert sum(map(sum,ZC))==158982108 and sum(map(sum,XD))==59505915
    # Seams and complement of the raw rank products.
    # All twelve XD roots have interior examples where d can really act.
    t,x,z=Q(1,100),Q(1,10),Q(99,100)
    K=lambda u,h:(h+u)/(2+t*u*(h-u))
    for i,c in enumerate(map(Q,('.24','.42','.65','.85'))):
        assert Q(i,4)<c<Q(i+1,4)
        d=Q('.995')*c
        for y in (Q('.8')*c,Q('.998')*c,(c+z)/2):
            u=K(K(x/2,y),z)
            prior=K(-u,1)
            assert x<y<z and x<d<c<z and prior<c and K(prior,c)<d
    assert (1-Q(7,8))/2==Q(1,16)
    assert Q(2,3)*Q(1,2)==Q(1,3)
    assert Q(1,2)+Q(1,4)==Q(3,4)
    for lo,n in [(Q(3,8),1),(Q(0),0),(Q(1,16),0)]:
        cuts=[(max(lo,Q(i,4)),Q(i+1,4)) for i in range(n,4)]
        assert cuts[0][0]==lo and cuts[-1][1]==1
        assert all(a<b for a,b in cuts) and all(a[1]==b[0] for a,b in zip(cuts,cuts[1:]))


def parser_tests():
    """Simulated marker syntax only. These rows are not replay evidence."""
    expected=(3,2,1,7,12,12)
    bad=0
    def reject(job,rows):
        nonlocal bad
        try:
            verify(job,rows)
        except ValueError:
            bad+=1
            return
        raise AssertionError('malformed receipt accepted')
    reject('unknown',[])
    for k,job in enumerate(JOBS):
        aux=list(AUX[k])
        rows=[]
        if k<3:
            rows=[f'{name}{n} visits depth {d}' for name,n,d,_,_ in BASE[k]]
            rows=rows+aux if k!=2 else aux[:1]+rows+aux[1:]
        elif k==3:
            rows=aux+['small third visits 195410 depth 28']
            rows+=[f'third-sixth {j} {i+1} visits {ZD[j][i]} depth 29'
                  for j,i in product(range(2),range(3))]
        else:
            rows=aux[:]
            for j,i in product(range(3),range(4)):
                n=(ZC if k==4 else XD)[j][i]
                d=44 if k==4 else 43
                rows.append(f'rank {j} chart {i} {n} visits depth {d} direct {(n+1)//2} local 0 centered 0')
        rows=['[PASS] '+s for s in rows]
        result=verify(job,rows)
        assert result[0]==expected[k] and result[3]==0
        for i,row in enumerate(rows):
            reject(job,rows[:i]+rows[i+1:])
            reject(job,rows[:i]+[row]+rows[i:])
            reject(job,rows[:i]+[row+'!']+rows[i+1:])
            reject(job,rows[:i]+[re.sub(r'[0-9]+','9999999999',row,count=1) if re.search(r'[0-9]',row)
                                 else row+'?']+rows[i+1:])
        if k in (4,5):
            reject(job,rows[:-1]+[rows[-1].replace('local 0','local 99999999')])
            reject(job,[rows[0],rows[1].replace('depth 44','depth 1').replace('depth 43','depth 1')]+rows[2:])
    return bad


if __name__=='__main__':
    try:
        if not __debug__:
            raise ValueError('enable assertions')
        finite_products()
        print(f'[PASS] six-four finite products, 37 interval roots, {parser_tests()} parser rejections')
    except Exception as exc:
        import traceback
        loc=traceback.extract_tb(exc.__traceback__)[-1]
        print('[FAIL] six-four products',type(exc).__name__,loc.name,loc.lineno,str(exc)[:90])
        raise SystemExit(1)
