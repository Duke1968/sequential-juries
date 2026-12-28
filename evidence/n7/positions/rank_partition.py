"""Count disjoint exclusions in the one-weak and two-weak rank proofs."""
from itertools import permutations
from collections import Counter
if not __debug__:
 raise RuntimeError('assertions disabled')

count=Counter()
words=set()
for a,b,c,h in permutations('2345'):
 if a<b:
  for r in [h+'10','1'+h+'0']:
   if r[0]=='1': count['late']+=1
   elif b>c: count['middle']+=1
   elif h>c: count['promotion']+=1
   else: words.add(a+b+c+'6'+r)
 for r in [h+'10','1'+h+'0','0'+h+'1']:
  if r[0]!=h:count['sixth']+=1
  elif a>b:count['reversal']+=1
  elif a<b<c and a<h:count['top']+=1
  elif b>c and min(a,c)<h:count['down']+=1
  else:words.add(a+b+'6'+c+r)
assert words==set('2356410 2456310 3456210 3465210 3564210 4563210'.split())
assert [count[j] for j in ('late','middle','promotion','sixth','reversal','top','down')]==[12,8,1,48,12,3,6]
print('[PASS] q=2 disjoint 96-way partition, six representatives')
for strong in (2,3):
 seen=Counter()
 for p in permutations('012345'):
  x,y,z,c,d,e=p
  if y=='0' or z=='0' or d<e or (strong==3 and c<e):continue
  if x=='0':seen['weak first']+=1
  elif c=='0':seen['weak fifth']+=1
  elif x>y:seen['opening']+=1
  else:
   assert e=='0'
   seen['kept']+=1
 assert tuple(seen[k] for k in ('weak first','weak fifth','opening','kept'))==((60,60,60,60) if strong==2 else (40,0,60,60))
print('[PASS] q=1 disjoint 400-way partition, 120 representatives')
