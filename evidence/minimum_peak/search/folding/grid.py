from votes import *
from itertools import product
A0='ABCEFGHHHHHHHIFAAAAAAAAAA'
A1='ABCEFGHHHHHHIHFAAAAAAAAAA'
A2='BCEFGHHHHHHHIFAAAAAAAAAAA'
A3='BCEFFGHHHHHHIHAAAAAAAAAAA'
A4='ACEFFGHHHHHHIHAAABAAAAAAA'
eps=2.**-18
tot=hits=qpass=0;best=-1e100
ans=None
for a,b,c,e,(f,g) in product(range(6,15),range(10,20),range(20,32),range(36,64,2),[(60,63),(61,62),(61,64),(62,63),(62,64),(63,64)]):
  if b<a:continue
  x=profile([a/64,b/64,c/64,.2,e/64,f/64,g/64,1.,1.+eps])
  u,h=run(A0,x)
  tot+=1
  v=run(A1,x)[0]
  d=1e3*(u-v)/eps
  hits+=int(d>0)
  if d<best:continue
  q=1e6*(u-run(A2,x)[0])
  qpass+=int(min(d,q)>0)
  if q<best:continue
  z=min(d,q,1e6*(u-run(A3,x)[0]),1e6*(u-run(A4,x)[0]))
  if z>best:
      best=z;ans=(a,b,c,e,f,g,d,q)
      if z>0:print('[FAIL] grid',z,*ans,flush=True)
print('[PASS] grid',tot,hits,qpass,best,*ans,flush=True)
