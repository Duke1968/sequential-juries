"""Independent checks of the rational identities in the bitonic proof."""
import sys
import sympy as s

checks = 0

def equal(a,b):
    global checks
    if s.cancel(a-b) != 0:
        raise ArithmeticError(f"identity {checks+1}")
    checks += 1

def check():
    x,X,y,Y,t,z,Z,w,W,k,K,a,b,r,R,e=s.symbols("x X y Y t z Z w W k K a b r R e")
    def L(a,b):
        return (8-t*a*a)**2-4*t*t*a*a*b*b
    def base(a,b):
        return (6*a*a+8*b*b-t*a*a*(a*a+4*b*b))/(2*L(a,b))
    def prefix(a,b):
        v=a/2
        D=2+t*v*(b-v)
        E=2-t*v*(b+v)
        return (1+v/b)*D/4,(b+v)/D,(b-v)/E,D,E
    P,U,M,D,E=prefix(x,y)
    equal(base(x,y),(P*U**2+(1-P)*M**2)/4)
    v=x/2
    V=X/2
    p,u,m,d,h=prefix(X,y)
    i,j,l=t*x*x,t*X*X,t*y*y
    c=192-64*l+16*l*l-(32+4*l)*(i+j)+(5+4*l)*i*j
    equal((base(X,y)-base(x,y))/(X-x),(x+X)*c/(L(x,y)*L(X,y)))
    equal((p-P)/(X-x),(2+t*(y*y-v*v-v*V-V*V))/(8*y))
    equal((u-U)/(X-x),(2-t*(y*y-y*(v+V)-v*V))/(2*D*d))
    equal((m-M)/(X-x),-(2-t*(y*y+y*(v+V)-v*V))/(2*E*h))
    p,u,m,d,h=prefix(x,Y)
    equal((base(x,Y)-base(x,y))/(Y-y),4*(y+Y)*(4-i)**3/(L(x,y)*L(x,Y)))
    equal((p-P)/(Y-y),-v*(2-t*(v*v+y*Y))/(4*y*Y))
    equal((u-U)/(Y-y),2*(1-t*v*v)/(D*d))
    equal((m-M)/(Y-y),2*(1-t*v*v)/(E*h))
    D=2+t*a*(1-a)
    E=2+t*b*(1-b)
    equal(((1+b)*E-(1+a)*D)/(4*(b-a)),(2+t*(1-a*a-b*b-a*b))/4)
    equal(((1+b)/E-(1+a)/D)/(b-a),(2-t*(1-a-b-a*b))/(D*E))
    for sign in (1,-1):
        A=z-sign*k
        B=Z-sign*K
        D=2-sign*t*k*(z+sign*k)
        E=2-sign*t*K*(Z+sign*K)
        equal(E-D,-t*(sign*k*(Z-z)+(sign*Z+k+K)*(K-k)))
        equal(W*E-w*D,(W-w)*D+W*(E-D))
        equal(B/Z-A/z,sign*((k/z)*(Z-z)-(K-k))/Z)
        equal((1-sign*k/z)*(w*D-A)**2/(16*w*D),A*D/(4*z)*(w-A/D)**2/(4*w))
    q=k/z
    Q=K/Z
    sec=lambda q,Q: (1-q*Q)*(Z-z)-(2-q-Q)*(K-k)
    equal((Z-K)**2/Z-(z-k)**2/z,sec(q,Q))
    equal(-(z-k)**2/z-sec(q,1),(1-q)*(K-Z))
    equal((z-k)**2/z-((2*r-r*r)*z-2*r*k),((1-r)*z-k)**2/z)
    equal(a*b+(r*a-R*b)**2/(4*r*R),(r*a+R*b)**2/(4*r*R))
    equal(1/a-(2*r-r*r*a),(1-r*a)**2/a)

if __name__ == "__main__":
    try:
        check()
        print(f"[PASS] {checks} symbolic identities for bitonic secants")
    except Exception as exc:
        print(f"[FAIL] {type(exc).__name__} {exc}")
        sys.exit(1)
