from proposal import np,known,batch,full
from itertools import permutations
def draw(rng,n,kind):
    def u(x=0,y=1,k=1):return rng.uniform(x,y,size=(n,k))
    def ll(x=-6,y=-.5,k=1):return 10**u(x,y,k)
    c=np.where(u()<.6,ll(-4,0),u())
    lo=u(.22,.42)
    if kind&1:
        lo=np.where(u()<.6,u(.01,.9),ll(-3,0))
    sm=lo+np.sort(u(k=3)*ll(-7,-.8),1)
    e=ll(-7,-.5)
    hi=u(.78,.98)
    if kind&2: hi=u(.30,1.)
    top=hi+np.sort(u(k=3)*e,1)
    if kind&4:
        top[:,0:1]=u(.42,.8)
    v=np.c_[sm,top,np.ones(n)]
    if kind&8:
        v[:,3:4]=lo+u()*ll(-6,-.4)
    if kind&16:
        v[:,5:6]=1-ll(-6,-.5)
    return c*np.sort(np.minimum(v,.9999999),1)/np.maximum(1,np.max(v,axis=1,keepdims=True))
def run(seed,n,l):
    rng=np.random.default_rng(seed)
    rivals=['3564120','4563120','3465021','3564021','4563021','2456130','2356140','2465310','2465130','2365410','2365140','1456320','1356420','1456230','1356240','4562310','4563120','3456021','3562410','3562140','2564310','2564130','3462510','3462150']
    rivals=list(dict.fromkeys(rivals))
    rows=0
    f=open(f'.build/cluster{seed}.hits','w')
    p=0
    for h in range(l):
        a=draw(rng,n,h%32)
        a=a[(np.diff(a)>0).all(1)]
        rows+=len(a)
        data=batch(a,known+rivals)
        diff=data[:,len(known):]-data[:,:len(known)].max(1)[:,None]
        idx=np.nonzero(diff.max(1)>1e-13)[0]
        if len(idx):
           b=a[idx[np.argsort(-diff[idx].max(1))[:30]]]
           o,v=full(b)
           for i in range(len(o)):
                print(o[i,0],v[i,0]-v[i,1],*b[i],file=f,flush=True)
                p+=1
    print('[PASS]',rows,'clustered profiles',len(rivals),'rivals',p,'excesses')
if __name__=='__main__':run(222,10000,450)
