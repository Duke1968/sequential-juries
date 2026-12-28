from votes import *
from itertools import product
A0='ABCEFGHHHHHHHIFJAAAAAAAAA'
A1='ABCEFGHHHHHHIHFJAAAAAAAAA'
A2='BCEFGHHHHHHHIFJAAAAAAAAAA'
A3='BCEFFGHHHHHHIHJAAAAAAAAAA'
A4='ACEFFGHHHHHHIHJAAABAAAAAA'
eps=2.**-18
tot=hits=qpass=0;best=-1e100
ans=None
for a,b,c,e,(f,g),k in product(range(7,13),range(11,18),range(22,32,2),range(40,64,3),[(61,63),(62,64),(62,63),(63,64)],[7,11,15,19,23,27,36,45,54,58]):
  if b<a:continue
  x=profile([a/64,b/64,c/64,.2,e/64,f/64,g/64,1.,1.+eps,k/64])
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
      best=z;ans=(a,b,c,e,f,g,k,d,q)
      if z>0:print('[FAIL] grid',z,*ans,flush=True)
print('[PASS] grid',tot,hits,qpass,best,*ans,flush=True)
