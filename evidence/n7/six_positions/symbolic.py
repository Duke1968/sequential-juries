"""Independent symbolic checks of the cleared differences used for position four."""
import sympy as s


def opening():
    x,y=s.symbols("x y",positive=True)
    def P(v,h):
        return (h+v)*(2+v*(h-v))/(4*h)
    def K(v,h):
        return (h+v)/(2+v*(h-v))
    A=(P(x/2,y)*K(x/2,y)-P(y/2,x)*K(y/2,x))/(P(x/2,y)-P(y/2,x))
    B=K(-y/2,x)
    assert s.cancel(A-2*(x*x+x*y+y*y)/((x+y)*(8-x*x-y*y)))==0
    assert s.cancel(B-2*(2*x-y)/(8-2*x*y-y*y))==0


def final_pair():
    a,b,t=s.symbols("a b t")
    def D(j):
        return 2+t*b*(j-b)
    def E(j):
        return D(j)*(2-t*b*(j+b))
    def F(j):
        return (j*j-b*b)*(1-t*b*b)**2/E(j)
    U=4*(1-a)*(1+b)-(a*a-b*b)-2*t*b*((a-b)**2+2*b*(1-a*b))-t*t*b*b*(a*a-b*b)
    assert s.expand(4*a*D(a)*(1+b)**2-(a+b)*(D(a)+a+b)**2-(a-b)*U)==0
    assert s.cancel((F(1)-F(a))/(1-a*a)-4*(1-t*b*b)**3/(E(1)*E(a)))==0
    W=(1+a*a)*(2-t*b*b)+2*a*(1-t*b*b)-(1+a)*b*(2-t*b*b-t*a)-2*b*b
    assert s.expand((1+b)*(a*D(1)+1+b)**2*D(a)
                    -(a+b)*(D(a)+a+b)**2*D(1)-(1-a)*(1-t*b*b)**2*W)==0


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    opening()
    final_pair()
    print('[PASS] opening comparison, clipped and active paths, divided moment identity')
