"""Check the q=2 strongest-third bounds against direct conditional likelihoods."""
from fractions import Fraction as Q
from random import Random
from subprocess import run
from sys import argv

from n7.five_last.witnesses import likelihood


def samples():
    rng = Random(2718)
    words = ("2463510","2563410","2564310","3462510","3562410","4562310")
    for top in 0,1:
        for word in (words[3:] if top else words):
            for i in range(12):
                M = Q(rng.randrange(3,64),64)
                lo = (504 if i%2 else 448) if top else 257
                while True:
                    hh = sorted(Q(u,512) for u in rng.sample(range(lo,512),4))
                    if top or (hh[int(word[3])-2]<=Q(7,8) and hh[-1]>Q(2,3)):
                        break
                d = (Q(1,256),Q(1,128),Q(1,16),Q(3,16),Q(7,16),Q(1,2))[i%6]
                e = d*Q(rng.randrange(1,16),16)
                yield top, word, M, [e,d,*hh,Q(1)]


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    S = 1<<26
    profiles = list(samples())
    def row(p):
        top,word,M,q = p
        vals = [q[int(k)] for k in word.replace("6","")]+[M*M]
        assert all((v*S).denominator==1 for v in vals)
        return str(top)+" "+" ".join(f"{int(v*S)} {int(v*S)}" for v in vals)
    data = "\n".join(map(row,profiles))+"\n"
    out=run(argv[1:],input=data,text=True,stdout=-1,check=True).stdout.splitlines()
    assert len(out)==len(profiles)
    n=m=j=0
    for case,line in zip(profiles,out):
        top,word,M,q=case
        a=[M*u for u in q]
        low,ok=map(int,line.split())
        old=likelihood(word,a)[0]
        if top:
            rival=word[3]+word[:2]+"6"+word[4:]
            fresh=likelihood(rival,a)[0]
            assert M*Q(low,S)*(1-q[2])<=4*(fresh-old)
            n+=1
            if q[1]<=Q(1,256):
                assert likelihood(word[:5],a)[0]==old
                assert likelihood(rival[:5],a)[0]==fresh
                j+=1
        if ok:
            cut=5 if q[1]<=Q(1,16) else 7
            raised=[M/16,M/16]+a[2:] if cut==5 else a
            rivals=("3456210","2456310","2356410","2346510")
            assert max(likelihood(o[:cut],a)[0] for o in rivals)>likelihood(word,raised)[0]>=old
            m+=1
    assert n and m and j
    print(f"[PASS] q2third {m} centered wins, {n} integrated bounds, {j} zero terminal pairs")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        import traceback
        line=traceback.extract_tb(exc.__traceback__)[-1].lineno
        print(f"[FAIL] q2third {type(exc).__name__} at line {line}")
        raise SystemExit(1) from None
