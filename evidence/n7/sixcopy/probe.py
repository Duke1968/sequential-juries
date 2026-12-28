"""Numerical checks for an allocation proof. Does not certify the theorem."""
import numpy as np
rng=np.random.default_rng(15411)
n=200000
x=rng.random(n);y=np.ones(n);t=.25*rng.random(n)
# Include the limiting profiles, including T=0, equality at the two copying thresholds.
x[:16]=np.tile([0.,.4,2/3,1.],4); t[:16]=np.repeat([0.,.25],8)
m=(y-x/2)/(2-t*x/2*(y+x/2))
r=(y+x/2)/(2+t*x/2*(y-x/2))
z=m+(r-m)*rng.random(n)
for j in (0,8): z[j:j+4]=m[j:j+4]; z[j+4:j+8]=r[j+4:j+8]
K=lambda u,b:(u+b)/(2+t*u*(b-u))
P=lambda u,b:(u+b)*(2+t*u*(b-u))/(4*b)
def post(x,z,y):
 u=x/2
 m=K(-u,z); k=K(u,z); p=P(u,z)
 return np.array([np.maximum(k,K(k,y)),K(m,y),K(-m,y),np.where(k<y,K(-k,y),0)]),np.array([p*np.minimum(P(k,y),1),(1-p)*P(m,y),(1-p)*P(-m,y),np.where(k<y,p*P(-k,y),0)])
U,q=post(np.minimum(x,z),np.maximum(x,z),y)
V,p=post(x,y,z)
A,B,E,D=V;R,L,M,N=U
def integrals(a):
 return np.sum(q[1:]*np.maximum(0,U[1:]-a)-p[1:]*np.maximum(0,V[1:]-a),axis=0)-np.maximum(0,p[0]*(A-a)-q[0]*(R-a))
if __name__=='__main__':
 for f in [p[0]-q[0], np.sum(U*U*q-V*V*p,axis=0)/2-q[-1]*N**2/16,integrals(0.),integrals(N),integrals(M),L-B,q[0]*(R-L)-p[0]*(A-L)]:
  if not np.all(f>0):
   j=np.argmin(f)
   print('[FAIL] diagnostic',f[j],*[a[j] for a in (x,z,t)])
   raise SystemExit(1)
 print('[PASS]',n,'opening diagnostics, including equality at copying thresholds')
