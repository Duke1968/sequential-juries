"""Independent rational envelope test for the older fourth-ability route."""
from itertools import product
from pathlib import Path
from hashlib import sha256
import sympy as sy

q,t,h,b,v = sy.symbols('q t h b v')
R = sy.Rational
lo,hi,end = R(10,17),R(14,17),R(1,4)
vertices = tuple(product((lo,hi),(0,end)))
D = R(3,4)+17*q/8
M = R(3,16)-R(4,25)*t
records = {}

def check(test):
    if not test:
        raise ValueError('fourth projection')

def minimum(expr):
    return min(expr.subs({q:x,t:y}) for x,y in vertices)

def positive(expr):
    check(minimum(expr)>0)

def corner(tag,margin,target):
    check(margin.is_Rational and margin>R(target))
    records.setdefault(tag,[]).append(margin)

def concave(expr,*xs):
    for x in xs:
        d=sy.diff(expr,x,2)
        check(sy.Poly(d,q,t,h).total_degree()<=1 and h not in d.free_symbols)
        check(minimum(-d)>=0)

def line(z,x):
    # Tangent constructed by adding the square of the displacement.
    return sy.expand(x*(1-x)+(x-R(z))**2)

def cap(z,x,a):
    factors=[line(z,x),1-x+a*q]
    positive(x-q)
    if a:
        check(minimum(2*x-1-q*q)>=0)
    for f in factors:
        check(sy.Poly(f,q,t).total_degree()<=1 and f.diff(q)<=0 and f.diff(t)<=0)
    return lambda X: sy.prod(max(sy.S.Zero,f.subs(X)) for f in factors)

def constants():
    check(D.subs(q,lo)==2 and D.subs(q,hi)==R(5,2))
    z=R(28,85)
    check((q/D).subs(q,hi)==z and sy.cancel((q/D).diff(q)*D**2)==R(3,4))
    check((3-end)**2/64>R('.118') and M.subs(t,end)>R('.145'))
    # Check the first-order coefficient of the propagated derivative directly.
    f=sy.expand((3-t)*(1-t/4)/16-t*(1+R(9,16))/32-M)
    check(all(c>=0 for c in sy.Poly(f,t).all_coeffs()))
    check((1-9*z*z/16)**2/4>R('.211') and (1-9*z*z/16)/4>R('.229'))
    check((1+3*hi**2/2)/16<R('.13'))
    check((1-end)/(2+end/4)>R('.36') and sum(R('.64')**k for k in (0,2,4))<R('1.58'))
    # Derivative of the ratio for dissent ending the election.
    r=(b-v)**2/(b*(b*b-q*q))
    check(sy.cancel(r.diff(b)*b**2*(b*b-q*q)**2/(b-v)
          -(b-v)*(2*v*b-b*b+v*v)-(v*v-q*q)*(b+v))==0)

def lower(u,delta):
    check(minimum(u)>=R(1,2) and minimum(1-u)>0)
    w=minimum(u)
    check(w*(4-w*w)/4>R(delta))
    return sy.expand((D-u)/2+R(delta)*t)

def third():
    i=lower(R(1,2)+q/4,'.5')
    L=(R(3,16)-R('.13')*t)*(1-q*q/4)
    U=cap('.68',i,R(23,32))
    concave(L,q,t)
    for x,y in vertices:
        X={q:x,t:y}
        corner('single',L.subs(X)-U(X),'.007')
    i=sy.expand((D-3*q/4)/2)
    r=(1+i)/2
    positive(i-q)
    positive(1-i)
    positive(R('.545')-(1-r+5*q/8))
    positive(line('.85',r))
    A=R('.211')*(1-9*q*q/16)
    L=A+R('.145')*(h*h-q*q)
    m=(i+h)/2
    E=L-(h-i)*(h-i+R(23,32))
    concave(E-line('.85',m)*(1-m+5*q/8),h)
    for label,f,goal in [
        ('h=i',(E-line('.85',m)*(1-m+5*q/8)).subs(h,i),'.002'),
        ('h=1',(E-R('.545')*line('.85',m)).subs(h,1),'.002'),
        ('copy',A-line('.8',i)*(1-i+R(23,32)),'.007'),
        ('active',L.subs(h,r)-line('.8',i)*(1-i+R(23,32))-R('.545')*line('.85',r),'.007')]:
        concave(f,q)
        for x in (lo,hi):
            corner(label,f.subs(q,x),goal)

def fourth():
    g=1-(D-7*q/8)/2
    k=1-(D-3*q/4)/2
    U=R('1.58')*g*g
    F=R(7,8)*k
    E=R('.229')*(1-q*q)+R('.145')*((q+R(2,17))**2-q*q)-(U+3*F)/4
    concave(F-U,q)
    positive(F-U)
    concave(E,q)
    for x in (lo,hi):
        corner('both',E.subs(q,x),'.0009')
    j=lower(R(1,2)+3*q/8,'.50')
    e=lower(R(1,2)+0*q,'.46')
    A=cap('.64',j,0)
    B=cap('.75',e,R(5,8))
    for r,targets in [(R(0),[11,30,31,48]),(R(4,5),[6,25,16,32])]:
        s=lower(R(1,2)+q/4-r*q/8+t/10,'.47')
        positive(e-s)
        C=cap(R('.68')+R('.03')*r,s,R(5,8))
        p=R(1,2)-r*lo/4
        L=M*(1-q*q)+(R('.118')*R('.36')*q*q if r==0 else 0)
        concave(L,q,t)
        for (x,y),target in zip(vertices,targets):
            X={q:x,t:y}
            # Enumerate every extreme allocation, including tied maxima.
            for a,b0 in product((A,B,C),(A,B)):
                m=L.subs(X)-A(X)/4-p*a(X)-(R(3,4)-p)*b0(X)
                corner('allocation',m,R(target,1000))

if __name__=='__main__':
    try:
        src=Path(__file__).resolve().parents[1]/'weakfive'/'fourth_bounds.py'
        check(sha256(src.read_bytes()).hexdigest()=='a6b412f529c6a1f38adbafb0f17a7966f3211fca25ccd625116bd2ce48356864')
        constants()
        third()
        fourth()
        check(sum(map(len,records.values()))==62)
        print('[PASS] 62 rational margins including 48 allocations, minimum',
              min(map(min,records.values())))
    except Exception as error:
        import traceback
        print('[FAIL]',type(error).__name__,[f.lineno for f in traceback.extract_tb(error.__traceback__)][-4:])
        raise SystemExit(1)
