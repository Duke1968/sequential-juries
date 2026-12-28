"""Independent slope bounds for the loss proof on k in [0,1] and t<=1/4."""
from active_pair import positive, require, v, t
from sympy.polys.fields import field
from sympy import QQ

def bounds():
    x=2*v
    minus=2-t*x*(1+x)
    plus=2+t*x*(1-x)
    B=2+t*(1-3*x*x)
    endpoint=(2*x+4*(1-x)-B)*minus**2+B*(1-x)**2-4*(1-x)**2*minus
    positive(endpoint,'3-2 slope at equal abilities',True)
    diff=(1+x)*(2-t*(1-2*x-x*x))*minus-(1-x)*(2-t*(1+2*x-x*x))*plus
    positive(diff.exquo(x),'monotone posterior contribution')
    n=1+3*x-2*t*x*(1+x)
    d=(2-t*x)**2-t*t*x
    dx=n.diff(v)*d-d.diff(v)*n
    dt=n.diff(t)*d-d.diff(t)*n
    positive(2*dx-(3-t)*d*d,'moment derivative in prior square',True)
    positive(4*(n*d+t*dt-v*dx)-(1-t*x)*d*d,'moment derivative in ability square',True)
    require((1+3*x)*d-4*n==t*x*(1-x)*(4-t*(1+3*x)),'moment bound')

def identities():
    _,r,f,w,t,u,C,p,q=field('r,f,w,t,u,C,p,q',QQ)
    D=lambda x,b:2+t*x*(b-x)
    K=lambda x,b:(b+x)/D(x,b)
    P=lambda x,b:(b+x)*D(x,b)/(4*b)
    W=lambda x:(C-x)*D(-x,C)
    k=lambda x:K(-x,C)
    J=lambda x:W(x)*(u-k(x))
    facts=[
       (K(f,1)-K(f,w))/(1-w)==(2-2*t*f*f)/(D(f,1)*D(f,w)),
       (P(f,1)-P(f,w))/(1-w)==f*(t*(w+f*f)-2)/(4*w),
       (K(r,w)-K(f,w))/(r-f)==(2-t*(w*(w-r-f)-r*f))/(D(r,w)*D(f,w)),
       (P(r,w)-P(f,w))/(r-f)==(2+t*(w*w-r*r-r*f-f*f))/(4*w),
       W(r)*k(r)==(C-r)**2,
       (W(r)-W(f))/(f-r)==2+t*(C*C-r*r-r*f-f*f),
       p*J(r)-q*J(f)==(p*W(r)-q*W(f))*(u-k(f))-p*W(r)*(k(r)-k(f)),
       p*(u-r)**2-q*(u-f)**2==(p-q)*(u-f)**2-p*(r-f)*(2*u-r-f),
       P(r,w)*K(r,w)**2+P(-r,w)*K(-r,w)**2==
           (w*w+3*r*r-2*t*r*r*(w*w+r*r))/((2-t*r*r)**2-t*t*w*w*r*r),
       P(r,w)*K(r,w)-P(-r,w)*K(-r,w)==r,
       (w-K(r,w))*D(r,w)==(w-r)*(1+t*w*r)]
    require(all(facts),'active secants or gains')
    print('[PASS]',len(facts),'posterior, secant, hinge and loss identities')

if __name__=='__main__':
    try:
        bounds()
        identities()
    except ValueError as exc:
        print('[FAIL]',exc)
        raise SystemExit(1)
