import sys,numpy as np,ctypes as ct
from scipy.optimize import minimize
lib=ct.CDLL('./tail25.so')
ptr=ct.POINTER(ct.c_double)
lib.score.argtypes=[ct.c_char_p,ptr,ptr,ct.c_double]
lib.score.restype=ct.c_double
def score(w,x,d=0):
    g=np.zeros(32)
    v=lib.score(w.encode(),x.ctypes.data_as(ptr),g.ctypes.data_as(ptr),d)
    return v,g[:N],g[31]


from scipy.stats import qmc
import heapq
N=10
rng=qmc.Sobol(d=7,seed=7731)
W='ABCEFGHHHHHHHIFAAAAAAAAAA'
L='ABCEFGHHHHHHIHFAAAAAAAAAA'
B='BCEFGHHHHHHHIFAAAAAAAAAAA'
P='ACEFFGHHHHHHIHAAABAAAAAAA'
R='BCEFFGHHHHHHIHAAAAAAAAAAA'
best=[]
ng=0;npb=0;npa=0
for i,(u,w,z,e,f,h,c) in enumerate(rng.random_base2(14)):
 a=.03+.21*u
 b=a+(.40-a)*w
 d=b+(.62-b)*z
 m=d+(1-d)*e
 y=max(m,.89+.11*f)
 x=np.array([a,b,d,.19,m,y,y+(1-y)*h,1.,1.+.03*c,.99])
 v,g,_=score(W,x);l,_,_=score(L,x)
 D=(v-l)/(.03*c)
 if D>0:ng+=1
 if D>=-.00585:
    q=v-score(B,x)[0]
    if q>0 and D>0:npb+=1
    q=min(q,v-score(P,x)[0],v-score(R,x)[0])
    if q>0 and D>0:npa+=1
    vmin=min(q/.001,D)
    if len(best)<12 or vmin>best[0][0]:
       heapq.heappush(best,(vmin,D,q,*x))
       if len(best)>12:heapq.heappop(best)
 if i%4096==4095:
    print('[PASS]',i+1,ng,npb,npa,max(best),flush=True)
for y in sorted(best,reverse=True):
    print('[FAIL]' if y[0]>0 else '[PASS]','final',*y)

