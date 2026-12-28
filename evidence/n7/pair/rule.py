"""Exact five-strong-voter rule. Standard library only."""
from fractions import Fraction as Q
from itertools import permutations

def tree(sequence):
    """Return V3, V4, minimum live or terminal magnitude, critical histories."""
    v3 = v4 = Q(1, 2)
    m = Q(1)
    critical = []
    # Reflect first ballot to +. Test every continuation with positive mass.
    states = [('', Q(0), Q(1))]
    for h in sequence:
        children = []
        for history, v, mass in states:
            count = max(history.count('+'), history.count('-'))
            if history:
                m = min(m, abs(v))
            if count == 4:
                continue
            if abs(v) >= h:
                children.append((history+('+' if v>0 else '-'),v,mass))
                continue
            inc = mass*(h-abs(v))**2/(4*h)
            v4 += inc
            if count < 3:
                v3 += inc
            if not history:
                children.append(('+', h/2, mass))
                continue
            critical.append(history)
            for sign, label in [(1,'+'),(-1,'-')]:
                w = sign*v
                d = 2+w*(h-w)
                children.append((history+label,sign*(h+w)/d,mass*(h+w)*d/(4*h)))
        states = children
    return v3,v4,min([m]+[abs(v) for _,v,_ in states]),critical

def constants(strong):
    data = {''.join(p):tree([strong[int(j)-2] for j in p])
            for p in permutations('23456')}
    b3 = max(t[0] for t in data.values())
    b4 = max(t[1] for t in data.values())
    m = min(t[2] for t in data.values())
    L = Q(1,2) + sum(Q(3,8)/v for v in strong)
    return b3,b4,m,L,{o:t[3] for o,t in data.items() if t[1]==b4}

def solve(inputs):
    """Return all optimum orders and exact value, or None outside the regime."""
    a=tuple(map(Q,inputs))
    if len(a)!=7 or not all(s<t for s,t in zip((0,)+a,a+(1,))):
        raise ValueError('expected seven strictly increasing abilities')
    b3,b4,m,L,tops=constants(a[2:])
    if a[1]>m or L*(a[0]+a[1])>=b4-b3:
        return None
    winners=[]
    for o,critical in tops.items():
        # i,j are numbers of strong votes preceding the two insertions.
        for i in range(1,6):
            for j in range(i,6):
                for path in critical:
                    expanded=path+''.join(path[l-1] for l in (i,j) if l<=len(path))
                    if max(expanded.count('+'),expanded.count('-'))>=4:
                        break
                else:
                    winners.extend(o[:i]+u+o[i:j]+v+o[j:] for u,v in ('01','10'))
    return tuple(sorted(winners)),b4
