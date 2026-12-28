"""Exact score and derivatives for the 27-voter witness. No floating point."""
from fractions import Fraction as Q

K = 13
M = {str(i+1): v for i,v in enumerate([144,188,356,660,1000,1024])}
TARGET = '123455666666666511111111111'
def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def evaluate(w):
    n = len(w)
    B = 1024 << n
    A = [M[c] << n for c in w]
    den = [1]*(n+1)
    gradient = [0]*n
    for i in reversed(range(n)):
        den[i] = den[i+1]*(4*A[i])

    def visit(i, y, x, mass):
        if i == n or y > K or i-y > K:
            require(x != 0, 'zero terminal')
            return abs(x)*den[i], (den[i] if x > 0 else -den[i])
        a = A[i]
        if abs(x) >= a:
            require(w != TARGET or (abs(x) != a), 'unexpected copying')
            f, d = visit(i+1, y+(x > 0), x, mass*(4*a))
            return f*4*a, d*4*a
        u, v = a+x, a-x
        f, j = visit(i+1, y+1, u//2, mass*2*u)
        g, l = visit(i+1, y, -v//2, mass*2*v)
        if w == TARGET and w[i] == '6':
            gradient[i] += mass*(a*(u*j-v*l)-2*x*(f-g))
        return 2*(u*f+v*g), 2*(f-g)+u*j+v*l

    score = visit(0, 0, 0, 1)[0]
    loss = 1-Q(score, den[0]*B)
    return loss, {i+1: Q(g, den[0]*A[i]) for i, g in enumerate(gradient) if w[i] == '6'}


loss, derivative = evaluate(TARGET)
best = max(derivative[i] for i in range(1, 15) if i in derivative)
require(1-loss > Q(9806616989, 10**10), 'target score')
require(derivative[15] - best > Q(1, 4096), 'peak margin')
print('[PASS] target score > 9806616989/10^10, derivative advantage > 1/4096')
print('[PASS] derivative advantage floor in billionths', int((derivative[15]-best)*10**9))
