"""Rational check of the right derivative at zero in the signed comparison."""
from fractions import Fraction as Q


def deficit(box):
    (w,W),(c,C),(t,T)=box
    if w>C or 4*t*w*w>1:return Q(0)
    c=max(w,c)
    W=min(W,C)
    T=min(T,1/(4*w*w))
    den=2+T*W*(C-w)
    H=(c+w)/den
    slope=(1+t*(2*w-C)*H)/den
    cost=(2+t*(C*C-3*w*w))/(2*(w+c))
    assert slope>0 and cost>=0
    # If the coefficient above is negative, upper bound the ratio using
    # the minimum derivative multiplier, and conversely when positive.
    v=cost-slope/(1-H)
    a=max(w,2*w*(1-2*T*W*W))
    b=2*W*(1-2*t*w*w)
    g=min(3,2+4*T*W*W)
    top=max(0,g+(a if v<0 else b)*v)
    return top*((1-H)**2/4+(1-H)/8)+g*(C-w)**2/(8*c)+b*(1-w/C)/32


def run():
    init=((Q(13,16),Q(7,8)),(Q(13,16),Q(1)),(Q(0),Q(64,169)))
    todo=[(init,0)]
    leaves=deep=0
    while todo:
        row,n=todo.pop()
        if deficit(row)<Q('.023'):
            leaves+=1
            deep=max(n,deep)
            continue
        if n>88 or leaves>500000:raise AssertionError((row,n,leaves))
        i=max(range(3),key=lambda j:(row[j][1]-row[j][0])*(4,4,1)[j])
        a,b=row[i]
        m=(a+b)/2
        todo.extend((row[:i]+(p,)+row[i+1:],n+1) for p in ((a,m),(m,b)))
    print('[PASS] signed slope deficit < .023,',leaves,'boxes depth',deep)


if __name__=='__main__':
    try:
        if not __debug__:raise RuntimeError('enable assertions')
        run()
    except Exception as err:
        print('[FAIL]',type(err).__name__,err)
        raise SystemExit(1)
