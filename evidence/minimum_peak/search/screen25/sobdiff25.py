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
rng=qmc.Sobol(d=7,seed=8499)
W='ABCEFGHHHHHHHIFDDDDDDDDDD'
L='ABCEFGHHHHHHIHFDDDDDDDDDD'
B='BCEFGHHHHHHHIFDDDADDDDDDD'
P='ACEFFGHHHHHHIHDDDBDDDDDDD'
R='BCEFFGHHHHHHIHDDDADDDDDDD'
best=[]
ng=0;npb=0;npa=0
for i,(u,w,z,e,f,h,c) in enumerate(rng.random_base2(14)):
 a=.001+.31*u
 b=.085+.31*w
 d=b+(.71-b)*z
 m=d+(1-d)*e
 y=max(m,.82+.18*f)
 x=np.array([a,b,d,.04+.31*c,m,y,y+(1-y)*h,1.,1.,.99])
 v,g,_=score(W,x);_,l,_=score(L,x)
 D=g[8]-l[8]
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

