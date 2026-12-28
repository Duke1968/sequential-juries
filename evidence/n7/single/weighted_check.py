"""Rational diagnostics, independent of the weighted polynomial tests."""
from fractions import Fraction as F

from rule import _value


def K(v,d):
    return (d+v)/(2+v*(d-v))


def P(v,d):
    return (d+v)*(2+v*(d-v))/(4*d)


def g(d,v):
    return max(0,d-v)**2/(4*d)


def tied(v,b,c):
    if v>=b:
        return g(c,v)
    return g(b,v)+sum(P(s*v,b)*g(c,K(s*v,b)) for s in (-1,1))


def trailer(v,b,c):
    if v>=b:
        return v+g(c,v)
    m = K(v,b)
    return P(v,b)*(m+g(c,m))


def joint(order):
    # Integrate signal tails separately in each state. By reflection the
    # unconditional value equals the value conditional on a positive first vote.
    def visit(i,yes,p,q):
        if yes==4 or i-yes==4 or i==6:
            return max(p,q)
        d = order[i]
        z = max(-1,min(1,(q-p)/((p+q)*d)))
        if z==-1:
            return visit(i+1,yes+1,p,q)
        if z==1:
            return visit(i+1,yes,p,q)
        base,add = (1-z)/2,d*(1-z*z)/4
        u,w = p*(base+add),q*(base-add)
        return visit(i+1,yes+1,u,w)+visit(i+1,yes,p-u,q-w)
    return visit(1,1,F(1,2)+order[0]/4,F(1,2)-order[0]/4)


def score(order,dual):
    result = _value(tuple(i.as_integer_ratio() for i in order),4)[0]
    if dual:
        assert result==joint(order)
    return result


def check():
    x,y,z,b,c,C = (F(v,10000) for v in (1,97,100,98,99,175))
    r = K(-K(K(-x/2,y),z),C)
    assert tied(r,b,c)-tied(r,c,b)>F(1,10**6)
    assert score((x,y,z,C,b,c),True)<score((x,y,z,C,c,b),True)
    n = strict = eq = dual = 0
    for p,ratio in [(F(1,100),F(13,8)),(F(8,13)-F(1,100000),F(13,8)),
                    (F(1,3),F(7,4)),(F(1,9),F(2)),(F(1,5),F(9,4))]:
        for a,d in [(1,998),(1,2),(450,777),(990,997),(560,570)]:
            x,y,C,c = F(a,1000)*p,F(d,1000)*p,ratio*p,F(999,1000)*p
            v,u = K(x/2,y),K(-x/2,y)
            h,r,s = (K(-K(l,p),C) for l in (v,u,-u))
            delta = p/10**6
            for b in (h,h-delta,h+delta,r,r-delta,r+delta,s,K(h,c),K(r,c),
                      c-delta,p/100):
                if not 0<b<c or b in (x,y):
                    continue
                seq = (x,y,p,C)
                both = b in (h,r)
                diff = score(seq+(c,b),both)-score(seq+(b,c),both)
                assert diff>=0
                if b>h:
                    assert diff>0
                for l,alpha in ((r,F(1,2)),(s,F(1,10))):
                    if l<b:
                        q = trailer(l,c,b)-trailer(l,b,c)
                        assert tied(l,b,c)-tied(l,c,b)<=alpha*q
                        assert q<=trailer(h,c,b)-trailer(h,b,c)
                n += 1
                strict += diff>0
                eq += b in (h,r,s,K(h,c),K(r,c))
                dual += both
    assert n>100 and 0<strict<n and min(eq,dual)>0
    print('[PASS] weighted V4',n,'pairs,',strict,'strict,',eq,
          'thresholds,',dual,'dual pairs, local counterexample')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('[FAIL] assertions required')
    try:
        check()
    except Exception as exc:
        raise SystemExit('[FAIL] weighted V4 diagnostics ' + type(exc).__name__)
