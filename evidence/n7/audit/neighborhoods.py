"""Check the eight published closed neighborhoods by independent likelihoods."""
import csv
import io
import hashlib
from pathlib import Path
from fractions import Fraction as F
from zipfile import ZipFile
import sympy as S
from likelihood import exhaustive, check

ROOT=Path(__file__).resolve().parents[2]
EXPECTED=dict(zip('3456210 2456310 2356410 3456120 3465210 3564210 4563210 3465120'.split(),
                  map(F,'1e-6 8e-8 1e-7 7e-9 1e-9 3e-10 1e-13 8e-12'.split())))

def slopes():
    v,b=S.symbols('v b')
    D=2+v*(b-v)
    P=(b+v)*D/(4*b)
    r=(b+v)/D
    u=r.subs(v,-v)
    s=(2-v*v)**2-b*b*v*v
    for f in (P*r-(1-P)*u-v,
              4*b*P.diff(v)-2-b*b+3*v*v,
              4*b*b*P.diff(b)+v*(2-v*v-b*b),
              D*D*r.diff(v)-(2-2*b*b+(v+b)**2),
              D*D*r.diff(b)-2*(1-v*v),
              P*r.diff(v)-(1-P)*u.diff(v)+P.diff(v)*(r+u)-1,
              s*(P*r.diff(b)+(1-P)*u.diff(b))-2*(1-v*v)**2,
              s-4*(1-v*v)**2-v*v*(4-3*v*v-b*b)):
        check(S.cancel(f)==0,'kernel derivative')

def centers():
    zfile=ROOT/'tmp/n7/independent_audit/initial/baseline.zip'
    with zfile.open('rb') as f:
        check(hashlib.file_digest(f,'sha256').hexdigest()=='a37a164e21a633b945c9f61adcefcc2aa332a54b7d58e2369035610402a52244','baseline')
    with ZipFile(zfile) as z:
        path='n7/regimes/boxes.csv'
        data=z.read(path)
        check((ROOT/path).read_bytes()==data,'boxes input')
    rows=csv.reader(io.StringIO(data.decode()))
    next(rows)
    count=set()
    for w,d,qs,a,b,u,v in rows:
        check(w not in count and w in EXPECTED,'winner inventory')
        count.add(w)
        nums=tuple(map(int,qs.split()))
        x=tuple(F(n,int(d)) for n in nums)
        r,reported=F(int(a),int(b)),F(int(u),int(v))
        sep=min(h-l for h,l in zip(x+(1,),(0,)+x))
        check(r==EXPECTED[w] and 3*r<=sep,'boundary '+w)
        likelihoods,_=exhaustive(nums,int(d))
        gap=likelihoods.pop(w)-max(likelihoods.values())
        check(len(likelihoods)==5039 and 0<reported<gap,'strict margin '+w)
        derivative=F(7,4)+sum(F(3*j+4,8)/y for j,y in enumerate(reversed(x)))
        check(2*r*derivative<=reported,'continuous radius '+w)
        r0=min(sep/3,reported/(2*derivative))
        check(1<=int(a)<=9 and r<=r0<r+F(1,int(b)) and 10**(len(b)-1)==int(b),'rounding '+w)
    check(count==EXPECTED.keys(),'missing center')

if __name__=='__main__':
    try:
        slopes()
        centers()
        print('[PASS] eight derivative identities, 40320 exact center likelihoods, eight closed boxes and rounded radii')
    except Exception as err:
        print('[FAIL]',type(err).__name__,str(err)[:80])
        raise SystemExit(1)
