"""Independent bisection and exact path enumeration for the separated regions."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys
if len(sys.argv)>1:
    folder=Path(sys.argv[1])
else:
    folder=Path(__file__).resolve().parent
TABLE={}
with (folder/"regions.md").open() as summary:
    for line in summary:
        if line.startswith("| $n$"):
            cols=[int(c.strip().strip("$").split("=")[-1]) for c in line.split("|")[2:-1]]
        if len(line)>1 and line[0]=="|" and line[1].isdigit():
            cells=line.split("|")
            k=(int(cells[1])-1)//2
            TABLE[k]=[(b,int(j)) for b,j in zip(cols,cells[2:-1],strict=True) if j.strip()]
        if len(TABLE)==4:break
assert sorted(TABLE)==[4,5,6,7] and sum(map(len,TABLE.values()))==30
@lru_cache(maxsize=250000)
def paths(v,seq):
    if not seq:return v
    h=seq[0]; tail=seq[1:]
    if v>=h:return paths(v,tail)
    x=(h+v)/2;y=(h-v)/2
    return (x*paths(x,tail)+y*paths(y,tail))/h
def certificate(k,b,h):
    m=1/b
    queue=[(F(0),F(1),F(0),h)]
    total=0
    smallest=F(10)
    while queue:
        total+=1
        assert total<100000
        l,r,a,c=queue.pop()
        p=F(1);v=l
        for j in range(k):
            p*=max(F(1,2),v)
            v=2*v-1
        # Lower benchmark m G derived separately by the two moment identities
        base=F(1,8)+m*m/2+a*a*(3-b*b)/32
        # After leader B appears second, append all weak voters directly after B
        x=c*r
        before=paths(x,(m,F(1))+(c,)*(k-2))
        D=base-m*(p*x+(1-p)*before)
        if l<=(1+c)/2:
            # B first. Exact path difference isolates the possible tail gain
            u=min(r,(1+c)/2)
            gain=paths(u,(m,)+(c,)*(k-1))-paths(u,(m,))
            D=min(D,p*(base-m*u)-(1-p)*m*gain)
        if D>0:
            smallest=min(smallest,D)
            continue
        if r-l>c-a:
            mid=(l+r)/2
            queue.extend([(l,mid,a,c),(mid,r,a,c)])
        else:
            mid=(a+c)/2
            queue.extend([(l,r,a,mid),(l,r,mid,c)])
    return total,smallest
N=0;P=0
for k,row in TABLE.items():
    for b,h in row:
        count,slack=certificate(k,F(b,100),F(h,100))
        assert slack>0
        N+=count;P+=1
print('[PASS] %d independent exact path checks by adaptive bisection, %d visited boxes'%(P,N))
