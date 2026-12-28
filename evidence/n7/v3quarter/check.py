"""Mode 1 checks, including profiles with x < e < d."""
from fractions import Fraction as Q
from random import Random
from subprocess import check_output
from sys import argv
from n7.five_last.witnesses import likelihood


def main():
    if not __debug__:
        raise RuntimeError('assertions disabled')
    S = 2**26
    rng = Random(346523)
    rows, ref = [], []
    openers = 0
    for j in range(192):
        y,z,c = sorted(rng.sample(range(513,1024),3))
        if 13*c < 8192:
            c = 900
        d = rng.randint(4,256)
        x,e = rng.sample(range(1,d),2)
        openers += x<e
        m = Q(rng.randint(1,1023),1024)
        a = tuple(m*u/1024 for u in (x,y,z,1024,c,d,e))
        old = likelihood("0123456",a)[0]
        new = likelihood("0143256",a)[0]
        if new<=old:
            assert max(likelihood(o,a)[0] for o in ('1243506','0243156','5243106')) > old
        # Probe ratio is rounded down, so compare at this exact seventh value.
        r = Q((S*e)//d,S)
        a = a[:6]+(a[5]*r,)
        change = likelihood('0143256',a)[0]-likelihood('0123456',a)[0]
        ref.append(4*change/(a[4]-a[2]))
        rows.append(' '.join(map(str, [*(i*(S//1024) for i in (x,y,z,c,d)),int(S*r),int(S*m*m)])))
    out = check_output([argv[1]],input='\n'.join(rows)+'\n',text=True).splitlines()
    assert len(out)==len(ref)
    for s,h in zip(out,ref):
        values = [Q(int(v),S) for v in s.split()]
        assert len(values)==3 and max(values)<=h
    print(f'[PASS] {len(out)} mode 1 examples, {openers} weakest openers, {3*len(ref)} exact secants')


if __name__=='__main__':
    main()
