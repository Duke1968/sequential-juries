"""Extend the two-active-observation polynomial to a<=5/8, w>=13/16."""
from math import comb

from n7.six_midcopy.pair import lift, test


def check():
    terms = {}
    for (i, k, s), value in test.items():
        if i % 2 or k % 2 != 1:
            raise SystemExit("[FAIL] unexpected parity")
        # Remove w, then substitute a^2=25u/(64(1+u)).
        terms[i//2, (k-1)//2, s] = int(value)*25**(i//2)
    terms = lift(terms, 0, 64)
    terms = lift(terms, 2, 1)
    # Affine move w^2=(169+87v)/256, then v -> v/(1+v).
    degree = max(key[1] for key in terms)
    shifted = {}
    for (i, k, s), value in terms.items():
        for j in range(k+1):
            key = (i, j, s)
            coeff = value*comb(k,j)*169**(k-j)*87**j*256**(degree-k)
            shifted[key] = shifted.get(key,0)+coeff
    out = lift(shifted, 1, 1)
    if not out or min(out.values())<=0:
        raise SystemExit("[FAIL] extended ordering polynomial")
    print(f"[PASS] extended q2 pair region, {len(out)} positive coefficients")


if __name__=="__main__":
    check()

