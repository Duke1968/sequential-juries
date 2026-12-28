"""Extend the two-active-observation polynomial to a<=3/4, w>=7/8."""
from math import comb

from n7.six_midcopy.pair import lift, test


def check():
    terms = {}
    for (i, k, s), value in test.items():
        if i % 2 or k % 2 != 1:
            raise SystemExit("[FAIL] unexpected parity")
        # Remove w, then substitute a^2=9u/(16(1+u)).
        terms[i//2, (k-1)//2, s] = int(value)*9**(i//2)
    terms = lift(terms, 0, 16)
    terms = lift(terms, 2, 1)
    # Affine move w^2=(49+15v)/64, then v -> v/(1+v).
    degree = max(key[1] for key in terms)
    shifted = {}
    for (i, k, s), value in terms.items():
        for j in range(k+1):
            key = (i, j, s)
            coeff = value*comb(k,j)*49**(k-j)*15**j*64**(degree-k)
            shifted[key] = shifted.get(key,0)+coeff
    out = lift(shifted, 1, 1)
    if not out or min(out.values())<=0:
        raise SystemExit("[FAIL] extended ordering polynomial")
    print(f"[PASS] extended q0 pair region, {len(out)} positive coefficients")


if __name__=="__main__":
    check()

