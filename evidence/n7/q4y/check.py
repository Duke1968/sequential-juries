"""Compare interval bounds to independent stopped joint likelihoods on a test grid."""
from fractions import Fraction as Q
import subprocess
import sys
from pathlib import Path
from random import Random
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from n7.five_last.witnesses import likelihood
S=2**26

def cases():
    rand=Random(398020)
    for j in range(4):
        for i in range(120):
            big=Q(rand.randint(6302,10239),10240)
            small=Q(rand.randint(5121,int(10240*big)-1),10240)
            y,w=(big,small) if j<2 else (small,big)
            x,z,l=[Q(k,10240) for k in rand.sample(range(1,5121),3)]
            M=(Q(1,10**4),Q(1,2),Q(99999,10**5))[i%3]
            v=lambda q:(y+q)/(2+M*M*q*(y-q))
            m,U=v(-x/2),v(x/2)
            for r in (m,U,z):
                if r>Q(1,2) or r<m:continue
                yield j,M,(x,y,r,w,l,M*M),int(r==m or r==U)

def check():
    if not __debug__:raise RuntimeError('assertions disabled')
    tests=list(cases())
    def box(j,inputs):
        def pair(q):
            return f'{q*S//1} {-((-q*S)//1)}'
        return str(j)+' '+' '.join(map(pair,inputs))+'\n'
    text=''.join(box(j,b) for j,M,b,tie in tests)
    lines=subprocess.run([sys.argv[1]],input=text,text=True,capture_output=True,check=True).stdout.splitlines()
    assert len(tests)==len(lines)
    ties=0
    for (j,M,b,tie),line in zip(tests,lines):
        x,y,z,w,l,t=b
        a=tuple(M*r for r in (x,y,z,1,w,l,l))
        old='0123546' if j%2 else '0123456'
        alt=('0413' if j<2 else '0143')+('25' if z>=l else '52')
        g,u,h=(Q(int(v),S) for v in line.split())
        A,B,C,D=[likelihood(o,a)[0] for o in (old[:4],alt[:4],old,alt)]
        assert D>C,(j,a,D,C)
        assert g*M<=4*(B-A) and u*M>=C-A and h*M<=D-B,(j,a,g,u,h)
        ties+=tie
    assert ties
    print('[PASS]',len(tests),'joint comparisons of opening and both tails,',ties,'thresholds')

if __name__=='__main__':
    check()
