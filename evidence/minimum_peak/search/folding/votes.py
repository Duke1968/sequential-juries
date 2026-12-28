import sys,ctypes as ct,numpy as np
from scipy.optimize import minimize
from scipy.stats import qmc
lib=ct.CDLL('./dp.so')
ptr=ct.POINTER(ct.c_double)
lib.score.argtypes=[ct.c_char_p,ptr,ptr,ct.c_double,ct.c_int,ct.c_int,ct.c_int]
lib.score.restype=ct.c_double
def run(w,x,d=0.,i=13,j=12,fast=True):
    g=np.zeros(60)
    v=lib.score(w.encode(),x.ctypes.data_as(ptr),g.ctypes.data_as(ptr),d,i,j,fast)
    return v,g
base='ABCEFGHHHHHHHIFAAAAAAAAAA'
ex='ABCEHHHHHHHHHIKLJAAAAAAAA'
def profile(q,T=0.):
    x=np.ones(27)
    x[:len(q)]=q
    x[26]=T
    return x
xb=profile([.1625831678,.2172734022,.4027666547,.19,.745800812,.964295633,.98546658,1.,1.,.96429563,.23,.36])
xe=profile([16/64,18/64,31/64,.18,56/64,1.,1.,1.,1.,50/64,59/64,53/64])

if __name__=='__main__':
 import time
 rng=np.random.default_rng(91)
 for w,x in [(base,xb.copy()),(ex,xe.copy())]+[('ABCEFGHHHHHHHIFJKLMNOPQRS',profile(rng.uniform(.07,.999,size=20)))for i in range(4)]:
   v,g=run(w,x)
   u,h=run(w,x,fast=False)
   print('[PASS]' if abs(u-v)<1e-10 and np.max(abs(g-h))<1e-7 else '[FAIL]',w,v,u-v,np.max(abs(g-h)),g[27],flush=True)
   a=time.time()
   for _ in range(400):run(w,x)
   print('[PASS] usec',2500*(time.time()-a),flush=True)
