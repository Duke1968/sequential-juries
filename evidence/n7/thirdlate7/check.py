"""Joint-likelihood and directional audits for strongest-third comparisons."""
from random import Random
from subprocess import check_output
from sys import argv
from n7.q0fifth.check import Q, S, require, score, original, coord, rivals
from n7.five_last.witnesses import likelihood

def profile(mode, i, gen):
    a,b,h,j,k = sorted(Q(x,4096) for x in gen.sample(range(2050,4094),5))
    e = Q(gen.randrange(1,int(a*4096)),4096)
    M = Q(gen.randrange(1,4095),4096)
    if mode=='late':
        x,y = sorted(gen.sample([a,b,h,j,k],2))
        w,d,c = sorted({a,b,h,j,k}-{x,y})
        if i%3==0:
            d,w = w,d
        pair = (2,4) if i%3==1 else (2,3)
    elif mode=='middle':
        d,x = a,b
        y,c,w = ((h,j,k),(j,h,k),(k,h,j))[i%3]
        if w>Q(7,8):
            return None
        pair = (0,3)
    elif mode=='reverse':
        c,d,x,w,y = a,b,h,j,k
        if i%2:
            x,w = w,x
        pair = (3,4)
    else:
        raise ValueError(mode)
    return [x,y,w,c,d,e,M],pair

def cases(mode,exe):
    rng = Random(573314)
    rows,refs = [],[]
    for i in range(336):
        item = None
        while item is None:
            item = profile(mode,i,rng)
        p,(k,l) = item
        ids = rivals(p)[:6]
        rev = list(original)
        rev[k],rev[l] = rev[l],rev[k]
        ids += [tuple(rev)]
        h = (i//7)%7
        ident = ids[h]
        three = h>=3
        j = i%7
        old = score(p,original)
        new = score(p,ident,three)
        q = p.copy()
        q[j] += Q(1,8192)
        delta = coord(q,j)-coord(p,j)
        slope = (score(q,ident,three)-score(q,original)-new+old)/delta
        ex = (score(p,tuple(rev))-old)/(p[l]-p[k])
        refs.append((old,new,ex,slope))
        box = [int(S*coord(p,v)) for v in range(7)]
        rows.append(' '.join(map(str,[j,int(three),k,l,int(S*delta),*box,*ident])))
    ans = check_output([exe],input='\n'.join(rows)+'\n',text=True).splitlines()
    require(len(ans)==len(refs),'rows')
    for i,(line,vec) in enumerate(zip(ans,refs)):
        b = list(map(int,line.split()))
        require(len(b)==8 and all(b[2*k]<=S*v<=b[2*k+1] for k,v in enumerate(vec)),
                f'{mode} row {i}')
    print(f'[PASS] {mode} {2*len(rows)} exact scores, {len(rows)} directional and {len(rows)} gradient enclosures')

def witnesses():
    for nums,o,h,bound in (
        ((3500,5001,5002,5629,5630,9999,10000),'1263450','1264350',41),
        ((3590,5001,5626,5627,9998,9999,10000),'1462530','1463520',4)):
        a = tuple(Q(x,10**6) for x in nums)
        old = likelihood(o,a)[0]
        require(old-likelihood(h,a)[0]>Q(bound,10**9),o)
        require(likelihood('3456210',a)[0]>old,o+' alternative')
    print('[PASS] two strict exchange obstructions with strictly better alternatives')

if __name__=='__main__':
    cases(argv[1],argv[2])
    if argv[1]=='late':
        witnesses()
