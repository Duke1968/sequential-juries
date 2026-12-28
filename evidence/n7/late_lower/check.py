from fractions import Fraction as Q
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"core"))
from exact import abilities,root,advance,rho,joint
def through(a,n=5):
    b=abilities(a)
    st=root(b[3]);w=Q(1,2)+a[3]/4
    for j,index in enumerate([4,5,6,2,1,0][:n-1],2):
        st,g=advance(st,b[index],j)
        w+=g
    return w
def test():
    if not __debug__: raise RuntimeError("enable assertions")
    count=0
    for C in (Q(6,5),Q(39,32),Q(5,4)):
        for row in ((99995,99996,99997,99998,99999,100000),
                    (890,895,900,920,990,1000),
                    (540,550,575,790,805,810),
                    (7,9,11,13,15,16)):
            for scale in (Q(1,100),Q(999,1000)/C):
                a=tuple(Q(k,row[-1])*scale for k in row)+(C*scale,)
                base=through(a)
                full=joint(a,'3456210')
                for order in ('1234560','5432160','2345160','5432106','0123456'):
                    assert rho(a,order)==joint(a,order)<base<=full,(a,order)
                    count+=1
                for order in ('2345610','1543620','0123645'):
                    assert rho(a,order)==joint(a,order)<full,(a,order)
                    count+=1
    row=(99995,99996,99997,99998,99999,100000)
    for top,order in ((120000,'2345610'),(115000,'1234560')):
        a=tuple(Q(k,10**7) for k in row+(top,))
        assert through(a)<joint(a,order)==rho(a,order)<through(a,6)
    print(f'[PASS] {count} exact comparisons, two strict obstructions to the five-ballot estimate')


if __name__=="__main__":
    try:
        test()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:320])
        raise SystemExit(1)
