"""Finite adversarial screen. Use exact conditional probabilities to judge witnesses."""
import itertools
import os
import sys
from fractions import Fraction as Q
from pathlib import Path

root = Path(__file__).resolve().parents[1]
venv = root / ".venv" / "bin" / "python3"
if __name__ == "__main__" and venv.exists() and Path(sys.prefix) != root / ".venv":
    os.execv(venv, [str(venv), *sys.argv])

ADO, DADO = "23410", "13420"
orders = tuple(map("".join, itertools.permutations("01234")))


def exact(a, order):
    """Unnormalized joint probabilities under A, B. Stop at a majority."""
    def step(i, yes, p, q):
        if yes == 3:
            return p
        if i - yes == 3:
            return q
        b = a[int(order[i])]
        tau = (q-p)/((p+q)*b)
        if tau >= 1:
            return step(i+1, yes, p, q)
        if tau <= -1:
            return step(i+1, yes+1, p, q)
        m, d = (1-tau)/2, b*(1-tau*tau)/4
        P, R = p*(m+d), q*(m-d)
        return step(i+1, yes+1, P, R) + step(i+1, yes, p-P, q-R)
    return step(0, 0, Q(1, 2), Q(1, 2))


def check():
    if not __debug__: raise RuntimeError("Assertions required")
    import numpy as np
    import sympy as sp
    from scipy.stats import qmc
    sys.path.insert(0, str(root / "proactivity" / "ado-n5"))
    from early20_common import rho
    b, u = sp.symbols("b u")
    m, d = (1+u/b)/2, b*(1-(u/b)**2)/4
    assert sp.cancel((u*m+d)/(m+u*d) - (u+b)/(2+b*u-u*u)) == 0
    refs = [(15,16,17,20,25), (38,39,40,52,62), (10,30,50,70,90),
            (1,2,4,8,16), (1,25,49,50,99), (95,96,97,98,99)]
    count = 0
    def compare(a, rivals):
        nonlocal count
        x, y = exact(a, ADO), exact(a, DADO)
        for rival in rivals:
            z = exact(a, rival)
            count += 1
            if z > max(x,y):
                raise ValueError(f"a={list(map(str,a))}, order={rival}, strict excess={z-max(x,y)}")
        return y-x
    for i, row in enumerate(refs):
        delta = compare(tuple(Q(x,100) for x in row), orders)
        if i < 2:
            assert delta > 0
    s = qmc.Sobol(5, scramble=True, seed=5012).random_base2(10)
    a = np.sort(s, axis=1)
    # Coalescences, the small-ability corner and both sides of the herding kink.
    tight = 1 - (1-a)**5
    kink = a.copy()
    kink[:,2] = a[:,4]*(.5 + (s[:,0]-.5)*1e-6)
    corner = a.copy()
    corner[:,:3] *= 1e-3
    corner[:,3] = a[:,4]*(1-1e-5*s[:,0])
    points = np.concatenate([a, tight, a**3, np.sort(kink, axis=1), corner])
    den = 10**12
    grid = np.rint(points*den).astype(np.int64)
    grid = grid[(grid[:,0]>0) & (grid[:,4]<den) & (np.diff(grid,axis=1)>0).all(axis=1)]
    a = grid/den
    best = np.maximum(rho(a,ADO),rho(a,DADO))
    for order in orders:
        if order in (ADO, DADO):
            continue
        # The archived gain formula assumes the last pair is descending.
        if order[3] < order[4]:
            continue
        gap = rho(a,order)-best
        assert np.isfinite(gap).all()
        indices = {int(np.argmax(gap)), *np.where(gap>1e-13)[0]}
        for i in indices:
            vector = tuple(Q(int(x),den) for x in grid[i])
            compare(vector, [order])
            assert abs(float(exact(vector,order))-float(gap[i]+best[i])) < 2e-14
    print(f"[PASS] {len(grid)} adversarial vectors × 58 rivals, {count} exact comparisons including 6 full permutation scans, posterior identity")


if __name__ == "__main__":
    try:
        check()
    except Exception as error:
        print(f"[FAIL] {type(error).__name__} {error}")
        sys.exit(1)
