"""Exact tests of the weak-insertion theorem, independent of numerical screening."""
import itertools,sys
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import winners,rho,joint
def K(v,b):
    return (b+v)/(2+v*(b-v))
def P(v,b):
    return (b+v)*(2+v*(b-v))/(4*b)
def walk(order,v=Q(0),prob=Q(1)):
    if not order:
        return prob*abs(v)/2,Q(2)
    h=order[0]
    margin=abs(h-abs(v))
    if h<=abs(v):
        value,slack=walk(order[1:],v,prob)
        return value,min(margin,abs(v),slack)
    value=Q(0)
    for sign in [1,-1]:
        t=K(sign*v,h)
        subtotal,slack=walk(order[1:],sign*t,prob*P(sign*v,h))
        value+=subtotal
        margin=min(margin,t,slack)
    return value,margin
def check_insert():
    count=0
    for raw in itertools.combinations(range(1,12),3):
        x,y,z=[Q(i,12) for i in raw]
        t=K(-K(-x/2,y),z)
        for b in [t,t/2,t*Q(3,4)]:
            assert walk((b,x,y,z))[0]>walk((x,y,z,b))[0],(x,y,z,b)
            count+=1
    print('[PASS]',count,'exact four-observation insertions including threshold equality')
examples=[('3564',(72,75,76,100),1232),('4563',(82,86,94,104),1267)]
def check_examples():
    for name,ns,d in examples:
        top=tuple(Q(x,d) for x in ns)
        T=tuple(top[int(i)-3] for i in name)
        x,y,z,b=T
        value,margin=walk(T)
        gap=value-max(walk(V)[0] for V in itertools.permutations(top) if V!=T)
        L=1/(1-z*z)**2
        e=Q(3,10**10)
        U=K(K(x/2,y),z)
        t=K(-K(-x/2,y),z)
        loss=(z-K(x/2,y)-e)**2/(32*z)
        assert gap>3*e/4 and loss>3*e/4 and z>K(x/2,y)+e and t<b<U and margin>2*L**4*e,(name,margin,gap)
        p=tuple(Q(i,10**10) for i in (1,2,3))+top
        orders,val=winners(p)
        expect=tuple('2'+name+t for t in ('01','10'))
        assert orders==expect and val==Q(1,2)+walk(T,e/2)[0],(name,orders)
        assert all(rho(p,o)==joint(p,o)==val for o in orders)
        bounds={'3564':(7351,4916642,22507190),'4563':(59111,2996677,31114727)}
        assert all(10**10*r>j for r,j in zip((gap,loss,margin/L**4),bounds[name]))
        print('[PASS]',name,'all 5,040 orders, gap, stopping loss and scaled margin lower numerators at 1e-10',*[int(10**10*x) for x in (gap,loss,margin/L**4)])
if __name__=='__main__':
    try:
        if not __debug__:raise ValueError('enable assertions')
        check_insert()
        check_examples()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
