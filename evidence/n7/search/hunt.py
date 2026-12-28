"""Adversarial proposal search. Every new witness must survive all 5,040 orders."""
import itertools
from probe import np,batch,full
import sys
def rivals(known):
    candidates=['1456320','3546210','4356210','2546310','2465310','1356420','2346510','2365410','3256410','3465120','3456021','2456130','2356140']
    for i in known:
        for h,k in itertools.combinations(range(7),2):
            m=list(i);m[h],m[k]=m[k],m[h]
            if m[-1]<m[-2]: candidates.append(''.join(m))
    for p in itertools.permutations('123456'):
        if p[2:4] in [('5','6'),('6','5')]: candidates.append(''.join(p)+'0')
    return [k for k in dict.fromkeys(candidates) if k not in known]
def draw(g):
    lg=np.exp(np.clip(g[:,:7],-13,4)).cumsum(1)
    scale=np.clip(g[:,7:],.0005,.9999995)
    return lg/lg[:,-1:]*scale
def hunt(o,other,rng,n=90,k=200):
    """Differential evolution with a population restart and geometry-aware sampling."""
    ords=[o]+other
    pop=rng.normal(size=(k,8))*rng.uniform(.5,3,size=(k,1));pop[:,7]=rng.random(k)
    def evaluate(g):
        a=draw(g)
        vals=batch(a,ords)
        return vals[:,0]-vals[:,1:].max(1)
    sc=evaluate(pop)
    found={}
    for j in range(n):
        ib=np.argsort(-sc)
        x=pop[rng.integers(k,size=k)]
        y=pop[rng.integers(k,size=k)]
        best=pop[ib[rng.integers(k//5,size=k)]]
        factor=rng.uniform(.3,1.,size=(k,1))
        trial=pop+factor*(best-pop+x-y)
        trial=np.where(rng.random((k,8)) < rng.uniform(.3,.95,size=(k,1)),trial,pop)
        trial[:4,:]=rng.normal(size=(4,8));trial[:4,7]=rng.random(4)
        trial=np.clip(trial,-13,4)
        ns=evaluate(trial);ok=ns>sc
        pop[ok]=trial[ok];sc[ok]=ns[ok]
        if sc.max()>1e-13 and (j%20==0 or j==n-1):
            a=draw(pop[[sc.argmax()]])
            leader,v=full(a)
            b,c=list(leader[0]); gap=v[0,0]-v[0,1]
            if gap>1e-13 and b not in other:
                if b not in found or gap>found[b][0]:found[b]=(float(gap),a[0].copy())
            elif b not in other and b!=o:
                other=other+[b];ords=[o]+other
                sc=evaluate(pop)
    return found,float(sc.max()),draw(pop[[sc.argmax()]])[0]
if __name__=='__main__':
    known=['3456210','2456310','2356410','3465210','3456120']
    candidates=rivals(known)
    seed=int(sys.argv[1])
    f=open(f'.build/rivals{seed}.txt','w');h=open(f'.build/hits{seed}.txt','w')
    for i,o in enumerate(candidates):
        if o in known:continue
        rng=np.random.default_rng(seed*10000+i)
        found,s,a=hunt(o,known,rng,115,240)
        print(o,s,*a,file=f,flush=True)
        for winner,(gap,b) in found.items():
            if winner not in known:
                print(winner,gap,*b,file=h,flush=True)
                known.append(winner)
    print('[PASS] adversarial search complete',seed,len(candidates),'orders considered')
