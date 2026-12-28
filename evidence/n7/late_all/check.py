"""Exact checks for the late-position wedge. No box enumeration enters the proof."""
from fractions import Fraction as Q
from pathlib import Path
import sys
from random import Random

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "core"))
from exact import abilities, advance, joint, rho, root


def constants():
    H, q = Q(2,5), Q(5,6)
    G = 7*H**2/16 + Q(3,400)
    assert G == Q(31,400) < min((1-H)**2/4, Q(7,64))
    assert Q(1,25)+Q(3,400) < (1-H)**2/4
    assert (q*q-H*H)*(3-3*H*H)/16 > Q(1,12)
    assert Q(2,3)*Q(9,16)*Q(3,4)**2 > Q(3,4)*Q(71,400)
    def bound(t):
        return ((Q(3,4)-t/12)*Q(175,256)
                -(Q(3,4)-t/4+t*t/16)*Q(171,400))
    c = bound(Q(0))
    b = (bound(Q(1))-bound(Q(-1)))/2
    a = bound(Q(1))-b-c
    assert a == -Q(171,6400) and b == Q(3833,76800) and c == Q(4917,25600)
    assert c-b*b/(4*a) < Q(7,32)
    loss = ((1-H)**2 + (q*q-H*H)*(1-H*H)/4)/8
    assert (Q(7,32)+Q(7,8)*Q(4,27))*H*H < loss
    assert (1-Q(3,4)**5)*H*H-(1-H)**2/8 < (Q(1,4)-Q(7,8)*Q(4,27))*q*q


def ado4(a):
    bs = abilities(a)
    states = root(bs[3])
    score = Q(1,2)+a[3]/4
    for j, i in enumerate((4,5,6),2):
        states, gain = advance(states, bs[i], j)
        score += gain
    return score


def profiles():
    rnd = Random(192561)
    count = deferred = 0
    for n in range(45):
        if n % 3 == 0:
            weak = [3996,3997,3998,3999,4000]
        elif n % 3 == 1:
            weak = [1,4,20,150,4000]
        else:
            weak = sorted(rnd.sample(range(1,4001),5))
        high = (8334,9999,9053)[(n//3)%3]
        den = (10001,12500,100000)[(n//9)%3]
        a = tuple(Q(i,den) for i in weak+[high,10000])
        lower = ado4(a)
        for j in (0,1,2,3,4,6):
            digits = list('01234')
            rnd.shuffle(digits)
            digits.insert(j if j<5 else 5, '5')
            digits.insert(5, '6')
            old = ''.join(digits)
            seventh = old[:5]+old[6]+old[5]
            base, other = rho(a,old), rho(a,seventh)
            assert joint(a,old) == base >= other == joint(a,seventh)
            if j <= 3:
                k = max(j+1,3)
                new = old[:k]+''.join(sorted(old[k:],reverse=True))
                if j==3 and 2*a[int(old[1])] <= a[int(old[0])]:
                    new = new[0]+new[2:]+new[1]
                    deferred += 1
                assert base < rho(a,new) == joint(a,new), (a,old,new)
            else:
                assert base < lower <= joint(a,'3456210'), (a,old)
            count += 1
    assert deferred
    return count, deferred


if __name__ == "__main__":
    try:
        if not __debug__: raise RuntimeError("enable assertions")
        constants()
        n, d = profiles()
        print(f"[PASS] exact scalar bounds, {n} sixth comparisons and seventh swaps, {d} deferrals")
    except Exception as exc:
        print("[FAIL]",type(exc).__name__,str(exc)[:240])
        raise SystemExit(1)
