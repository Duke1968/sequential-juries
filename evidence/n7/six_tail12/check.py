"""Exact diagnostics. The continuum argument is in verify.cpp."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys

base = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(base.parent), str(base/'core')]
from n7.five_last.witnesses import likelihood
from n7.single.rule import six_orders
from n7.six_zd.check import expected


def need(ok, evidence):
    if not ok:
        raise SystemExit(f'[FAIL] {evidence}')


def profile(nums, den, winners, ranks=None):
    a = tuple(Q(k,den) for k in nums)
    tops, value = six_orders(a,exhaustive=True)
    need(tops == winners, (a,tops))
    for o in winners:
        score, active = likelihood(o,(0,)+a)
        need(score == value, (a,o))
        if ranks:
            need(active == set(ranks), (a,o,active))
    return (0,)+a


def witnesses():
    profile((2,17,92,98,99,100),260,('346512','346521'),'23456')
    profile((1,2,80,81,82,83),400,('346512','346521'),'3456')
    profile((57,58,137,177,178,192),1127,('345621',))
    profile((2,12,85,86,87,100),270,('356412','356421'),'23456')
    profile((1,2,8350,8436,9176,10000),170000,('456312','456321'),'3456')
    profile((34,67,83511,84356,91762,100000),1715000,('456312','456321'),'23456')
    a = profile((134,166,745,772,887,1000),10000,('245631',))
    for o in ('356412','456312'):
        score, active = likelihood(o,a)
        need(len(active)==6, (o,active))
        for r in (o[:4]+'21','345621'):
            need(score>likelihood(r,a)[0], (o,r))
    print('[PASS] seven exact 720-order scans, five tied pairs and both reversal obstructions')


def conditional():
    count = 0
    for d in (Q(1,20),Q(1,2),Q(19,20)):
        L = d*d
        for i in range(1,17):
            for j in range(18):
                a,b = Q(i,17),Q(j,17)
                def diff(m):
                    return 2*(expected((d,a*d),b*d,m)-expected((a*d,d),b*d,m))/(d-a*d)
                T = diff(0)
                if b >= a:
                    need(T>=0, (d,a,b,T))
                    continue
                vals = []
                loss = 0
                for sign in (1,-1):
                    v = sign*b
                    D = 2+L*v*(1-v)
                    E = 2+L*v*(a-v)
                    m = 1-L*v*v
                    W = (1+a*a)*(1+m)+2*a*m-(1+a)*v*(1+m-L*a)-2*v*v
                    K = (1+v)/D
                    penalty = (1+v)*D/4 * max(0,K-a)**2/(a*(1-a))
                    H = m*m*W/(4*a*D*E)-penalty
                    need(H == diff(-2*sign), ('H',d,a,b,sign))
                    if K>a:
                        z = a*a-v*v
                        U = 4*(1-a)*(1+v)-z-2*L*v*((a-v)**2+2*v*(1-a*v))-L*L*v*v*z
                        need(H == (a-v)*U/(4*a*E*(1-a)), ('clip',d,a,b,sign))
                    vals.append(H)
                    loss += penalty
                need(T == sum(vals)-1+b*b/a, ('T',d,a,b))
                need(T >= -(a*a-b*b)/(4*(1-a)), ('T1',d,a,b))
                need(T >= (b*b+(1-b*b)*m/4)/a+(1+a)*m/4-1-loss, ('T2',d,a,b))
                count += 1
    print(f'[PASS] {count} active tied histories, both signed placements and clipping')


def insertion():
    rng = Random(3146821)
    for _ in range(120):
        M = Q(rng.choice((1,20,59,99)),100)
        t = M*M
        y = Q(rng.randrange(201,300),300)
        w = y * Q(rng.randrange(76,100),100)
        x = y * Q(rng.randrange(1,100),100)
        d = min(w,x) * Q(rng.randrange(1,100),100)
        def value(seq):
            p = likelihood(tuple(range(len(seq))),tuple(h*M for h in seq))[0]
            return 4*(p-Q(1,2))/M
        def K(v,h):
            return (v+h)/(2+t*v*(h-v))
        def P(v,h):
            return (v+h)*(2+t*v*(h-v))/(4*h)
        def dK(v,h):
            return (1-t*K(v,h)*(h-2*v))/(2+t*v*(h-v))
        def dP(v,h):
            return (2+t*(h*h-3*v*v))/(4*h)
        def m(h):
            return (12-4*t*h*h+t*t*h**4)/16
        delta = 4*w*(value((d,x,y,1,w))-value((x,y,1,w)))/(d*d)
        u = K(x/2,y)
        g = max(0,K(u,1)-w)
        grad = dP(x/2,y)*P(u,1)*g*g + P(x/2,y)*dK(x/2,y)*(
            dP(u,1)*g*g+2*P(u,1)*g*dK(u,1))
        cost = loss = 0
        for i in (1,-1):
            a = K(i*d/2,x)
            for j in (1,-1):
                b = K(j*a,y)
                p = P(i*d/2,x)*P(j*a,y)*P(b,1)
                diff = K(b,1)-w
                if i==j==1:
                    cost = 4*p*min(0,diff)**2/(d*d)
                else:
                    diff = max(0,diff)
                loss += 4*p*diff*diff/(d*d)
        need(delta >= max(m(1)*m(y)/2-grad/(2*x)-cost, m(1)*m(y)*m(x)-loss),
             ('insertion',x,y,M,w,d))
    print('[PASS] 120 exact comparisons of both insertion estimates')


if __name__ == '__main__':
    witnesses()
    conditional()
    insertion()
