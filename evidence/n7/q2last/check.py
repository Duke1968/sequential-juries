"""Independent joint-state likelihood diagnostics for both bands."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.five_last.witnesses import likelihood

S = 1 << 26


def cases(high):
    rng = Random(97281+high)
    for i in range(126):
        y = Q(rng.randint(513,1023),1024)
        x = Q(rng.randint(1,511),1024)
        c = Q(rng.randint(128,511),1024)
        d = Q(rng.randint(max(513,int((Q(15,2)-7*c)*128)+3),1023),1024)
        e = Q(rng.randint(513,int((7*c+8*d)*1024/15)),1024)
        w = Q(rng.randint(896,1023) if high else rng.randint(513,896),1024)
        m = Q(rng.randrange(1,1024),1024)
        if high and i%8 == 2:
            w = 1-Q(1,2**17)
            x,c,d,e = Q(511,1024), Q(1023,2048), Q(517,1024), Q(513,1024)
        if not high and i%4 == 2:
            def K(v,h):
                return (v+h)/(2+m*m*v*(h-v))
            w = K(K(x/2 if i%8==2 else -x/2,y),1)
        values = [x,y,w,c,d,e,m]
        others = values.copy()
        k = i%7
        if high:
            others[k] += Q(1,2**21)
        row = [k]
        for j,(l,r) in enumerate(zip(coords(values),coords(others))):
            wid = 0 if high else i%4*S//2048
            row.extend((max(0,int(l*S)-wid),min(S,-int(-r*S//1)+wid)))
        if high:
            row.extend(roles(values)[i%6])
        yield values,others,row


def coords(a):
    return [*a[:-1],a[-1]**2]


def roles(a):
    i,j,k,l = sorted((1,2,4,5),key=lambda n:(a[n],n))
    u,v = (0,3) if a[0]>a[3] else (3,0)
    s,h = sorted((1,2),key=lambda n:(a[n],n))
    return [(j,k,l,i,u,v),(i,k,l,j,u,v),(i,j,l,k,u,v),(4,s,h,5,u,v),
            (0,s,h,4,5,3),(0,s,h,3,4,5)]


def value(inputs,m,n=7):
    return S*(likelihood(range(n),[m*x for x in inputs])[0]-Q(1,2))/m


def low(v,bounds):
    x,y,w,c,d,e,m = v
    s,h = sorted((y,w))
    l,r = sorted((c,x))
    orders = ((x,y,1,w,c,d,e),(x,s,h,1,d,e,c),(d,s,h,1,e,r,l),(x,y,1,w,d,e,c))
    A,B,C = [value(a,m,4) for a in orders[:3]]
    X,Y,Z,U = [value(a,m) for a in orders]
    lead,old,boost,fine,prom,sort,val,ok = bounds
    assert lead<=B-A and boost<=C-B and old>=X-A and X<=val
    assert fine<=Y-B and prom<=Z-C and sort<=U-A
    if ok and max(Y,Z,U)<=X:
        phys = [m*h for h in sorted(orders[0])]
        assert max(likelihood(p,phys)[0] for p in ('345621','245631','235641','346521'))>X*m/S+Q(1,2)


def high(a,b,data,bounds):
    def score(v,p=None):
        x,y,w,c,d,e,m = v
        order = (x,y,1,w,c,d,e) if p is None else [*(v[j] for j in p[:3]),1,*(v[j] for j in p[3:])]
        return 4*value(order,m)-S
    k = data[0]
    X,Y = score(a),score(b)
    P,Q1 = score(a,data[-6:]),score(b,data[-6:])
    for j,(u,v) in enumerate(((X,Y),(P,Q1))):
        l,h = bounds[2*j:2*j+2]
        gl,gh = bounds[4+2*j:6+2*j]
        assert l<=u<=h and l<=v<=h
        assert gl<=(v-u)/(coords(b)[k]-coords(a)[k])<=gh
    for v,old in ((a,X),(b,Y)):
        new = score(v,(0,1,2,3,4,5))
        assert bounds[8]<=(new-old)/(1-v[2])<=bounds[9]
        if bounds[10] and new<=old:
            assert max(score(v,p) for p in roles(a))>old


def main():
    if not __debug__:
        raise RuntimeError('assertions required')
    for band,exe in enumerate(argv[1:]):
        rows = list(cases(band))
        text = ''.join(' '.join(map(str,data))+'\n' for _,_,data in rows)
        out = check_output([exe],input=text,text=True).splitlines()
        assert len(rows)==len(out)
        for (a,b,data),line in zip(rows,out):
            vals = list(map(int,line.split()))
            if band:
                high(a,b,data,vals)
            else:
                low(a,vals)
        print(f'[PASS] q2last band {band} likelihood boxes {len(rows)}')


if __name__=='__main__':
    main()
