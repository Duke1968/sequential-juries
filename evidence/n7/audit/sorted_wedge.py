"""Check algebra and constants in the sorted path argument."""
from sympy import symbols,diff,cancel,Rational as Q

def main():
    v,w,t,x,y,u,c=symbols('v w t x y u c')
    D=2+t*v*(w-v)
    P=(w+v)*D/(4*w)
    K=(v+w)/D
    def identity(expr):
        if cancel(expr)!=0:
            raise ArithmeticError('rational identity')
    identity(diff(K,v)*D**2-D**2/2-t*(3*v*v-w*w)+t*t*v*v*(w-v)**2/2)
    identity(diff(K,w)*D**2-2*(1-t*v*v))
    identity(diff(P,w)+v*(2-t*(w*w+v*v))/(4*w*w))
    identity(diff(P,v)/P-1/(w+v)-t*(w-2*v)/D)
    identity((K-v)*D-(w-v)*(1-t*v*v))
    U=2-t*u*(c+u)
    k=(c-u)/U
    W=(c-u)*U
    identity(-diff(k,u)*U-1+t*(c+2*u)*k)
    identity(-diff(W,u)/W-1/(c-u)-t*(c+2*u)/U)
    identity(diff(((w-v)**2)/(4*w),w)/(2*w)-(1-v*v/w**2)/(8*w))
    a=Q('.12')
    d=Q(13,17)
    Dmin=2-a*Q(7,8)*(Q(23,8)+Q(7,8))
    g=Q('.58')
    H=Q('1.58')
    checks=[
        4*d*(2+d)*a>1, (1-a)/(2+a/4)>1-g,
        1+g**2+g**4<H, Q(1,2)/(2*(2-Q(3,16)))<Q('.2'),
        3*Q(7,8)**2-1>a/2, (2+3*a)/4<1,
        Q(7,4)*Q(12,17)>1, Q(1,2)-a/2>0,
        2-16*(Q(1,2)/g)**2<-9, (1-a*Q(37,8))/2>Q('.22'),
        Q(8,9)+a*Q(37,8)/Dmin<Q('1.3'), 9*Q('.22')>Q('1.3'),
        Q(3,4)*(1+a/8)<Q('.78'),
        H/(64*(1-Q('.75')**2))+Q(7,256)/Q(15,16)<Q('.087'),
        Q('.78')*Q(15,128)+H/(64*8*Q('.75')**2)+Q(7,256)/Q('1.5')<Q('.116'),
        Q('.116')<Q('.118')<Q(11,4)**2/64]
    if not all(checks):
        raise ArithmeticError('bound '+str(checks.index(False)))
    print('[PASS] sorted substitution, 8 exact identities and',len(checks),'rational bounds')

if __name__=='__main__':
    try:
        main()
    except ArithmeticError as exc:
        print('[FAIL]',exc)
        raise SystemExit(1)
