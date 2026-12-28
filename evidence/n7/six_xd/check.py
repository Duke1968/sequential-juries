"""Independent likelihood and contact-surface checks for the weakest opener."""
from fractions import Fraction as F
from random import Random
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood
from n7.six_front.check import reliability


def K(v,h,t):
    return (v+h)/(2+t*v*(h-v))


def run():
    for Y,Z in ((770,860),(855,874)):
        M = F(1,3)
        y,z = F(Y,1000),F(Z,1000)
        for n in (128,512,4096,10**7):
            d,x = F(1,n),F(1,2*n)
            c = K(K(y/2,z,M*M),1,M*M)+d/4
            old = tuple(M*a for a in (x,y,z,1,c,d))
            ranks = sorted(old)
            word = ''.join(str(1+ranks.index(a)) for a in old)
            exact,active = likelihood(word, (0,)+tuple(ranks))
            assert '2' in active and exact == reliability(old), old
            assert reliability((M*d,*old[1:5],M*x)) > exact, old
    g = Random(726)
    discarded = 0
    for word in ('125643','135642','145632'):
        for i in range(80):
            a = [F(k,1200) for k in sorted(g.sample(range(1,1000),5))]+[F(1000,1200)]
            if i%2:
                a[0] = a[1]-F(1,10**7)
            seq = tuple(a[int(k)-1] for k in word)
            old,active = likelihood(word,(0,*a))
            assert old == reliability(seq), seq
            if word[5] not in active:
                discarded += 1
                continue
            x,y,z,M,c,d = seq
            if reliability((d,y,z,M,c,x)) <= old:
                assert any(likelihood(r,(0,*a))[0]>old for r in (
                    '345621','245631','235641','346521','356421','456321')), seq
    print("[PASS] eight contact profiles, 240 rational tests,",discarded,"uninformative last ballots")


if __name__ == "__main__":
    try:
        run()
    except AssertionError as err:
        print("[FAIL] first-sixth",err)
        sys.exit(1)
