"""Check the AV and BH table entries via forward differences over the rationals."""
from fractions import Fraction as F
from itertools import product, islice
from math import floor, ceil
from pathlib import Path


def coefficients(poly):
    """Newton interpolation on the integer lattice. Arguments beyond the
    physical interval evaluate the selected polynomial extension."""
    ys = [poly(F(x)) for x in range(8)]
    basis = [F(1)]
    result = [F(0)]*7
    for j in range(7):
        for k,w in enumerate(basis):
            result[k] += ys[0]*w
        ys = [y-x for x,y in zip(ys,ys[1:])]
        basis = [(b-j*c)/(j+1) for b,c in zip([0]+basis,basis+[0])]
    assert ys == [0]
    return result


def quad(a,b,d,lo,hi):
    xs = [lo,hi]
    if d<0 and lo < -b/(2*d) < hi:
        xs.append(-b/(2*d))
    return max(a+x*(b+x*d) for x in xs)


def bounds(f,c,end):
    lo,hi = -c,end-c
    f0,f1,f2,f3,f4,f5,f6 = f
    a = floor(f0)+1
    b = (1 if f1>0 else -1)*(floor(abs(f1))+1)
    d = 1+floor(quad(f2,f3,quad(f4,f5,f6,lo,hi),lo,hi))
    assert b and 0<f1/b<1
    m = ceil(quad(F(a),F(b),F(d),lo,hi))
    return a,b,d,m


def sheets(av):
    """Form the two cost polynomials and right sides before rounding."""
    Bs = ((1,1),(2,1)) if av else ((1,1),(2,1),(2,2))
    ts = (F(1,4) if av else F(0), F(1))
    for (B,h),t,i in product(Bs,ts,(0,1)):
        B,h = F(B),F(h)
        H = (300*B-250)/64
        if av:
            c = F(11*i,32)
            q,J = F(1,2)-c,(2+t)/8
            k = j = (7+29*(B-1))/1000
            cs,cv = (F('.42'),F('.25')) if B==1 else (F('.56'),F('.4'))
            end = F('.42')
            cv0,cv1 = F('.15')-F('.46')*c,F('.6')
            cs0,cs1 = F('.41')-F('.49')*c,F('.21')
            l0 = F('.059')-F('.0105')*t+8*c*B/300-F('.04925')*(1-q)*(2-B)
            slope = k+F('.06')*(1-q)*(2-B)
            U = 3*B**2*max(0,J-q)
        else:
            q,J = ((8-h)/16 if i else F(5,32)),(4*h+t*(3-h))/16
            k = (8+25*(B-1))/1000
            j = (16+17*(B-1))/2000
            cs,cv = (F('.43') if B==1 else F('.55')), F('.40')
            end = F('.5')
            cv0,cv1 = F('.09'),F('.5')
            cs0,cs1 = F('.242'),F('.284')
            l0 = (145-28*t+(12-5*t)*(h-1))/2000-(1-q)*(2-B)/20
            l0 -= F('.0044')*(1-t)**2+F('.0075')*(B-F('1.6'))**2
            slope = k+F('.055')*(1-q)*(2-B)
            U = J*B**2-q*(12*B-16) if i else 3*(J*B**2-6*q*(B-1))
        def S(u):
            s=u+cs
            R = 1-3*B*s/2+t*s*(3-2*s)*(2+B*s)/4 if B==1 and t else (1-3*(B-t)*s/4)**2
            D = (1-s)*(16*B*s-4*H*s**3+(2-B*s)*R)/128
            E = (1-s)*s*(2-B*s)**2/32
            z = (1-t*(cs0+cs1*s))*(q*D+J*E)+k*s
            if av:
                z += F('.49')*t*D*(c-F(1,8))**2
            return z*10000
        def V(u):
            v=u+cv
            T = (1-t*(cv0+cv1*v))*(q*B+J)+J*(1+t/8)**2*B*v+U*v*v/4
            if av:
                T += F('.46')*t*B*(c-F(1,8))**2
            return (T*v*(1-v)/8-slope*v)*10000
        fs,fv = coefficients(S),coefficients(V)
        left,right = bounds(fs,cs,F('.75')),bounds(fv,cv,end)
        key = (B,t,c) if av else (B,h,t,i)
        yield key,fs,fv,left,right,(l0*10000,(l0+j*q*(1-t/2))*10000)


def rows(av):
    folder = 'exchange' if av else 'active'
    first,last = (50,57) if av else (84,95)
    path = Path(__file__).resolve().parents[2]/'abbreviated'/folder/'highA.md'
    with path.open() as stream:
        for line in islice(stream,first-1,last):
            cells = line.strip().strip('|').replace('$','').replace(' ','').split('|')
            key = tuple(F(w) for c in cells[:3] for w in c.split(','))
            yield key,tuple(int(z) for z in cells[3].split(',')),tuple(int(z) for z in cells[4].split(','))


