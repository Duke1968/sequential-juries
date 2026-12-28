"""Cross-check integer bounds against integrated signal tails at rational inputs."""
from pathlib import Path
from random import Random
from subprocess import run
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"core"))
from exact import Q, abilities, advance, joint, rho, root, winners

S = 1 << 26


def stopped(a, word):
    def rec(i, r, p, q):
        if r == 4:
            return p
        if i-r == 4:
            return q
        if i == len(word):
            return max(p, q)
        b = a[int(word[i])]
        y = min(Q(1), max(Q(-1), (q-p)/(p+q)/b))
        P = p*((1-y)/2+b*(1-y**2)/4)
        R = q*((1-y)/2-b*(1-y**2)/4)
        return ((rec(i+1, r+1, P, R) if P+R else 0)
                + (rec(i+1, r, p-P, q-R) if p+q-P-R else 0))
    return rec(0, 0, Q(1, 2), Q(1, 2))


def profiles(pad):
    rng = Random(741)
    for j in range(120):
        M = [Q(1, 1000), Q(1, 5), Q(3, 5), Q(99, 100)][j%4]
        while True:
            x, w, c, d, a = [Q(i, 1000) for i in rng.sample(range(1,1000), 5)]
            if max(x, w, c, d, a) < Q(5,6):
                continue
            s = x/2
            lo = (1-s)/(2-M*M*s*(1+s))
            hi = (1+s)/(2+M*M*s*(1-s))
            if pad:
                lo, hi = hi, hi+pad
            z = lo+(hi-lo)*[0, 1, Q(1,10000), Q(9999,10000), Q(1,2)][j%5]
            if d < a:
                d, a = a, d
            q = x, z, w, c, d, a, M*M
            if len(set(q[:6])) == 6:
                break
        # Nonzero-width boxes include endpoints and include cases a_hi > d_lo.
        eps = [0, 3, S//64, S//8, S//4, S//2][(j//4)%6]
        yield q, M, eps


def main(exe, pad):
    cases = list(profiles(pad))
    payload = ""
    for qs, M, eps in cases:
        payload += " ".join(f"{max(0, q*S//1-eps)} {min(S,-((-q*S)//1)+eps)}" for q in qs)+"\n"
    reply = run([exe], input=payload, text=True, capture_output=True, check=True).stdout.splitlines()
    assert len(reply) == len(cases)
    for (qs,M,eps),row in zip(cases, reply):
        x,z,w,c,d,a,t = qs
        old = x*M, M, z*M, w*M, c*M, d*M, a*M
        ab = sorted(old)
        order = "".join(str(ab.index(i)) for i in old)
        truth = joint(ab, order)
        assert truth == rho(ab, order)
        high, *low = map(int, row.split())
        assert (truth-Q(1,2))*S <= high*M
        alt = [stopped(ab, w) for w in ("34562", "34652", "345621", "245631")]
        assert all((z-Q(1,2))*S >= lo*M for z,lo in zip(alt,low))
        assert max(alt) > truth
    a = tuple(Q(i,500) for i in (14,17,39,42,91,93,100))
    raw, moved = "2635140", "2365140"
    p, q = joint(a, raw), joint(a, moved)
    assert p == rho(a, raw) and q == rho(a, moved)
    assert 7718 < (p-q)*10**8 < 7719
    assert winners(a)[0] == ("3456210",)
    third = []
    for z in (400, 401):
        a = tuple(Q(i,1300) for i in (41,43,z,490,872,965,1000))
        order = "4620153"
        ab = abilities(a)
        states = root(ab[4])
        for i, j in enumerate(order[1:], 2):
            states, gain = advance(states, ab[int(j)], i)
            assert gain > 0
        third.append(joint(a, order))
        assert third[-1] == rho(a, order)
    assert 346 < (third[0]-third[1])*10**8 < 347
    print("[PASS] 600 enclosures against integrated signal tails, 120 old-score checks, copying boundaries and two exact counterexamples")


if __name__ == "__main__":
    main(sys.argv[1], Q(sys.argv[2]))
