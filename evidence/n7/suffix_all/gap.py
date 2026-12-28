from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(root/'n7/core'),str(root/'n7/single'),str(root)]
from rule import six_orders
from n7.five_last.witnesses import likelihood
if not __debug__:raise RuntimeError('enable assertions')
def K(u,h):return (u+h)/(2+u*(h-u))
def P(u,h):return (u+h)*(2+u*(h-u))/(4*h)
def F(u,h):return (h*h-u*u)*(1-u*u)**2/((2-u*u)**2-u*u*h*h)
def gg(u,b):return max(0,b-u)**2/(4*b)
def upper(u,a,b,c):
 r,s=K(u,a),K(-u,a)
 v=(3+r*r)/4+(r-s)**2/3
 def lost(v):return P(v,c)*gg(K(v,c),b)
 return F(u,a)*v/(4*b) - P(u,a)*lost(r)-P(-u,a)*lost(s)
def children(u,lead,h):
 if abs(u)>=h:
    yield Q(1),u,lead+(1 if u>0 else -1)
 else:
    for i in (-1,1):
        yield P(i*u,h),i*K(i*u,h),lead+i
def score(seq,u,lead,n):
 if n+abs(lead)>=8 or not seq:return abs(u)/2
 return sum(p*score(seq[1:],v,l,n+1) for p,v,l in children(u,lead,seq[0]))
def check(a,b,c,u,m):
 delta=score([a,c,b],u,m,4)-score([c,b],u,m,4)
 g=upper(abs(u),a,b,c) if not m and abs(u)<a else 0
 assert delta<=g,(a,b,c,u,m,delta,g)
 return g
def demo(vals,pref):
 qs=tuple(Q(i,1000)for i in vals)
 a,b,c=qs[:3]
 assert 5*a<=4*c
 tails={''.join(o):likelihood(pref+''.join(o),qs)for o in permutations('012')}
 top,maxv=max(tails.items(),key=lambda it:it[1][0])
 assert top=='021' and len(maxv[1])==7
 runner=max(v[0]for k,v in tails.items()if k!=top)
 six=six_orders(qs[1:],exhaustive=True)
 base=likelihood(pref+'21',qs)[0]
 probs=[(Q(1),Q(0),0)]
 for j in pref:
    probs=[(w*p,v,l)for w,u,m in probs for p,v,l in children(u,m,qs[int(j)])]
 loss=sum(w*check(a,b,c,u,m) for w,u,m in probs if abs(m)<4)
 print('[PASS]',pref,'gap over next suffix',int((maxv[0]-runner)*10**12),'B6',six[0],'headroom',int((six[1]-base-loss)*10**12))
for vals,pref in [((37,51,77,224,269,289,414),'3465'),((25,31,58,171,174,221,240),'3564'),((20,25,40,118,124,146,165),'4563')]:
 demo(vals,pref)
for i in range(1,9):
 for j in range(i+1,10):
  for k in range(j+1,11):
   if 5*i>4*k: continue
   for u in range(-10,11):
    for m in (0,2):
      check(Q(i,11),Q(j,11),Q(k,11),Q(u,11),m)
print('[PASS] all signed grid checks')

a,b,c=Q(98,2000),Q(99,2000),Q(100,2000)
u=Q(-21,2000)
assert score([a,c,b],u,-2,4)-score([c,b],u,-2,4)>Q(15728,10**8)
print('[PASS] counterexample without spacing on a 3:1 history')
