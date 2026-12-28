from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import winners,joint,Q
def check():
    if not __debug__:raise ValueError('enable assertions')
    count=0
    for C,p in ((Q(101,100),Q(1,20)),(Q(6,5),Q(1,10)),
                (Q(5,4),Q(1,10)),(Q(32,25),Q(1,4))):
        h=1-Q(1,10**6)
        tail=tuple(Q(i,10**12) for i in (1,2,3))
        for x,target in ((Q(1,1000),{4}),(1-Q(2,10**6),{3})):
            a=tuple(v*p for v in (*tail,x,h,1,C))
            orders,value=winners(a,156)
            positions={1+o.index("6") for o in orders}
            assert positions==target,(C,x,positions,orders[:2])
            assert all(joint(a,o)==value for o in orders)
            count+=1
    print('[PASS]',count,'full scans varying only ability four, exact checks on all maximizers')
if __name__=='__main__':check()
