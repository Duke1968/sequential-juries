"""Reconstruct AV's displayed integer table independently from rational values."""
from fractions import Fraction as F
from itertools import islice, product
from math import ceil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def check(ok,label):
    if not ok:
        raise ValueError(label)


def centered(f, center):
    # Newton differences at center + j/512. The cleared expressions have
    # degree <=6. The seven values lie inside the original real domains.
    delta = F(1,512)
    values = [f(center+i*delta) for i in range(7)]
    out = [F(0)]*7
    basis = [F(1)]
    for i in range(7):
        for j,b in enumerate(basis):
            out[j] += b*values[0]
        values = [y-x for x,y in zip(values,values[1:])]
        basis = [(x/delta-i*y)/(i+1)
                 for x,y in zip([F(0)]+basis,basis+[F(0)])]
    return out


def polynomials(B,t,c):
    q = F(1,2)-c
    J = (2+t)/8
    H = F(75,16)*B-F(125,32)
    k = F(7*(2-B)+36*(B-1),1000)
    L = (F(59,1000)-F(21,2000)*t+c*B*F(2,75)-F(197,4000)*(1-q)*(2-B))

    def S(s):
        l = B*s/2
        r = (1-3*l+t*s*(3-2*s)*(1+l)/2 if B==1
             else (1-F(3,4)*(2-t)*s)**2)
        D = (1-s)*(8*s*(B-H*s*s/4)+(1-l)*r)/64
        E = (1-s)*s*(1-l)**2/8
        ds = (41+21*s-49*c)/100
        return 10000*((1-t*ds)*(q*D+J*E)+k*s)+4900*t*D*(c-F(1,8))**2

    def V(v):
        cv = (15+60*v-46*c)/100
        left = (1-t*cv)*(q*B+J)+J*(1+t/8)**2*B*v
        right = F(3,4)*max(0,J-q)*(B*v)**2+F(23,50)*t*B*(c-F(1,8))**2
        return 1250*(1-v)*v*(left+right)-(10000*k+600*(1-q)*(2-B))*v
    return S,V,10000*L,10000*(L+k*(1-t/2)*q)


def vertex(a,b,d,left,right):
    f = lambda z:a+z*(b+z*d)
    if d<0:
        peak = min(right,max(left,F(-b,2*d)))
        return f(peak)
    return max(f(left),f(right))


def generate(f,center,limit):
    left,right = -center,limit-center
    p = centered(f,center)
    top = vertex(*p[4:],left,right)
    outer = vertex(p[2],p[3],top,left,right)
    a = ceil(p[0])
    b = ceil(abs(p[1]))*(1 if p[1]>0 else -1)
    d = ceil(outer)
    m = ceil(vertex(a,b,d,left,right))
    return (a,b,d,m),p,outer


def rows():
    for B,t,c in product((1,2),(F(1,4),F(1)),(F(0),F(11,32))):
        sc,vc = [(F(42,100),F(25,100)),(F(56,100),F(40,100))][B-1]
        S,V,L,U = polynomials(B,t,c)
        yield (B,t,c), generate(S,sc,F(3,4)),generate(V,vc,F(42,100)),L,U


def printed():
    # The eight entries alone supply comparison targets, not inputs.
    with (ROOT/'abbreviated/exchange/highA.md').open(encoding='utf-8') as f:
        for line in islice(f,49,57):
            fields = [s.strip().strip('$') for s in line.strip().strip('|').split('|')]
            check(len(fields)==5,'columns')
            yield (tuple(map(F,fields[:3])),
                   tuple(map(int,fields[3].split(','))),
                   tuple(map(int,fields[4].split(','))))


def verify():
    # Tangent to M+7M^2/16+(1-M)^2(2-s)/(8(1-s)) at (.35,.5).
    m,s = F(7,20),F(1,2)
    value = m+7*m*m/16+(1-m)**2*(2-s)/(8*(1-s))
    dm = 1+7*m/8-(1-m)*(2-s)/(4*(1-s))
    ds = (1-m)**2/(8*(1-s)**2)
    base = value-m*dm-s*ds
    check(base==F('0.16984375') and dm>0,'tangent intercept')
    check(base+F(59,200)*dm>F(41,100) and F(59,100)*dm<F(49,100)
          and ds>F(21,100),'AV dissent plane')
    check(F(9,8)**2/F(4,9)<3,'confirmation')
    # Bounds for the rectangle and the t chord.
    check(F(41,100)+F(21,100)*F(3,4)<F(57,100),'D_s')
    check(F(15,100)+F(60,100)*F(42,100)<F(41,100),'C_v')
    cost = (F(57,400)*(F(1,64)+F(3,256))+F(41,25600))*F(3,8)**2
    check(cost==F(5067,6553600)<F(8,10000),'chord')
    check(1-3*F(3,8)+F(1,4)*F(3,4)*(3-F(3,2))*(1+F(3,8))/2
          ==F(35,512),'R lower bound')
    check(F(3,4)**2-F(1,2)==F(1,16),'R square majorant')

    copy = tuple(printed())
    check(len(copy)==8,'row count')
    first,combined = [],[]
    for i,(params,S,V,L,U) in enumerate(rows(),1):
        check((params,S[0],V[0])==copy[i-1],f'AV row {i}')
        for (a,b,d,m),p,outer in (S,V):
            check(p[0]<=a and 0<=p[1]/b<=1 and outer<=d<0
                  and m>=a,f'AV majorant {i}')
        first.append(L-S[0][-1])
        combined.append(U-S[0][-1]-V[0][-1])
        if i==7:
            x,y = S[1],V[1]
            check(332<x[0]<333 and 60<x[1]<61,'row 7 constant and slope')
            check(100*x[2]<=-33889 and 82391<=100*x[3]<=82392 and
                  100*x[4]<=-5818 and -9024<=100*x[5]<=-9023 and x[6]==0,
                  'row 7 quadratic tail')
            check(-5818+F(56,100)*9024<0 and -33889+F(19,100)*82392<-18200,
                  'row 7 hand bound')
            check(y==[F(a) for a in ('225.84375','-14.53125','-1509.9609375',
                                     '-155.2734375','0','0','0')],'row 7 V polynomial')
    check(min(first)==F(6935,192)>36 and first[3]==min(first),'first margin')
    check(min(combined)==9 and combined[6]==9 and combined.count(9)==1,'joint margin')
    check(min(first+combined)-10000*cost==F(20781,16384)>0,'net margin')
    print('[PASS] AV all 64 integers, row 7 coefficients, margins 6935/192 and 9, '
          'net slack >= 20781/16384 in table units')


if __name__=='__main__':
    verify()
