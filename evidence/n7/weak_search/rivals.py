from itertools import permutations,combinations
from sys import argv
known='3456210 2456310 2356410 3456120 3465210 3564210 4563210 3465120'.split()
def all_rivals():
    out=set()
    for o in known:
        for i,j in combinations(range(7),2):
            u=list(o)
            u[i],u[j]=u[j],u[i]
            if u[-1]>u[-2]: u[-1],u[-2]=u[-2],u[-1]
            out.add(''.join(u))
    for p in permutations('0123456'):
        if p[0]<p[1]<p[2] and p[2:4] in (('5','6'),('6','5')) and p[-1]<p[-2]:
            out.add(''.join(p))
    return sorted(out-set(known))
if __name__=='__main__':
    case=int(argv[1])
    if case==0:
        out=[o for o in all_rivals() if o[0] in '01' and o[2:4] in ('56','65')]
    elif case==1:
        out=[o for o in all_rivals() if '0' in o[:4] or '1' in o[:4]]
    elif case==2:
        out=all_rivals()
    elif case==3:
        out=[''.join(p) for p in permutations('0123456') if p[-1]<p[-2] and ('0' in p[:4] or '1' in p[:4])]
    elif case==4:
        out=[''.join(p) for p in permutations('0123456') if p[-1]<p[-2] and '0' not in p[:4] and '1' not in p[:4]]
    for o in out: print(o)
