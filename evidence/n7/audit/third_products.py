"""Three-high-partner traversals. Require exact root keys, tree counts and published subtotals."""
import re
from itertools import product

JOBS=('v3third/run','v3third/mass','v3third/acb','v3bsmall/run','v3b0/run','v3b1/run')

def verify(job,lines):
    remaining=list(lines)
    def require(ok,label):
        if not ok:raise ValueError(job+' '+label)
    def take(pattern):
        matches=[m for line in remaining if (m:=re.fullmatch(r'\[PASS\] '+pattern,line))]
        require(len(matches)==1,pattern)
        remaining.remove(matches[0].group())
        return tuple(map(int,matches[0].groups()))
    count=visits=deep=empty=0
    def tree(v,l,d,nodes,limit,roots=1):
        nonlocal count,visits,deep
        # Clamps can reject a child before ++visits, leaving unary nodes.
        require(0<v<=nodes and 0<d<=limit and 0<2*l<=v+roots,'binary tree')
        count+=1
        visits+=v
        deep=max(deep,d)
    if job=='v3third/run':
        take('288 exact opening comparisons, 36 fourth-vote thresholds')
        table=((553199,166805,56925,42565),(555617,187367,72659,50469),
               (423735,132571,61389,34519),(399305,117609,54869,21923))
        leaves=0
        for i,j in product(range(4,8),repeat=2):
            v,l,d=take(rf'x,w {i},{j} visits (\d+) leaves (\d+) depth (\d+)')
            require(v==table[i-4][j-4],'opening grid')
            tree(v,l,d,20000000,55)
            leaves+=l
        require((visits,leaves,deep)==(2931526,1465771,29),'opening total')
    elif job=='v3third/mass':
        take('4563021 beats 4563120 and 4563210, loses to 3456210')
        for name,ref in [('mass 0',(129745,64550,39)),('mass 1',(50090,25059,16)),
                         ('trailer',(378393,189204,24))]:
            row=take(name+r' visits (\d+) accepted (\d+) depth (\d+)')
            require(row==ref,name)
            mass=name.startswith('mass')
            tree(*row,5000000,73 if mass else 64,28 if mass else 50)
    elif job=='v3third/acb':
        take('210 likelihood boxes and 840 directional secants')
        for i,expected in enumerate([(2992446,31,1484880,115583,78811),
                                     (2330950,30,1157139,175046,30818),(712356,27,355905,113572,0)]):
            V=D=L=M=P=0
            for j in range(8,16):
                v,d,l,m,p=take(rf'mode {i} slab {j} visits (\d+) depth (\d+) accepts (\d+) mass (\d+) small (\d+)')
                # Strongest third requires max(x,y,w)>2/3. For mode 2 this is w.
                # At w>=7/8 defer y<=w to the mass comparison. For any mode
                # u<=7/8 gives the same deferral on the entire w>=15/16 slab.
                if (i==2 and (3*(j+1)<=32 or j>=14)) or j>=15:
                    require((v,d,l,m,p)==(0,0,0,0,0),'nonempty deferred ACB row')
                    empty+=1
                    continue
                tree(v,l,d,6000000,58)
                require(d>=9 and m+p<=l,'ACB branch counts')
                V+=v
                D=max(D,d)
                L+=l
                M+=m
                P+=p
            require((V,D,L,M,P)==expected,'ACB subtotal')
    elif job=='v3bsmall/run':
        take('138 likelihood boxes and 552 directional secants')
        for i,ref in enumerate([(126298,59121,43),(52334,24214,41),(483651,237478,34),(194207,95167,33)]):
            row=take(rf'mode {i%2} high {i//2} visits (\d+) accepted (\d+) depth (\d+)')
            require(row==ref,'small subtotal')
            tree(*row,5000000,58)
    elif job=='v3b0/run':
        take('140 likelihood boxes, 700 secants, 960 conditional tie bounds')
        for i in range(8,16):
            v,d,s,c=take(rf'BCA {i}/16 visits (\d+) depth (\d+) sort (\d+) centered (\d+)')
            tree(v,s+c,d,15000000,60)
            require(d>=6,'BCA minimum depth')
        require((visits,deep)==(6030005,35),'BCA subtotal')
    elif job=='v3b1/run':
        take(r'280 boxes, 1120 exact secants, [1-9]\d* sorting, [1-9]\d* centered, 76 exchange tests')
        C=S=0
        for j,n in enumerate((151955,225484,345967,718759,1077521,2104563),8):
            v,d,c,s=take(rf'3564120 slab {j} visits (\d+) depth (\d+) center (\d+) sort (\d+)')
            require(v==n,'opening slab')
            tree(v,s+c,d,14000000,58)
            C+=c
            S+=s
        require((visits,deep,C,S)==(4624249,41,2162688,149362),'lower totals')
        for cells,expected in [(product(range(13,16),range(6,15,2)),(4582421,33)),([(13,4)],(4840003,49))]:
            V=D=0
            for j,k in cells:
                v,d,c,s=take(rf'3564120 slab {j} t {k} visits (\d+) depth (\d+) center (\d+) sort or swap (\d+)')
                tree(v,s+c,d,14000000,58)
                V+=v
                D=max(D,d)
            require((V,D)==expected,'upper totals')
    else:raise ValueError(job)
    require(not remaining,'unmatched')
    return count,visits,deep,empty
