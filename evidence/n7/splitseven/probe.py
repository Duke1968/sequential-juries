"""Numerical stress tests of the split continuation. Not a proof."""
import numpy as np

def continuation(z,C,c,d,e,t):
 def g(b,v):return np.maximum(0,b-v)**2/(4*b)
 def paths(v,b):
  s=np.minimum(v,b)
  A=2+t*s*(b-s)
  B=2-t*s*(b+s)
  return np.maximum(v,(b+s)/A),(b-s)/B,(b+s)*A/(4*b),(b-s)*B/(4*b)
 def H(v):
  _,l,_,q=paths(v,d)
  return g(d,v)+q*g(e,l)
 def G(k):
  r,s,p,q=paths(k,c)
  return g(c,k)+p*H(r)+q*H(s)
 def F(u):
  D=2-t*u*(C+u)
  k=(C-u)/D
  return u**2+(C-u)*D*G(k)
 def E(v):
  r,s,p,q=paths(v,z)
  return p*F(r)+q*F(s)
 return G,F,E

def samples(rng,n):
 for mode in range(8):
  z,C,c,d,e,t,v,u,k=rng.random((9,n))
  C=2+(C if mode%2==0 else C**8)
  if mode>=2:
   c=1-c**4;d=1-d**4
   if mode<5:e=1-e**4
  if mode==5:c=.2*c
  if mode==6: z=1-z**6
  if mode==7: C=np.full(n,2.);t=1-t**6
  t/=C*C
  v=.0001+.3998*v**(5 if mode==6 else 1)
  u=.7*u
  k=.65+.35*k
  yield (z,C,c,np.maximum(d,e),np.minimum(d,e),t),v,u,k

if __name__=='__main__':
 rng=np.random.default_rng(2601)
 extrema={}
 for row,v,u,k in samples(rng,40000):
  G,F,E=continuation(*row)
  h=1.e-5
  def extreme(name,f,x):
   j=np.argmin(f)
   if name not in extrema or extrema[name][0]>f[j]:
    extrema[name]=f[j],*(a[j] for a in row),x[j]
  for name,func,x,sub in [('G',G,k,0),('F',F,u,2),('E',E,v,0)]:
   a,b,c=func(x-h),func(x),func(x+h)
   extreme(name+'2',(a+c-2*b)/h**2-sub,x)
   slope=(c-a)/(2*h)-sub*x
   if name=='E':slope/=2*x
   extreme(name+'1',slope,x)
 if extrema['E1'][0]<.625-1e-5 or extrema['E2'][0]<-1e-4 or extrema['G2'][0]<-1e-4:
  print('[FAIL] finite differences',extrema)
  raise SystemExit(1)
 print('[PASS] 320000 numerical split probes, minimum sampled slope',round(extrema['E1'][0],6))
