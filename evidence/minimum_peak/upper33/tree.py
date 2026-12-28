"""Exact score and derivatives for the exceptional words. No floating point."""
from fractions import Fraction as Q
from pathlib import Path

K = 16
H = 16
M = dict(a=5, b=10, c=24, d=5, e=13, U=64)
TARGET = 'abc' + 'U'*H + 'de'
WORDS = Path(__file__).with_name('exceptions.txt').read_text().split()
EXTRAS = [w for w in WORDS if w != TARGET]


def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def evaluate(w):
    n = len(w)
    B = 64 << n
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
            require(w != TARGET or (i >= n-2 and abs(x) != a), 'unexpected copying')
            f, d = visit(i+1, y+(x > 0), x, mass*(4*a))
            return f*4*a, d*4*a
        u, v = a+x, a-x
        f, j = visit(i+1, y+1, u//2, mass*2*u)
        g, l = visit(i+1, y, -v//2, mass*2*v)
        if w == TARGET and w[i] == 'U':
            gradient[i] += mass*(a*(u*j-v*l)-2*x*(f-g))
        return 2*(u*f+v*g), 2*(f-g)+u*j+v*l

    score = visit(0, 0, 0, 1)[0]
    loss = 1-Q(score, den[0]*B)
    return loss, {i+1: Q(g, den[0]*A[i]) for i, g in enumerate(gradient) if w[i] == 'U'}


def main():
    require(len(WORDS)==22 and TARGET in WORDS and len(set(WORDS)) == len(WORDS), 'exceptions')
    require(all(sorted(w)==sorted(TARGET) and w.index('a') < w.index('d') for w in WORDS), 'types')
    loss, g = evaluate(TARGET)
    diff = g[K+2]-max(v for i, v in g.items() if i <= K+1)
    require(loss * (2**55) < 228115430492774, 'deficit')
    require(diff > Q(1, 4096), 'derivatives')
    print('[PASS] target deficit upper ticks', -((-loss*(2**55))//1), 'derivative margin times 10^9 >=', diff*10**9//1,flush=True)
    delta,challenger = min((evaluate(w)[0]-loss,w) for w in EXTRAS)
    require(delta > Q(1,2**24), 'challenger '+challenger+' gap ticks '+str(delta*2**55//1))
    print('[PASS]',len(EXTRAS),'exceptional rivals, minimum gap ticks >=',delta*2**55//1,challenger)


if __name__ == '__main__':
    try:
        main()
    except ArithmeticError as err:
        raise SystemExit(f'[FAIL] {err}')
