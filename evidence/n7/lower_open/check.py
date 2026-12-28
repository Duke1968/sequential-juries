"""Rational scalar checks and adversarial scans for the 123/50 opening."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores
def scalar():
    t=F('.143'); C=F('2.46'); a=F('.75'); k=F('.7925')
    assert (F(7,8)+2-C)/(F(7,8)*(C+F(7,8)))<t
    assert (1-t)/(2+t/4)>F('.42')
    assert 2*(17+4*t)/(4-t)**3<F('.613')
    assert (3-t)**2/64>F('.1269')
    assert (3-t)/4*((1-t/4)/4-(3+t/4)/16)-F('.35')*t*(2*F('.3125')*F('.331')*F('.55')+F('.248')*F('.5625'))>F('.023')
    assert F('1.45')*k*(1-k)**2<F('.05')
    assert F('1.45')*(k+F('1.15')*t)*(1-k-F('1.15')*t)**2<F('.05')*(1-4*t)
    for z in (F(0),a):
        q=(2-z)/4
        L=(C-a-z/8)/2; M=(C-a+z/8)/2
        J=F('1.45')*L*(1-L)**2
        U=F('.875')/50; V=U+F('.875')*F('.51')*(1+F('1.06')*q)*(1-M)
        assert F('.1269')*(1-z*z)-max(J,U,(1-q)*J+q*V,(1-q)*U+q*V)>F('.0019')
    for u in (F(0),t):
        z=1-k-F('1.15')*u
        assert (F('.5')-F('2.125')*u)*(F('.5')-F('1.02')*z)>(F('.632')+F('2.69')*u)*z
        assert F('.872')*F('.05')*(1-4*u)+F('.547')*F('.875')*max(0,F('.098125')-F('.63')*u)<F('1.5')*(F('.0625')-F('.235')*u)
        assert F(1,3)-u/16+(F(4,7)-F('.375')*u)*(F('.25')-F('.08')*u)-(F('.632')+F('2.69')*u)*(F('.125')+F('.11')*u)>F('.385')-F('.65')*u
    for x in (a,F(1)):
        L=F('.145')-x/16
        assert x*(3-t)**2/32-F('.4')*(x-a)>F('.668')*(F('.5')-x/4)*F('.737')+F('.875')*L*F('.32')
        for d in (a,F(1)):
            Q=(1-x/2)/2
            S=(1+(1-x/2)/(2*d))/2
            A=(1-Q)*(1+(1+x/2)/(2*d))/2
            D=S/4+Q*F('.255')/(2*d)
            Y=(1-d)/4+(1-x)/16
            for u in (F(0),t):
                lhs=x*(F('.28125')-F('.1875')*u)+F('.4')*(1-x)
                for H,E in [(F('.2612')-F('.7')*Y-F('.43')*u,F(9,32)*(1+k+Y)+F('.088')+F('.44')*u),
                          (F('.241')-F('.6')*Y-F('.48')*u,F('.668')+F('.18')*u)]:
                    assert lhs-(A*H+Q*S*E+F('.875')*L*D)>F('.0014')
    for v,m,b,e in [(k,F('.7'),F('.2612'),F('.385')),(F('.843'),F('.6'),F('.241'),0)]:
        if e:
            f=v*(1-v)*(F('1.875')-(1+e)*(1-v))
            slope=(1-2*v)*(F('1.875')-(1+e)*(1-v))+v*(1-v)*(1+e)
        else:
            r=F('.58')*v+F('.378')
            f=v*(1-r*r);slope=1-r*r-F('1.16')*v*r
        assert all(f+slope*(i-v)<b-m*(i-k) for i in [k,F(1)])
def profiles():
    for row in [(1,2,3,4,5,50,123),(1,2,3,48,49,50,123),(1,46,47,48,49,50,123),
                (45,46,47,48,49,50,123),(94,95,97,98,99,100,247),
                (96,97,98,99,100,101,252),(88,89,96,98,99,100,246),
                (945,946,992,998,999,1000,2465)]:
        for den in (row[-1]+1,10**6):
            a=[F(v,den) for v in row]
            s=dict(scores(a))
            assert max(v for o,v in s.items() if o[:4]=='3456')>35+max(v for o,v in s.items() if o[:4]!='3456'),(row,den)
if __name__=='__main__':
    try:
        if not __debug__:raise ArithmeticError('assertions disabled')
        scalar()
        profiles()
        print('[PASS] 123/50 opening scalar inequalities and 16 independent rational scans of 5,040 orders')
    except Exception as e:
        import traceback
        print('[FAIL]',type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno,e)
        sys.exit(1)
