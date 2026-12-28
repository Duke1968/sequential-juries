"""Rank roots, secants and independent four-path polynomial in the q1 drivers."""
from collections import Counter
from fractions import Fraction as R
from itertools import permutations,product
from math import comb
from pathlib import Path
import argparse
import re
import sympy as sp
from sympy.polys import ring,ZZ

assert __debug__

def ordered_polynomial():
    # Enumerate two active votes starting at signed prior j. Write
    # beta=D1² D2 so each probability-weighted final square has one
    # denominator factor beta apart from the common 16*a*b.
    poly,j,r,T=ring('j,r,T',ZZ)
    def expectation(a,b):
        p,q=poly.zero,poly.one
        for prior in (j,-j):
            A=a+prior
            D=2+T*prior*(a-prior)
            for sign in (1,-1):
                u=b*D+sign*A
                beta=2*D**2+T*A*(sign*b*D-A)
                p,q=p*beta+q*A*u**3,q*beta
        return p,q
    p,q=expectation(r,1)
    m,n=expectation(1,r)
    delta=(p*n-m*q).exquo(r*(1-r*r))
    raw=4*delta-q*n*(4-T*(2-T+(10-4*T)*j*j))
    assert all(i%2==k%2==0 for i,k,_ in raw)
    terms={(i//2,k//2,l):int(c) for (i,k,l),c in raw.items()}
    shape=tuple(max(key[a] for key in terms) for a in range(3))
    assert shape==(17,6,18)
    # Direct coefficient of z^i in d^(N-k)(l+h*z)^k(1+z)^(N-k).
    for axis,(l,h,d) in enumerate([(0,1,4),(1,4,4),(0,1,1)]):
        N=shape[axis]
        table=[[d**(N-k)*sum(comb(k,a)*h**a*l**(k-a)*comb(N-k,i-a)
                               for a in range(min(k,i)+1))
                for k in range(N+1)] for i in range(N+1)]
        out=Counter()
        for power,coeff in terms.items():
            for i,row in enumerate(table):
                key=power[:axis]+(i,)+power[axis+1:]
                out[key]+=coeff*row[power[axis]]
        terms=out
    assert len(terms)==18*7*19
    assert min(terms.values())==0 and sum(c>0 for c in terms.values())==2250
    assert sum(c==0 for c in terms.values())==144

ordered_polynomial()

def zero(x):
    assert sp.cancel(x)==0

def secants():
    T,j,r,v,h,k,V,U=sp.symbols('T j r v h k V U')
    D=lambda v,h:2+T*v*(h-v)
    P=lambda v,h:(h+v)*D(v,h)/(4*h)
    K=lambda v,h:(h+v)/D(v,h)
    # q1four mode 0. The two inputs V,U at the second of the two
    # exchanged voters stay symbolic to separate the two signs.
    delta=1-r
    zero((P(j,r)-P(j,1))/delta-j*(2-T*(r+j*j))/(4*r))
    zero((K(j,r)-K(j,1))/delta+2*(1-T*j*j)/(D(j,r)*D(j,1)))
    du=(U-V)/delta
    zero((P(U,1)-P(V,r))/delta-
         (du*(2+T*(1-V*V-V*U-U*U))-V/r*(2-T*(r+V*V)))/4)
    for sign in (1,-1):
        a,b=K(sign*V,r),K(sign*U,1)
        dd=T*(sign*((V+U)/2+(r+1)*du/2)-(V+U)*du)
        zero((D(sign*U,1)-D(sign*V,r))/delta-dd)
        zero((b-a)/delta-(2*(1+sign*du)-(a+b)*dd)/
             (D(sign*U,1)+D(sign*V,r)))
    # Lower bound in T,j is decreasing, corners T=1,j=1/2 give 3/8.
    F=1-T*(2-T+(10-4*T)*j*j)/4
    zero(-4*sp.diff(F,T)-2*(1-T)-(10-8*T)*j*j)
    assert F.subs({T:1,j:R(1,2)})==R(3,8)

    # q1open/q1down. Difference in initial probabilities and biases.
    half=R(1,2)
    L=(1+1/r)*(8-T*(1+r*r))/32
    zero((P(half,r)-P(r/2,1))/delta-L)
    for i,A,B in [(1,8,1),(-1,24,7)]:
        denom=(8+T*(2*i*r-r*r))*(8+T*(2*i*r-1))
        zero((K(i*r/2,1)-K(i*half,r))/delta-2*(A-T*(2*r*r+B*r+2))/denom)
    # Sign of slope partials on [0,1]^2 by homogeneous coefficients.
    f=1-(1-T)*(1+k)/(4-k*T)+(1-T)*k*(k-T)/(4-k*T)**2
    for var,sign in ((T,1),(k,-1)):
        p=sp.Poly(sp.cancel(sign*sp.diff(f,var)*(4-k*T)**3),T,k)
        N,M=p.degree_list()
        poly=sp.Poly(sp.cancel((1+v)**N*(1+h)**M*
                        p.as_expr().subs({T:v/(1+v),k:h/(1+h)})),v,h)
        assert min(poly.coeffs())>0
    H=1-T*(1+(1-T)*r*r)/4
    zero(-4*sp.diff(H,T)-(1-r*r)-2*(1-T)*r*r)

    # Active derivative recursion for second moments and fourth clipping.
    V=v*v
    tV=T*V
    A=h*h-V
    ratio=T*A/(1-tV)
    d=4-ratio*tV
    gain=A*(1-tV)/d
    zero(sp.diff(gain,h)-8*h*(1-tV)/(d*d))
    zero(sp.diff(gain,v)-2*v*(1-tV)*(ratio*(ratio-tV)/(d*d)-(1+ratio)/d))
    zero(sp.diff(gain,T)+2*A*V*(2-ratio)/(d*d))
    clip=-(v-h)**2/h
    zero(sp.diff(clip,v)+2*(v-h)/h)
    zero(sp.diff(clip,h)-(v-h)*(v+h)/(h*h))
    assert 1-R(3,4)**2==R(7,16)

secants()

# Informative q=1 ranks before the five removals.
ranks=Counter()
for i,j,k,l,m,n,o in permutations(range(7)):
    if 6 not in (k,l) or min(j,k,l)==0 or n<o: continue
    if l==6 and o!=min(m,n,o):continue
    if i==0:
        word='four' if l==6 else 'third'
    elif m==0:
        word='fifth'
    else:
        assert o==0
        word=('open' if l==6 else 'down') if i>j else ('inc4' if l==6 else 'inc3')
    ranks[word]+=1
assert ranks==dict(four=40,third=60,fifth=60,open=60,down=60,inc4=60,inc3=60)
assert sum(ranks.values())==400
for a,b,c,d,e in permutations((0,1,2,4,5)):
    for word in ((c,d,e,3,b,a,6),(b,d,e,3,c,a,6),
                 (b,c,e,3,d,a,6),(c,d,e,3,a,b,6)):
        assert sorted(word)==list(range(7))
        assert word[3]==3 and word[6]==6
    # q1four substitutes the old opener in last place and makes its
    # previous final voter available in any of the five high slots.
for a,b,c,d,e in permutations((1,2,4,5,6)):
    for word in ((c,d,e,3,b,a,0),(b,d,e,3,c,a,0),
                 (b,c,e,3,d,a,0),(0,2,1,3,4,5,6)):
        assert sorted(word)==list(range(7)) and word[3]==3
        back=[None]*7
        for index,original in enumerate(word):
            back[original]=index
        assert back[3]==3 and all(back[original]==index for index,original in enumerate(word))
for a,b,c,d in permutations((0,1,2,3)):
    for word in ((b,c,d,a),(a,c,d,b),(a,b,d,c),(a,b,c,d)):
        assert sorted((*word[:3],6,word[3],4,5))==list(range(7))

S=2**26
xs=range(4,8)
panels=set(product(range(2),xs))
down=set(product(xs,repeat=2))
excluded={(i,j) for i,j in down if i*S//8>2*S//3 and j*S//8>=7*S//8}
assert excluded=={(6,7),(7,7)}
assert 3*(2*S//3)<2*S<3*(2*S//3+1)
assert S%8==0 and S%(4*8)==0
# Four and open trim by partial order only. After intersection the
# componentwise minimum and maximum vectors both satisfy that order.
for i,j in down-excluded:
    assert (i*S//8<2*S//3+1 if j==7 else j*S//8<7*S//8)
    assert max(S,(i+1)*S//8,(j+1)*S//8)>2*S//3
# Half-threshold joins and lifting the nonnegative fine grid to 2^24.
for a in [0,1,2,3,S//2,S//2+1,2*S//3,2*S//3+1,S]:
    assert 4*(a//4)<=a<=4*((a+3)//4)

spec={
 'q1down':(down,r'x(\d) w(\d) visits (\d+) depth (\d+) swap (\d+) centered (\d+)',
            ['q2open 128 exact secant boxes, 256 gradients, 8 fourth-copy switches']),
 'q1four':(panels,r'm(\d) y(\d) visits (\d+) center (\d+) swaps (\d+) first-last (\d+) depth (\d+)',
            ['ordered pair from a biased prior, 2250 positive coefficients',
             '238 rational values and slopes, 81 first–last comparisons, 115 middle bounds (30 thresholds), one obstruction']),
 'q1open':(panels,r'q1open m(\d) j(\d) visits (\d+) max (\d+) center (\d+) reversal (\d+)',
            ['q1open 280 exact likelihood differences, gradient secants and opening lower bounds'])
}
def check_log(job,path):
    expected,pattern,aux=spec[job]
    visited={}
    details=[]
    with path.open() as source:
        for line in source:
            assert '[FAIL]' not in line
            if not line.startswith('[PASS] '):continue
            entry=line[7:].strip()
            match=re.fullmatch(pattern,entry)
            if not match:
                details.append(entry)
                continue
            i,j,*vals=map(int,match.groups())
            assert (i,j) in expected and (i,j) not in visited
            if job=='q1four':
                n,center,swap,change,depth=vals
                assert depth<=54 and n<=8_000_000
                assert (swap if i else change)==0
                record=(n,depth,center,swap+change)
            else:
                n,depth,first,second=vals
                assert depth<=(55 if job=='q1down' else 58) and n<=20_000_000
                record=tuple(vals)
            if job=='q1down' and (i,j) in excluded:
                assert record==(0,0,0,0)
            else:
                assert n>0 and depth>0 and sum(record[2:])>0
                omitted=n+1-2*sum(record[2:])
                assert omitted>=0 and (job=='q1down' or omitted==0)
            visited[i,j]=record
    assert details==aux and set(visited)==expected
    def stats(keys):
        n,d,a,b=zip(*(visited[key] for key in keys))
        return sum(n),max(d),sum(a),sum(b)
    if job=='q1four':
        assert stats({w for w in panels if w[0]==0})==(3510800,30,1439992,315410)
        assert stats({w for w in panels if w[0]==1})==(8277476,31,3634012,504728)
    elif job=='q1open':
        assert stats(expected)==(22382490,30,6038953,5152296)
    else:
        n,m,r,c=stats(expected)
        assert (n,m,r,c)==(11908195,33,1413540,4538161)
        assert n+len(expected-excluded)-2*(r+c)==4807
    return stats(expected)[0]

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--replay',type=Path,help="central full01 output directory")
parser.add_argument('--job',choices=list(spec),action='append')
args=parser.parse_args()
assert not args.job or args.replay
report=[]
if args.replay:
    for job in args.job or spec:
        n=check_log(job,args.replay/(job+'--run')/'replay.log')
        report.append(f'{job} {n} visits')
print('[PASS] q1 roots, 400 ranks, two empty panels, secants, 2250 positive and 144 zero coefficients',*report)
