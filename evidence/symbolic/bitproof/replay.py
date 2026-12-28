"""Replay terminal.txt from the root ordered simplex using Python integers.

Only the terminal path, method and target prescribe the proof. All input
vertices, support coefficients, rational rounding and signs are recomputed.
Usage: python3 symbolic/bitproof/replay.py [path/to/terminal.txt]
"""
import sys
from collections import Counter
from pathlib import Path
from time import monotonic_ns

BITS = 35
S = 1 << BITS
ADO, DADO = "23410", "13420"
EXCHANGE = {"01432": "02431", "02431": "12430", "03421": DADO, "12430": DADO}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def midpoint(a, b):
    """Truncate toward zero, including when the sum is negative."""
    v = a + b
    return v // 2 if v >= 0 else -((-v) // 2)


def ceildiv(a, b):
    return -((-a) // b)


class Support:
    """Two homogeneous linear forms, represented by integer numerators."""
    __slots__ = ('l', 'u', 'low', 'high')

    def __init__(self, l, u=None):
        self.l = l
        self.u = l if u is None else u
        self.low = min(l)
        self.high = max(self.u)
        if len(self.l) != len(self.u) or any(a > b for a, b in zip(self.l, self.u)):
            raise ValueError("crossed support coefficients")

    def scalar(self, k):
        return Support([k*S] * len(self.l))

    def unit_range(self):
        return Support([0] * len(self.l), [S] * len(self.l))

    def __neg__(self):
        return Support([-x for x in self.u], [-x for x in self.l])

    def __add__(self, other):
        if type(other) is int:
            k = S*other
            return Support([v+k for v in self.l], [v+k for v in self.u])
        return Support([a+b for a, b in zip(self.l, other.l)],
                       [a+b for a, b in zip(self.u, other.u)])

    __radd__ = __add__

    def __sub__(self, other):
        if type(other) is int:
            return self + (-other)
        return Support([a-b for a, b in zip(self.l, other.u)],
                       [a-b for a, b in zip(self.u, other.l)])

    def __rsub__(self, other):
        k = S*other
        return Support([k-v for v in self.u], [k-v for v in self.l])

    def __truediv__(self, k):
        require(type(k) is int and k > 0, "invalid divisor")
        return Support([v//k for v in self.l], [-((-v)//k) for v in self.u])

    def __mul__(self, b):
        if type(b) is int:
            l, u = (self.l, self.u) if b >= 0 else (self.u, self.l)
            return Support([v*b for v in l], [v*b for v in u])
        a = self
        da, db = a.high - a.low, b.high - b.low
        if not da or not db:
            c, f = (a.low, b) if not da else (b.low, a)
            l, u = (f.l, f.u) if c >= 0 else (f.u, f.l)
            return Support([c*x//S for x in l], [ceildiv(c*x, S) for x in u])

        c, d = midpoint(a.low, a.high), midpoint(b.low, b.high)
        shift = max(-BITS, min(BITS, db.bit_length() - da.bit_length()))
        r, s = 1 << max(0, shift), 1 << max(0, -shift)
        # ab = cb + d(a-c) + (a-c)(b-d). Bound the final product
        # by the two Jensen majorants for the signed squares.
        divisor = 4*r*s
        l, u = [], []
        for al, au, bl, bu in zip(a.l, a.u, b.l, b.u):
            vl, vu = r*(al-c), r*(au-c)
            wl, wu = s*(bl-d), s*(bu-d)
            minus = max(wu-vl, vu-wl)
            plus = max(vu+wu, -vl-wl)
            low = c*(bu if c < 0 else bl) + d*((au if d < 0 else al)-c)
            high = c*(bl if c < 0 else bu) + d*((al if d < 0 else au)-c)
            # Single rational division equals rounding the square residual
            # upward before the final lattice rounding.
            l.append((low*divisor-minus**2)//(divisor*S))
            u.append(ceildiv(high*divisor+plus**2, divisor*S))
        return Support(l, u)

    __rmul__ = __mul__


def either(a, b):
    return Support(list(map(min, a.l, b.l)), list(map(max, a.u, b.u)))


def positive(a):
    return Support(a.l if sum(a.l) >= 0 else [0]*len(a.l),
                   [max(0, v) for v in a.u])


def physical(a, minimum=0, maximum=S):
    """Select each lower/upper support whole, then weaken any crossings."""
    l, u = a.l, a.u
    if a.low < minimum and (sum(l) <= len(l)*minimum or max(l)+a.low < 2*minimum):
        l = [minimum]*len(l)
    if a.high > maximum and (sum(u) >= len(u)*maximum or min(u)+a.high > 2*maximum):
        u = [maximum]*len(u)
    return Support(list(map(min, l, u)), list(map(max, l, u)))


def square(a):
    m = midpoint(a.low, a.high)
    return Support([m*(2*x-m)//S for x in (a.u if m < 0 else a.l)],
                   [ceildiv(max(-l, u)**2, S) for l, u in zip(a.l, a.u)])


def reciprocal(a):
    require(a.low > 0, "nonpositive denominator support")
    tangent = S*S // midpoint(a.low, a.high)
    slope = ceildiv(tangent*tangent, S)
    return Support([2*tangent-ceildiv(slope*x, S) for x in a.u],
                   [ceildiv(S*S, x) for x in a.l])


def unit_ratio(x, y):
    return x.unit_range() if y.low <= 0 else physical(x*reciprocal(y))


def capped(k, z):
    if z.low <= 0:
        return z.unit_range()
    gap = z-k
    if gap.low >= 0:
        return physical(k*reciprocal(z))
    if gap.high <= 0:
        return z.scalar(1)
    return physical(1-positive(gap)*reciprocal(z))


def gain(q, k):
    if (q-k).high <= 0 or q.high <= 0:
        return q.scalar(0)
    a = sum(max(0, x) for x in q.l)
    b = sum(max(0, x) for x in k.u)
    r = S-b*S//a if a > b else 0
    l = [(r*(2*S-r)*x - 2*r*S*y)//(4*S*S) for x, y in zip(q.l, k.u)]
    if max(l) <= 0:
        l = [0]*len(l)
    if min(q.u) >= 0 and k.low >= 0:
        u = [ceildiv((x-y)**2, 4*x) if x > y else 0 for x, y in zip(q.u, k.l)]
    else:
        u = [ceildiv(x, 4) for x in q.u]
    return Support(l, u)


def mix(p, a, b):
    # Among ties retain the first formula, separately for the two sides.
    choices = (b+p*(a-b), p*a+(1-p)*b, either(a, b))
    return Support(max(choices, key=lambda f: f.low).l,
                   min(choices, key=lambda f: f.high).u)


def state(x, y, t):
    v = x/2
    D, E = 2+t*v*(y-v), 2-t*v*(y+v)
    return (physical((1+unit_ratio(v, y))*D/4, S//2, 27*S//32),
            physical((y+v)*reciprocal(D), 0, 3*S//4),
            physical((y-v)*reciprocal(E), 0, S//2))


def third(v, t):
    D = 2+t*v*(1-v)
    return D, physical((1+v)*D/4), physical((1+v)*reciprocal(D), S//8, 3*S//4)


def value(x, y, z, w, t):
    P, U, M = state(x, y, t)
    X, Y = square(x), square(y)
    L = square(8-t*X)-4*square(t)*X*Y
    baseline = (6*X+8*Y-t*X*(X+4*Y))*reciprocal(L)/2

    def suffix(v, s):
        _, mass, k = third(v, t)
        if (z-k).high <= 0:
            return z.scalar(0)
        A = z-s*k
        D = 2-s*t*k*(z+s*k)
        H = gain(w*D, positive(A) if s == 1 else A)
        return mass*(gain(z, k)+(1-s*capped(k, z))*H/4)

    return baseline + mix(P, suffix(-U, -1), suffix(-M, 1)+suffix(M, 1))


def prefix_diff(x, y, X, Y, t, first):
    v, V = x/2, X/2
    L = reciprocal(square(8-t*square(x))-4*square(t*x*y))
    K = reciprocal(square(8-t*square(X))-4*square(t*X*Y))
    U = reciprocal(2+t*v*(y-v))*reciprocal(2+t*V*(Y-V))
    M = reciprocal(2-t*v*(y+v))*reciprocal(2-t*V*(Y+V))
    if first:
        i, j, k = t*square(x), t*square(X), t*square(y)
        d = 192-64*k+16*square(k)-(32+4*k)*(i+j)+(5+4*k)*i*j
        return ((x+X)*d*L*K,
                (2+t*(square(y)-square(v)-v*V-square(V)))*reciprocal(y)/8,
                (2-t*(square(y)-y*(v+V)-v*V))*U/2,
                -(2-t*(square(y)+y*(v+V)-v*V))*M/2)
    h, g = 4-t*square(x), 2*(1-t*square(v))
    return (4*(y+Y)*square(h)*h*L*K,
            -unit_ratio(v, y)*(2-t*(square(v)+y*Y))*reciprocal(Y)/4,
            g*U, g*M)


def continuation(z, w, Z, W, t, dz, dw, p, P, v, V, dp, dv, s):
    D, a, k = third(v, t)
    if (z-k).high <= 0:
        return z.scalar(0)
    E, b, K = third(V, t)
    dm = dp*a + P*dv*(2+t*(1-square(v)-square(V)-v*V))/4
    dk = dv*(2-t*(1-v-V-v*V))*reciprocal(D)*reciprocal(E)
    r, R = capped(k, z), capped(K, Z)
    f = gain(z, k)
    if (z-k).low >= 0:
        df = ((1-r*R)*dz-(2-r-R)*dk)/4
    else:
        df = ((1-square(r))*dz-2*(1-r)*dk)/4

    A = z-s*k
    D = 2-s*t*k*(z+s*k)
    B = w*D
    if (B-A).high > 0 and w.high > 0:
        q = 1-s*r
        Q = 1-R if s == 1 else 1+K*reciprocal(Z)
        C = positive(A) if s == 1 else A
        H = gain(B, C)
        h = unit_ratio(positive(B-C), B)
        dD = -t*(s*k*dz+(s*Z+k+K)*dk)
        dB = dw*D+W*dD
        dA = dz-s*dk
        dq = s*(r*dz-dk)*reciprocal(Z)
        dH = physical(h*(2-h))*dB/4-h*dA/2
        d5 = (Q*dH+H*dq)/4
        if s == 1 and (z-k).low < 0:
            d5 = either(z.scalar(0), d5)
        f = f + q*H/4
        df = df + d5
    return dm*f+(P*b)*df


def secant(old, new, i, j):
    x, y, z, w, t = old
    X, Y, Z, W, _ = new
    dz, dw = (z.scalar(-int(j == position)) for position in (3, 4))
    p, u, m = state(x, y, t)
    P, U, M = state(X, Y, t)
    result, dp, du, dm = prefix_diff(x, y, X, Y, t, i == 0)
    for args in ((p, P, -u, -U, dp, -du, -1),
                 (1-p, 1-P, -m, -M, -dp, -dm, 1),
                 (1-p, 1-P, m, M, -dp, dm, 1)):
        result = result + continuation(z, w, Z, W, t, dz, dw, *args)
    return result


def vertices(groups):
    points = [()]
    for length, origin, scale in groups:
        points = [row+(origin,)*j+(origin+scale,)*(length-j)
                  for j in range(length+1) for row in points]
    return [Support(list(column)) for column in zip(*points)]


def children(groups):
    weights = (2, 3, 4, 4, 1)
    end = 0
    scores = []
    for length, _, scale in groups:
        end += length
        scores.append(weights[end-1]*scale)
    j = scores.index(max(scores))
    length, origin, scale = groups[j]
    require(scale > 1 and scale % 2 == 0, "invalid bisection")
    half = scale//2
    for k in range(length+1):
        blocks = [(k, origin, half), (length-k, origin+half, half)]
        yield str(k), groups[:j] + [b for b in blocks if b[0]] + groups[j+1:]


def derive(rival, kind, target, groups):
    *ranks, t = vertices(groups)

    def at(order):
        return tuple(ranks[int(order[j])] for j in (0, 1, 3, 4)) + (t,)

    old = at(rival)
    slack = 4-8*old[2]-3*old[1]
    if kind == 'inactive':
        require(target == ADO and slack.low >= 0, "invalid inactive test")
        return slack.l
    new = at(target)
    if kind == 'direct':
        require(target in (ADO, DADO), "invalid direct target")
        result = value(*new)-value(*old)
    else:
        require(kind == 'secant' and target == EXCHANGE[rival], "invalid exchange")
        i, j = [k for k in range(5) if rival[k] != target[k]]
        require(i in (0, 1) and j in (3, 4) and target[i] == rival[j] and
                target[j] == rival[i] and target[i] > rival[i], "invalid swap")
        result = secant(old, new, i, j)
    require(result.low > 0, "nonpositive derived lower bound")
    return result.l


def replay(path):
    # A prefix tree rejects duplicate, overlapping and missing terminal paths.
    roots = {rival: {} for rival in EXCHANGE}
    for line in path.read_text().splitlines():
        rival, key, kind, target, n, *coeff = line.split()
        require(len(coeff) == int(n), "invalid arity")
        node = roots[rival]
        for digit in key:
            node = node.setdefault(digit, {})
        require("leaf" not in node, "duplicate terminal")
        node["leaf"] = kind, target, list(map(int, coeff))

    counts = Counter()
    terms = 0

    def visit(rival, key, groups, node):
        nonlocal terms
        label = f"{rival} {key}"
        if "leaf" in node:
            require(len(node) == 1, f"overlap at {label}")
            kind, target, expected = node["leaf"]
            try:
                actual = derive(rival, kind, target, groups)
            except Exception as exc:
                raise ValueError(f"{label} {kind}: {exc}") from None
            if actual != expected:
                idx = next((i for i, pair in enumerate(zip(actual, expected))
                            if pair[0] != pair[1]), "length")
                raise ValueError(f"{label} {kind} coefficient {idx}")
            counts[kind] += 1
            terms += len(actual)
            return
        sub = dict(children(groups))
        require(set(node) == set(sub), f"incomplete partition at {label}")
        for digit, child in sub.items():
            visit(rival, key+digit, child, node[digit])

    for rival, root in roots.items():
        visit(rival, "", [(4, 0, S), (1, 0, S)], root)
    return counts, terms


if __name__ == '__main__':
    try:
        require(len(sys.argv) <= 2, "expected at most one certificate path")
        start = monotonic_ns()
        counts, terms = replay(Path(sys.argv[1]) if len(sys.argv) == 2
                               else Path(__file__).with_name('terminal.txt'))
        ms = (monotonic_ns()-start)//1_000_000
        print(f"[PASS] {sum(counts.values())} charts, {counts['inactive']} inactive, "
              f"{counts['direct']} direct, {counts['secant']} secant, "
              f"{terms} matching integer coefficients, {ms} ms")
    except Exception as exc:
        sys.exit(f"[FAIL] {type(exc).__name__} {exc}")
