"""A fixed panel of six strong voters with five changes in the unique optimizer."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'three'))
from weakest import pieces
from exact import winners,joint

S=tuple(Q(j,10**6) for j in (408881,417452,437863,438177,458592,745212))
L,R='2456310','3456210'
CUTS=(1316496,2849937,9611765,35777310,36047229)
def diff(f,g):return tuple(x-y for x,y in zip(f,g))
def val(f,x):return (f[0]*x+f[1])*x+f[2]

def positive(f,lo,hi):
    # Strict on the interior, including every positive left junction.
    a,b,c=f
    if lo==0 and (c or b<=0):return False
    if lo and val(f,lo)<=0:return False
    if val(f,hi)<0:return False
    if a>0 and lo<-b/(2*a)<hi and 4*a*c-b*b<=0:return False
    return True

def certify():
    if not __debug__:raise RuntimeError('enable assertions')
    assert 8*S[-1]==13*S[-2]
    def k(v,u):return (u+v)/(2+v*(u-v))
    for order in (L,R):
        x,y,p,c,f,g=(S[int(j)-1] for j in order[:6])
        r=k(-k(k(-x/2,y),p),c)
        assert 0<r<f and k(r,f)<g
    roots=[]
    cells=list(pieces(S))
    assert len(cells)==33 and cells[0][0]==0 and cells[-1][1]==S[0]
    last=0
    for lo,hi,table in cells:
        assert lo==last<hi
        last=hi
        for o in ('3456120','2356410'):
            for win in (L,R):
                assert positive(diff(table[win],table[o]),lo,hi),(lo,win,o)
        f=diff(table[L],table[R])
        left=val(f,lo) if lo else f[1]
        right=val(f,hi)
        assert left and right
        if lo==0:assert f[2]==0
        if left*right<0:
            q=CUTS[len(roots)]
            v,w=Q(q,10**8),Q(q+1,10**8)
            assert lo<v<w<hi and val(f,v)*left>0 and val(f,w)*right>0
            assert left*(-1)**len(roots)>0
            roots.append((v,w,f))
        else:
            assert positive(f if left>0 else tuple(-u for u in f),lo,hi)
    assert len(roots)==5
    for i,num in enumerate((1,250,588,2391,3591,4088)):
        row=(Q(num,10000),)+S
        name=(L,R)[i%2]
        assert winners(row)==((name,),joint(row,name)),row
    print('[PASS] 33 quadratic pieces, 5 isolated roots, strict tie tests, 6 global scans')
    return roots

if __name__=='__main__':
    try:certify()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        raise SystemExit(1)
