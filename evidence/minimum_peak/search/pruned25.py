"""An exact obstruction to the direct shortening of the 27-voter word."""

from fractions import Fraction as Q

h = (0, 36, 47, 89, 165, 250, 256)
target = '123455' + '6'*8 + '5' + '1'*10
rival = target[1:] + '1'


def score(w):
    # Work in posterior ticks of 2^-33 and probability denominators 2*h.
    b = 1 << 33
    a = [h[int(i)] << 25 for i in w]
    denom = [1]*26
    for j in reversed(range(25)):
        denom[j] = denom[j+1] * (2*a[j])

    def f(i,y,x):
        if y == 13 or i-y == 13:
            return abs(x)*denom[i]
        v = a[i]
        if abs(x) >= v:
            return 2*v*f(i+1, y+(x>0), x)
        return ((v+x)*f(i+1,y+1,(x+v)//2)
                + (v-x)*f(i+1,y,(x-v)//2))

    return Q(f(0,0,0), b*denom[0])


gap = score(rival) - score(target)
if gap <= Q(24, 10**6):
    raise ArithmeticError("comparison")
print("[PASS] n=25 direct truncation loses by more than 24/10^6 in the limiting model")
