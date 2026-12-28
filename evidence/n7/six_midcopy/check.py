"""Independent exact examples at the agreement and dissent thresholds."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood
from n7.single.rule import _value

def K(v,h):
    return (h+v)/(2+v*(h-v))

def score(a):
    exact=likelihood("012345",a)[0]
    assert exact==_value(tuple(x.as_integer_ratio() for x in a),4)[0]
    return exact

def check():
    gen=Random(4366)
    n=an=0
    for i in range(400):
        M=Q(gen.randrange(1,999),1000)
        y=M*Q(gen.randrange(1,1000),1000)
        x=y*Q(gen.randrange(1,1000),1000)
        f,u=K(-x/2,y),K(x/2,y)
        q,s=K(u,M),K(-u,M)
        z=[f,f/2,(f+u)/2,u][i%4]
        c=M*Q(gen.randrange(1,1000),1000)
        if i%9==0:c=q
        if i%9==1:c=s
        d=c*Q(gen.randrange(1,1000),1000)
        if i%9==2 and c>s:d=K(-s,c)
        a=(x,y,z,M,c,d)
        if len(set(a))<6:continue
        old=score(a)
        assert ('2' in likelihood("012345",a)[1])==(z>f)
        if c<=s or d<=K(-s,c):
            an+=1
            assert score((*sorted((x,y,z)),M,c,d))>old,a
        else:
            b=tuple(sorted(a))
            rivals=[tuple(b[int(j)-1] for j in word)
                    for word in ('345621','245631','235641','346521','356421','456321')]
            rivals.append((z,x,y,M,c,d))
            for h,j,k in [(z,c,d),(d,c,z),(c,d,z)]:
                rivals.append((*sorted((x,y,h)),M,max(j,k),min(j,k)))
            # Diagnostics also cover positions excluded by earlier theorems.
            assert any(score(v)>old for v in rivals),a
        n+=1
    assert n>=395
    print(f"[PASS] {n} exact agreement copiers, including {an} analytical comparisons")
    x,y,z,M,c,d=(Q(k,1500) for k in (50,997,39,1000,697,683))
    old=score((x,y,z,M,c,d))
    assert score((c,d,y,M,x,z))>old>score((z,x,y,M,c,d))
    print("[PASS] sorting alone can lose, alternative strictly wins")

if __name__=="__main__":
    check()
