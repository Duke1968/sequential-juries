"""Exact failures of three possible reductions above w=13/16."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "core"))
from exact import Q, abilities, advance, joint, rho, root


def certify(row, den, old, swaps, gap, rival):
    a = tuple(Q(i, den) for i in row)
    ab = abilities(a)
    states = root(ab[int(old[0])])
    for i, k in enumerate(old[1:], 2):
        states, gain = advance(states, ab[int(k)], i)
        if gain <= 0:
            raise SystemExit(f"[FAIL] inactive voter {old} at {i}")

    def score(o):
        p = joint(a, o)
        if p != rho(a, o):
            raise SystemExit(f"[FAIL] scoring {o}")
        return p

    incumbent = score(old)
    if not all(incumbent > score(v)+gap for v in swaps) or score(rival) <= incumbent:
        raise SystemExit(f"[FAIL] comparison {old}")


if __name__ == "__main__":
    certify((140,150,370,380,742,980,1000), 10000, "2465310",
            ("3465120","3465210"), Q(1,10**6), "2456310")
    certify((331,1050,1954,1955,9695,9743,10000), 100000, "2465130",
            ("3465120",), Q(19,10**10), "3465210")
    certify((11,18,19,20,85,99,100), 1000, "2564310",
            ("2546310",), Q(27,10**6), "3456210")
    print("[PASS] three strict, fully informative exchange obstructions")
