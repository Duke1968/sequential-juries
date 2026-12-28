"""Draw weak abilities around live posterior magnitudes of the four strongest."""
from proposal import np,known,batch,full
from itertools import permutations
def prefixes(n,rng,s,mode):
    def un():return rng.random((n,1))
    def sm():return 10**(-7+6*un())
    y=.54+.445*un()
    H=np.sort(y+sm()*rng.random((n,3)),1)
    if mode%3==0:H=np.sort(.45+.55*rng.random((n,3)),1)
    if mode%3==1:H[:,0]=(.4+(y-.4)*un())[:,0]
    H=np.minimum(H,.99999)
    z=np.c_[H,np.ones(n)]
    t=np.where(un()<.4,10**(-3+3*un()),un())
    a,b,c,d=[z[:,int(i)-3:int(i)-2] for i in s]
    v=a/2
    for w in (b,c,d):
        x=np.concatenate([v,-v],axis=1)
        m=(x+w)/(2+t*t*x*(w-x))
        v=np.where(np.abs(x)<w,m,np.where(x>=w,x,10))
    v[:,0]=10 # unanimity through 4
    v=np.sort(v,1)
    x=v[np.arange(n),rng.integers(0,2+mode%3,size=n)][:,None]
    e1=sm()
    e2=np.where(un()<.6,sm(),un())
    r=np.where(un()<.3,un()*.6+1,1+e1*(un()-.2))
    low=np.sort(x*(r+e2*rng.normal(size=(n,3))),1)
    A=np.c_[low,z]*t
    return A[(A[:,0]>0)&(np.diff(A)>0).all(1)]
def run(seed,loops,count):
    rng=np.random.default_rng(seed)
    orders=[h+g for h in ('3456','3465','3564','4563') for g in ('210','120','021') if h+g not in known]
    orders+=['2465310','2465130','1456320','2456130','2356140','1365420','2564310','2564130','2365410','2365140','2365410','2563410','2456031','1356420','2456310','3546210']
    orders=[o for o in dict.fromkeys(orders) if o not in known]
    f=open(f'.build/onset{seed}.hits','w')
    rows=0;nh=0
    for i in range(loops):
        s=['3456','3465','3564','4563'][i%4]
        a=prefixes(count,rng,s,i)
        if not len(a):continue
        rows+=len(a)
        d=batch(a,known+orders)
        gap=d[:,len(known):].max(1)-d[:,:len(known)].max(1)
        ix=np.nonzero(gap>1e-13)[0]
        if len(ix):
            w=a[ix[np.argsort(-gap[ix])[:10]]]
            top,v=full(w)
            for j in range(len(w)):
                print(top[j,0],*v[j],*w[j],file=f,flush=True)
                nh+=1
    print('[PASS] onset',rows,'vectors',len(orders),'rivals',nh,'numerical excesses')
if __name__=='__main__':run(71,1200,7000)