def examples(av, index, f, g):
    if av and index==7:
        assert 332<f[0]<333 and 60<f[1]<61 and f[2]<=F('-338.89')
        assert F('823.91')<=f[3]<=F('823.92') and f[4]<=F('-58.18')
        assert F('-90.24')<=f[5]<=F('-90.23') and f[6]==0
        assert f[4]-f[5]*F('.56')<0 and F('-338.89')+F('823.92')*F('.19') < -182
        assert g==list(map(F,'225.84375 -14.53125 -1509.9609375 -155.2734375 0 0 0'.split()))
    if not av and index==12:
        assert g==list(map(F,'309.421875 223.125 -1741.11328125 -818.84765625 234.375 0 0'.split()))
        h = F('.4')
        assert g[4]>0 and g[3]+2*g[4]/10<0 and g[2]-h*g[3]+h*h*g[4]<-1376
        assert f[0]<F('315.94') and -4<f[1]<-3 and f[6]==0
        assert 0<f[5] and f[4]<0 and f[3]+2*f[4]/5>0
        p,q,r,s=map(F,'-271.93 940.83 -372.70 8.33'.split())
        assert all(x<=y for x,y in zip(f[2:6],(p,q,r,s)))
        assert p+(q+(r+s/5)/5)/5 < -98


def independent():
    records = {}
    for av in (True,False):
        entries,printed = list(sheets(av)),list(rows(av))
        assert len(entries)==len(printed)==(8 if av else 12)
        margins = []
        for pos,((key,f,g,left,right,L),row) in enumerate(zip(entries,printed),1):
            assert row==(key,left,right), (av,pos)
            examples(av,pos,f,g)
            # Off the favorable half interval, the linear term is nonpositive.
            if not av and pos==11:
                assert 125<f[1]<126 and left[2]==45 and 45*F('.55')<125
            else:
                assert left[2]<0
            assert right[2]<0
            margins.append((L[0]-left[3],L[1]-left[3]-right[3]))
            if av:
                B,t,c=key
                h,i=1,int(c!=0)
                cs,cv = (F('.42'),F('.25')) if B==1 else (F('.56'),F('.4'))
                vmax=F('.42')
            else:
                B,h,t,i=key
                cs,cv = (F('.43') if B==1 else F('.55')), F('.40')
                vmax=F('.5')
            label = ('AV' if av else 'BH')+f' B={B},t={t},i={i},h={h}'
            assert label not in records
            records[label] = ((f,-cs,F('.75')-cs),(g,-cv,vmax-cv),L)
        min1,min2=map(min,zip(*margins))
        assert (min1,min2)==((F(6935,192),9) if av else (F(153,8),F(31,16)))
        assert margins[6 if av else 11][1]==min2
    return records


def reconcile(records):
    """Cross-check only after completing the independent rational reconstruction."""
    from unittest.mock import patch
    if __package__:
        from . import exchange5 as driver
    else:
        import exchange5 as driver

    def rat(x):
        return F(str(x))

    old = driver.bound
    seen = []

    def capture(p,lo,hi):
        poly = driver.P(p)
        assert poly.degree()<=6
        coefs = [10000*rat(poly.get((j,),0)) for j in range(7)]
        lo1,hi1 = rat(lo),rat(hi)
        a,b,c,d,e,f,g=coefs
        value=quad(a,b,quad(c,d,quad(e,f,g,lo1,hi1),lo1,hi1),lo1,hi1)
        actual = old(p,lo,hi)
        assert value == 10000*rat(actual)
        seen.append(((coefs,lo1,hi1),value))
        return actual

    def verify(label,x,y):
        ((s,sm),(v,vm)) = seen
        seen.clear()
        loss = 8 if label.startswith('AV') else 0
        rhs = (10000*rat(x)+sm+loss,10000*rat(y)+sm+vm+loss)
        received = records.pop(label)
        assert received==(s,v,rhs), label
        assert x>0 and y>0

    with patch.object(driver,'bound',capture), patch.object(driver,'check',verify):
        driver.split_high()
    assert not seen and not records


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('[FAIL] assertions required')
    try:
        reconcile(independent())
    except Exception as exc:
        raise SystemExit('[FAIL] AV/BH '+type(exc).__name__+' '+str(exc)[:100]) from None
    print('[PASS] 8 AV and 12 BH rows, 40 polynomial reconstructions, examples, margins and exchange5 agreement')
