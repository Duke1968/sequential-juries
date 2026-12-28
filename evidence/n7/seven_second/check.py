"""Independent rational checks including endpoints of the weak-tail screen."""
from fractions import Fraction as F
from itertools import permutations
from n7.core.exact import joint, rho

def test():
    count = 0
    # Entries scale by 1/120 before multiplying by M.
    for x,z,H in [(80,100,45),(80,100,60),(90,100,89),(91,100,90),
                  (110,100,108),(111,114,109),(119,118,117)]:
        for M in [F(1,99), F(7,10), F(99,100)]:
            A = sorted([x,120,z,H,30,29,3])
            signal = [M*a/120 for a in A]
            def order(seq):
                return ''.join(str(A.index(a)) for a in seq)
            v = order([*sorted([x,z,H]),120,30,29,3])
            best = rho(signal,v)
            assert best == joint(signal,v)
            for w,c,d,e in permutations([H,30,29,3]):
                if w==H and H>90:
                    continue
                p = order([x,120,z,w,c,d,e])
                old = rho(signal,p)
                assert old == joint(signal,p) and old < best
                count += 1
    print(f"[PASS] weak-tail insertion, {count} exact comparisons")

if __name__ == "__main__":
    test()
