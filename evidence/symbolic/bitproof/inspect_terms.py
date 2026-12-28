"""Verify tree geometry and terminal coefficient signs, independently of C++."""
from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path
import sys

S=1<<35
edges={"01432":"02431","02431":"12430","03421":"13420","12430":"13420"}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def vertices(groups):
    # Last group varies slowest. A block of length m gives m+1 vertices.
    blocks=[]
    for length,origin,scale in reversed(groups):
        blocks.append([(origin,)*i+(origin+scale,)*(length-i) for i in range(length+1)])
    for point in product(*blocks):
        yield sum(reversed(point),())

def children(groups):
    weights=(2,3,4,4,1)
    costs=[]
    position=0
    for length,origin,scale in groups:
        position+=length
        costs.append(weights[position-1]*scale)
    j=costs.index(max(costs))
    length,origin,scale=groups[j]
    require(scale>1 and scale%2==0,"lattice exhaustion")
    e=scale//2
    for i in range(length,-1,-1):
        block=[(i,origin,e),(length-i,origin+e,e)]
        yield str(i),groups[:j]+[item for item in block if item[0]]+groups[j+1:]


def posterior(order,point):
    """Exact majority recursion, using state symmetry at the first vote."""
    t=point[4]
    ranks=[*point[:4],Fraction(1)]
    def value(i,bias,votes):
        if votes>=3:
            return bias/2
        if i-votes>=3:
            return -bias/2
        ability=ranks[int(order[i])]
        if abs(bias)>=ability:
            return value(i+1,bias,votes+(bias>0))
        total=0
        for sign in [1,-1]:
            u=sign*bias
            D=2+t*u*(ability-u)
            p=(1+u/ability)*D/4
            total+=p*value(i+1,sign*(ability+u)/D,votes+(sign>0))
        return total
    return value(1,ranks[int(order[0])]/2,1)

def point_test(rival,target,kind,groups,coeff):
    point=[Fraction(sum(v),len(coeff)*S) for v in zip(*vertices(groups))]
    diff=posterior(target,point)-posterior(rival,point)
    divisor=1
    if kind=="secant":
        i=0 if rival[0]!=target[0] else 1
        divisor=point[int(target[i])]-point[int(rival[i])]
    lower=Fraction(sum(coeff),S*len(coeff)) if kind!="inactive" else 0
    require(diff>0 and diff>=lower*divisor,f"lower polynomial at {rival} {target} {point}")

def inspect(file):
    pending={}
    for text in Path(file).read_text().splitlines():
        rival,path,kind,target,n,*coeff=text.split()
        require(len(coeff)==int(n),"wrong arity")
        key=(rival,path)
        require(key not in pending,"duplicate terminal")
        pending[key]=(kind,target,tuple(map(int,coeff)))
    leaves=len(pending)
    positives=0
    def visit(rival,path,groups):
        nonlocal positives
        key=(rival,path)
        if key not in pending:
            require(any(a==rival and b.startswith(path) for a,b in pending),"missing chart "+str(key))
            for child,sub in children(groups):
                visit(rival,path+child,sub)
            return
        kind,target,coeff=pending.pop(key)
        point_test(rival,target,kind,groups,coeff)
        require(len(coeff)==prod(m+1 for m,_,_ in groups),"wrong dimension")
        require(kind in {"inactive","secant","direct"},"unknown type")
        if kind=="inactive":
            y,z=map(int,(rival[1],rival[3]))
            values=tuple(4*S-8*v[z]-3*v[y] for v in vertices(groups))
            require(target=="23410" and coeff==values and min(values)>=0,"inactive criterion")
        else:
            allowed=[edges[rival]] if kind=="secant" else ["23410","13420"]
            require(target in allowed and min(coeff)>0,"target or sign")
            positives+=len(coeff)
    for rival in edges:
        visit(rival,"",[(4,0,S),(1,0,S)])
    require(not pending,"orphan terminals")
    print(f"[PASS] {leaves} terminal charts, exhaustive partitions, {positives} positive coefficients, {leaves} exact posterior checks")

if __name__=="__main__":
    try:
        inspect(sys.argv[1])
    except Exception as error:
        print(f"[FAIL] {type(error).__name__} {error}")
        sys.exit(1)
