from probe import *
import itertools
from hunt import rivals
known=['3456210','2456310','2356410','3465210','3456120','3564210']
def propose(n,rng):
 d=rng.uniform(.70,.96,(n,1))
 e=10**rng.uniform(-6,-.9,(n,1))
 big=np.sort(d+e*rng.uniform(-.3,.3,(n,3)),axis=1)
 small=np.sort(10**rng.uniform(-3,-.2,(n,1))*rng.uniform(0,1,(n,3)),axis=1)
 # occasional clusters of small entries
 h=n//2
 small[:h]=np.sort(small[:h,1:2]*(1+10**rng.uniform(-6,-.1,(h,1))*rng.random((h,3))),axis=1)
 scale=10**rng.uniform(-4,0,(n,1))
 return np.c_[small,big,np.ones(n)]*scale
def family():
 out=[]
 for p in itertools.permutations('3456'):
    for q in itertools.permutations('012'):
        if q[1]>q[2]:
            o=''.join(p+q)
            if o not in known:out.append(o)
 return out
def test(seed,batches):
    rng=np.random.default_rng(seed)
    targets=[o for o in family() if o[0]<o[1] and o[0]<o[2]]
    found={}
    f=open(f'.build/corners{seed}.txt','w')
    for j in range(batches):
        a=propose(3000,rng)
        val=batch(a,known+targets)
        score=val[:,len(known):]-val[:,:len(known)].max(1,keepdims=True)
        k=np.nonzero(score.max(1)>1e-13)[0]
        if len(k):
            chosen=a[k[np.argsort(-score.max(1)[k])[:45]]]
            order,v=full(chosen)
            for x,(o,r),(b,s) in zip(chosen,order,v):
                if o not in known and b-s>found.get(o,1e-13):
                    found[o]=b-s
                    print(o,r,b-s,*x,file=f,flush=True)
    print('[PASS] corner scan',seed,3000*batches,len(targets),'competitors',len(found),'new candidate winners')
if __name__=='__main__':test(int(sys.argv[1]),int(sys.argv[2]))
