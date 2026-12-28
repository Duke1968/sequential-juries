"""Exact fixed-order endpoint tests, independent of the derivative proof."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import joint,rho


def run():
    if not __debug__:
        raise RuntimeError('enable assertions')
    rng = Random(771135)
    count = boundary = crossings = 0

    def test(x,y,z,C,p,d,e):
        nonlocal count,boundary,crossings
        a = sorted((x,y,z,C,p,d,e))
        assert len(set(a))==7 and 0<a[0] and a[-1]<1
        assert x<y<z<p and d>e and a[5]==p and 2*p<=C<=5*p/2
        assert z>=11*p/20

        def value(h,j):
            o = ''.join(str(a.index(w)) for w in (x,y,h,C,j,d,e))
            r = rho(a,o)
            assert joint(a,o)==r,(a,o,'likelihood')
            return r

        assert value(z,p)<value(p,z),(x,y,z,C,p,d,e)
        count += 1
        crossings += (z<d)+(z<e)
        boundary += z==11*p/20

    for i in range(450):
        ratio = rng.choice([Q(2),Q(5,2),Q(rng.randrange(2000,2500),1000)])
        p = rng.choice([Q(1,10**6),Q(1,7),Q(9999,10000)/ratio,Q(rng.randrange(1,1000),1000)/ratio])
        z = p*rng.choice([Q(11,20),Q(999999,1000000),Q(rng.randrange(5501,9999),10000)])
        y = z*rng.choice([Q(1,1000),Q(9999,10000),Q(rng.randrange(1,999),1000)])
        x = y*rng.choice([Q(1,1000),Q(9999,10000),Q(rng.randrange(1,999),1000)])
        while True:
            d,e = sorted([p*Q(n,10000) for n in rng.sample(range(1,10000),2)],reverse=True)
            if len(set((x,y,z,d,e)))==5:
                break
        test(x,y,z,ratio*p,p,d,e)
    # At the new fifth voter's copying boundary after +++-.
    def k(v,h):
        return (v+h)/(2+v*(h-v))

    for p in [Q(1,1000),Q(1,10),Q(3,8)]:
        for x,y in [(p/3,p/2),(p/200,p/10)]:
            for r in [Q(2),Q(21,10)]:
                z = k(-k(k(x/2,y),p),p*r)
                for j in (-1,0,1):
                    test(x,y,z+j*p/10**8,r*p,p,9*p/10,2*p/3)
    assert boundary and crossings
    print('[PASS]',count,'third-fifth exchanges,',boundary,'at 11/20, 12 exact fifth-voter thresholds,',crossings,'suffix rank crossings')


if __name__=='__main__':
    try:
        run()
    except Exception as error:
        print('[FAIL]',type(error).__name__,error)
        sys.exit(1)
