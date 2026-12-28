"""Exact endpoint arithmetic and scalar comparison on the small-opening domain."""
from fractions import Fraction as Q

def scalar():
    T=Q('.38')
    assert Q(64,169)<T
    assert Q('.6')*(3-Q(64,169))/4-Q('.023')>Q('.37')
    assert Q('.405')**2*Q('.649')>Q('.09')
    assert Q('.31')**2*Q('.98')>Q('.09')
    assert Q(3,16)+(Q('.728')*Q('.405')**2+Q('.272')*Q('.31')**2)/4>Q('.22')
    assert Q('.5625')*Q('.465')-Q(9,32)+Q('.465')*Q('.5625')/2*(1-3*Q('.19'))**2>0
    assert 1-3*T/(4*(2-2*T))>Q('.77') and Q('.77')*Q('.98')>Q('.75')
    for t in (Q(0),T):
        for z,r in ((Q(1),Q('.5')), (Q('.5'),Q('.477')*(Q('.5')+Q(7,24))), (Q(1),Q('.477')*(1+Q(7,24)))):
            assert r>Q('.375')
            assert Q('.09')+(Q('.75')*z+Q('1.25')*r-(Q('.66')+Q('2.65')*t)*(Q('.1875')+r/2)**2-Q('.39')*(1-Q('1.32')*t)-Q('.18')*t*r)/(2*z)>Q('.43')
        ell=(1+t)**2/4
        assert 1+ell+ell**2<=Q(21,16)+Q('1.1')*t
        assert (1+ell+ell**2)/4<=Q('.33')+Q('.37')*t
        assert (2+4*t)*(Q('.33')+Q('.37')*t)<=Q('.66')+Q('2.65')*t
    for w in (Q('.375'),Q('.875')):
        assert w*(Q('1.8125')-w/2)**2/4>Q('.625')*(Q('.1875')+w/2)
    for w in (Q(0),Q('.375')):
        assert Q('.66')*w*w+Q('.53')*(Q('.375')**2-w*w)>Q('.625')*w*(Q('.1875')+w/2)

def small(x,X,t,T):
    a=2*(1+X+X*X)/((1+X)*(8-T*(1+X*X)))
    b=2*(2-X)/(8-t*X*(2+X))
    f=2*(2*x-1)/(8-t*(2*x+1))
    U=2*(2+x)/(8+T*x*(2-x))
    V=2*(1+2*x)/(8+T*(2*x-1))
    split=2*(2*x-1)*(24-T*(2+7*X+2*X*X))*(b+f)/((1+x)*(8-t*(1+x*x))*(8-t*x*(2+x)))
    price=(a*a-b*b)*(Q('.37') if a<=b else Q('1.13'))
    return Q('.215')*max(0,V-a)*max(0,U-a)+Q('.37')*split>price

def run():
    scalar()
    tmax=Q(64,169)*Q(7,16)**2
    n=64
    count=0
    for i in range(n,2*n):
        for j in range(4):
            assert small(Q(i,2*n),Q(i+1,2*n),tmax*j/4,tmax*(j+1)/4),(i,j)
            count+=1
    print('[PASS] pair-close endpoints and',count,'small-opening rectangles')

if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        run()
    except Exception as err:
        import traceback
        print('[FAIL]',type(err).__name__,traceback.extract_tb(err.__traceback__)[-1].lineno,err)
        raise SystemExit(1)
