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


N=10
x=np.array([.139285,.186629,.360219,.19,.71916,.96321,.99586,1.,1.00001,.99])
for w in ['ABCEFGGHHHHHHIF'+'A'*i for i in [3,5,8,10]]+['ACEFFGGHHHHHIHAAABAAAAAAA']:
 old=lib;v,g,_=score(w,x)
 lib=ct.CDLL('./sl25.so');lib.score.argtypes=old.score.argtypes;lib.score.restype=old.score.restype
 u,h,_=score(w,x)
 lib=old;d=max(abs(v-u),max(abs(g-h)))
 print('[PASS]' if d<1e-11 else '[FAIL]',w,d)

