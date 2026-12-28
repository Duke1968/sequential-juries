"""Posterior, moment and clipped-gain derivatives used by centered comparisons."""
import sympy as s

v,h,t,w=s.symbols('v h t w')
checks=[]
def equal(a,b,label):
    if s.cancel(a-b)!=0:
        raise ArithmeticError(label)
    checks.append(label)

def identities():
    p=(h+v)*(2+t*v*(h-v))/(4*h)
    for var,val in ((v,(2+t*(h*h-3*v*v))/(4*h)),
                    (h,v*(t*(v*v+h*h)-2)/(4*h*h)),
                    (t,v*(h*h-v*v)/(4*h))):
        equal(s.diff(p,var),val,'prob '+str(var))
    moment=0
    mean=0
    for i,prob in ((1,p),(-1,1-p)):
        D=2+t*i*v*(h-i*v)
        r=(h+i*v)/D
        equal(prob,(h+i*v)*D/(4*h),'state mass')
        mean+=prob*r
        moment+=prob*r*r
        for var,val in ((v,i*(1-r*t*(h-2*i*v))/D),
                        (h,(1-r*t*i*v)/D),(t,-r*i*v*(h-i*v)/D)):
            equal(s.diff(r,var),val,'posterior '+str(i)+' '+str(var))
    equal(2*mean-2*v,(h-v)**2/h,'gain')
    V=v*v
    H=h*h-V
    T=t*V
    k=t*H/(1-T)
    D=4-k*T
    J=H*(1-T)/D
    equal(moment-V,J,'second moment')
    for var,val in ((h,8*h*(1-T)/D**2),
                    (v,2*v*(1-T)*(k*(k-T)/D**2-(1+k)/D)),
                    (t,-2*H*V*(2-k)/D**2)):
        equal(s.diff(moment-V,var),val,'J '+str(var))
        equal(s.diff(J/w,var),val/w,'scaled J '+str(var))
    equal(s.diff(J/w,w),-J/w**2,'scaled J w')
    for sign in (1,-1):
        # Compute active addition when h>v and copy compensation when v>h.
        f=sign*(h-v)**2/h
        z=sign*(h-v)/h
        equal(s.diff(f,v),-2*z,'gain v')
        equal(s.diff(f,h),z*(2-sign*z),'gain h')
    equal(w-1+V/w-(v-w)**2/w,2*v-1,'copied fourth')

def monotonicity():
    a,b,c=s.symbols('a b c')
    # v <= h <= 1, 0<=t<=1. Nonnegative numerator coefficients on odds coordinates.
    H=b/(1+b)
    subs={h:H, v:H*a/(1+a),t:c/(1+c)}
    def positive(expr,name):
        n,d=s.cancel(expr.subs(subs)).as_numer_denom()
        if not all(min(s.Poly(x,a,b,c).coeffs())>=0 for x in (n,d)):
            raise ArithmeticError(name)
        checks.append(name)
    for i in (1,-1):
        D=2+t*i*v*(h-i*v)
        r=(h+i*v)/D
        for var,sgn in ((v,i),(h,1),(t,-i)):
            positive(sgn*s.diff(r,var)*D**2,'monotone K '+str((i,var)))
        positive((h-r)*D,'upper K')
        if i==1:
            positive((r-v)*D,'confirmation increases')
        else:
            positive((h/2-r)*D,'dissent cap')
    p=(h+v)*(2+t*v*(h-v))/(4*h)
    for var,sgn in ((v,1),(h,-1),(t,1)):
        positive(sgn*s.diff(p,var)*4*h*h,'monotone p '+str(var))
    # Endpoint substitution for tangent in v3third, using independent T,k.
    T,k=s.symbols('T k')
    f=1-(1-T)*(1+k)/(4-k*T)+(1-T)*k*(k-T)/(4-k*T)**2
    for var,sgn in ((T,1),(k,-1)):
        expr=s.cancel(sgn*s.diff(f,var)*(4-k*T)**3)
        positive(expr.subs({T:t,k:h}),'tangent '+str(var))

if __name__=='__main__':
    try:
        identities()
        monotonicity()
        print(f'[PASS] {len(checks)} exact derivative and monotonicity checks')
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc)[:100])
        raise SystemExit(1)
