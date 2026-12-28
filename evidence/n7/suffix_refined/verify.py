"""Exact coefficient checks for the midpoint and scale comparison."""
from fractions import Fraction as Q
from math import comb
from n7.suffix_all.coefficients import after, axis, make, margin, transform


def criterion(a,w,Y):
    return (a**3*(5*Y-1)+a*a*(11+4*a+(6*a-5)*Y)*w
            +a*(1-a)*(3+4*a+a*Y)*w*w+(1-a)**2*w**3)


def coefficients():
    p,deg=make('full')
    assert deg==(40,5,36,18)
    # Even in y. Retain the powers of Y=y^2.
    assert all(v==0 for i,v in enumerate(p) if (i//19)%37%2)
    data=[v for i,v in enumerate(p) if not (i//19)%37%2]
    deg=(40,5,18,18)
    stride=6*19*19
    assert len(data)==41*stride
    for high in (False,True):
        out=data.copy()
        cuts=((0,1,1),(1,2,2) if high else (15,16,30),
              (1,5,5) if high else (0,1,5),(0,1,1))
        for j in (1,0,2,3):
            axis(out,deg,j,transform(deg[j],*cuts[j]))
        if not high:
            # Subtract (1-t)^2 N(0) after homogenizing t to degree 18.
            for i in range(0,len(out),19):
                v=out[i]
                for j in range(17):
                    out[i+j]-=comb(16,j)*v
        assert min(out)>=0
        # Positive coefficient of t^1 times powers of a, even at lower q,Y.
        assert max(out[1::stride])>0
        print('[PASS]',len(out),'integer coefficients,',
              'high tied magnitude' if high else 'scale lower bound')


def identity():
    # The two polynomials in a,q,y have degree at most 40,5,36.
    for a in range(41):
        for q in range(6):
            for y in range(37):
                val=(1<<18)*(1-a)*criterion(a,2*q-1,y*y)
                assert margin(a,q,y,0,'full')==val
    print('[PASS] zero-scale identity on a unisolvent grid')


def joint(tail,p,q,plus=2,minus=2):
    if plus==4:return p
    if minus==4:return q
    b=tail[0]
    s=(q-p)/((p+q)*b)
    if s<=-1:return joint(tail[1:],p,q,plus+1,minus)
    if s>=1:return joint(tail[1:],p,q,plus,minus+1)
    m,d=(1-s)/2,b*(1-s*s)/4
    x,y=p*(m+d),q*(m-d)
    return joint(tail[1:],x,y,plus+1,minus)+joint(tail[1:],p-x,q-y,plus,minus+1)


def diagnostic():
    pos=neg=short=0
    for a in (Q(1,20),Q(1,4),Q(3,5),Q(99,100)):
        for q in (Q(1,2),Q(501,1000),Q(8,15),Q(4,5),Q(1,2)/(1-a)):
            if q>=1:continue
            b=a+(1-a)*q
            for y in (Q(0),Q(2,5),Q(4472,10000),Q(4473,10000),Q(4,5),Q(99,100)):
                u=a*y
                for c in (Q(1,100),Q(3,4),Q(999,1000)):
                    p=(1+c*u)/2
                    delta=(joint((c,c*b,c*a),p,1-p)-joint((c*a,c,c*b),p,1-p))/c
                    if criterion(a,2*q-1,y*y)>=0:assert delta>0
                    if b<=a+Q(1,2):
                        U=after(a,1,b,u,c*c,False)[1]
                        V=after(1,b,a,u,c*c,False)[1]
                        assert delta*64*a*b*U*V==margin(a,q,y,c*c,'full')
                    else:
                        short+=1
                        assert delta>0
                    pos+=delta>0
                    neg+=delta<0
    assert pos and neg and short
    print('[PASS]',pos+neg,'conditional likelihood comparisons,',neg,'strict acb gains')


if __name__=='__main__':
    if not __debug__:raise SystemExit('[FAIL] assertions required')
    identity()
    coefficients()
    diagnostic()
