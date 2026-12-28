"""Exact small-tail selection even with tied benchmarks or copying thresholds."""
from itertools import permutations
from verify import walk,K,Q
from exact import rho,winners,joint
import sys
def solve(inputs):
    a=tuple(map(Q,inputs))
    if len(a)!=7 or not all(u<v for u,v in zip((0,)+a,a+(1,))):
        raise ValueError('seven strictly ordered abilities required')
    e=a[2]
    eta=sum(a[:3])/4
    L=1/(1-a[-1]**2)**2
    perm={''.join(o):tuple(a[int(i)] for i in o) for o in permutations('3456')}
    values={o:walk(t)[0] for o,t in perm.items()}
    largest=max(values.values())
    tops=[o for o in perm if values[o]==largest]
    if any(v+eta>=largest for v in values.values() if v<largest):return None
    late=[];early=[]
    for name in tops:
        x,y,z,b=perm[name]
        if not x<y<z:raise AssertionError('four-vote rotation',name)
        q=K(x/2,y); U=K(q,z); t=K(-K(-x/2,y),z)
        # Check the least possible posterior after T at zero initial bias.
        states=[Q(0)]
        for h in perm[name]:
            states=[s for u in states for s in ([u] if h<=u else [K(u,h),K(-u,h)])]
        if e>=min(states):return None
        if b>U:
            if eta>=max(b-U-e,0)**2/(32*b):return None
            late.extend(name+''.join(o) for o in permutations('012'))
        else:
            _,slack=walk((x,y,z))
            if 2*L**4*e>=min(slack,b-t):return None
            if eta>=max(z-q-e,0)**2/(32*z):return None
            early.extend(i+name+''.join(j for j in '210' if i!=j) for i in '012')
    if not early:
        return tuple(sorted(late)),Q(1,2)+largest
    scores={o:rho(a,o) for o in early}
    best=max(scores.values())
    opt=[]
    for o,y in scores.items():
        if y<best:continue
        opt.append(o)
        other=o[:5]+o[6]+o[5]
        if rho(a,other)==best:opt.append(other)
    return tuple(sorted(opt)),best

def check():
    from verify import examples
    if not __debug__: raise ValueError('enable assertions')
    fixed=[tuple(Q(i,d) for i in seq) for _,seq,d in examples+[
        ('3456',(6,7,8,10),11),('3465',(22,23,24,25),85),
        ('3564',(104,105,106,118),1237),('4563',(1076,1077,1088,1367),4222)]]
    for raw,d in [((106,118,125),2629),((59,64,81),2871)]:
        x,y,z=[Q(k,d) for k in raw]
        b=K(K(x/2,y),z)
        fixed.append(tuple(sorted((x,y,z,b))))
    for top in fixed:
        a=tuple(Q(i,10**12) for i in [1,2,3])+top
        found=solve(a)
        assert found is not None,top
        orders,score=winners(a)
        assert (orders,score)==found,(top,orders,found[0])
        assert all(joint(a,o)==score for o in orders)
        if top in fixed[-2:]:
            r=orders[0][1:5]
            x,y,z,b=[a[int(i)] for i in r]
            assert K(K(x/2,y),z)==b,(top,r)
            print('[PASS] threshold equality',r,'global optimum',orders)
    print('[PASS]',len(fixed),'full small-tail scans including exact copying thresholds')
if __name__=='__main__':
    try:check()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
