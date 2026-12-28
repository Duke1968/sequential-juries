import numpy as np
import sys
cnt=int(sys.argv[1])
r=np.random.default_rng(777333)
def draw():
 while True:
    a=np.sort(r.random(7))
    yield a
    yield np.sort(r.uniform(.4,.75,7))*r.uniform(.1,1.32)
    yield 1-(1-a)**3
    yield a**3
    yield np.sort(.5+.1*r.normal(size=7))*r.uniform(.2,1.25)
    yield np.sort(r.uniform(.7,1,7))*r.random()
    yield np.sort(r.uniform(.65,1,7))
    yield a*r.random()**5
    x=np.sort(r.random(6))
    k=r.integers(1,7)
    x[:k]=x[k-1]*(1-r.random(k)*10**(-r.uniform(1,5)))
    yield np.r_[np.sort(x),1]*r.random()
    yield np.r_[np.sort([.5+(r.random()-.5)*1e-4,*r.random(5)]),1]*r.random()
    yield np.r_[np.sort([.5+(r.random()-.5)*.25,*r.random(5)*.4]),1]*r.random()
    p=r.uniform(.25,.85); eps=10**r.uniform(-6,-1)
    n=r.integers(1,7)
    yield np.r_[np.sort(np.r_[p+eps*r.random(n),r.random(6-n)]),1]*r.random()
for v in draw():
 a=np.rint(v*1e9).astype(int)
 if not (a[0]>0 and (np.diff(a)>0).all() and a[-1]<10**9):continue
 print(*(f'{x/1e9:.9f}' for x in a))
 cnt-=1
 if cnt<=0:break
