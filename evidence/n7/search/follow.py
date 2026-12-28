"""Perturb the exact witnesses and screen for further candidates."""
from corner import *
known.append('4563210')
def random_walk(anchors,rng,n):
    b=anchors[rng.integers(len(anchors),size=n)]
    z=rng.normal(size=b.shape)
    def rr(low=-6,high=-.6):return 10**rng.uniform(low,high,size=(n,1))
    y=np.sort(b[:,:3]*np.exp(rng.normal(size=(n,3))*rr(-2,0)+rng.normal(size=(n,1))*rr(-2,0)),axis=1)
    big=np.sort(b[:,3:6]*np.exp(z[:,3:6]*rr(-6,-1.3)),axis=1)
    c=b[:,6:]*np.exp(z[:,6:]*rr(-5,-.5))
    v=np.c_[y,big,c]
    v*=np.exp(rng.normal(size=(n,1))*rr(-4,1))
    return v[(np.diff(v)>0).all(1)&(v[:,6]<1)&(v[:,6]>1e-4)]
def run(seed,count):
    with open('witnesses.csv') as f:
        anchors=[np.array(row[2:],float)/int(row[1]) for row in list(csv.reader(f))[1:8]]
    rng=np.random.default_rng(seed)
    b=np.array(anchors)
    trials=list(dict.fromkeys(known+[o for o in family() if o[0]<o[1] and o[0]<o[2]]+[o for o in rivals(known) if o[0]<o[1]<o[2]]))
    f=open(f'.build/follow{seed}.txt','w')
    found={};n=0
    for i in range(count):
        v=random_walk(b,rng,3000)
        n+=len(v)
        test=batch(v,trials)
        g=test[:,len(known):].max(1)-test[:,:len(known)].max(1)
        chosen=np.nonzero(g>1e-13)[0]
        if not len(chosen):continue
        k=chosen[np.argsort(-g[chosen])[:28]]
        winners,vals=full(v[k])
        for x,(o,r),(best,second) in zip(v[k],winners,vals):
            if o not in known and best-second>found.get(o,1e-13):
                found[o]=best-second; print(o,r,best-second,*x,file=f,flush=True)
    print('[PASS] perturbed witness search',n,'vectors',len(trials),'competitors',len(found),'new')
if __name__=='__main__':run(int(sys.argv[1]),int(sys.argv[2]))
