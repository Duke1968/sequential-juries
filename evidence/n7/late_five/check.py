"""Rational diagnostics for the late-position theorem, independent of its proof."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import scores,joint


def scalar():
    c=Q(8,5)
    t=Q(25,64)
    assert (3-t)/4+t*t/16>Q('.66') and -Q(1,4)+t/8<=-Q('.2')
    derivative=lambda x:4*x*x-9*x+3
    assert derivative(Q('.406'))>0>derivative(Q('.407'))
    assert Q('.407')*Q('.593')*(3-Q('.406'))**2/8<Q('.204')
    assert Q(4,27)<Q('.15')
    B=lambda w:(1+w)/2*((c-(1+w)/2)**2+Q('.15'))
    A=lambda w:(1+w)/2*B((1+w)/2)
    assert B(Q(1,2))<B(Q(0)) and B(Q(1))+((c-1)*(c-3)+Q('.15'))/2>0
    u=Q(3,4)
    assert 3*u**4>Q('.4356') and 4*u**4>Q('1.0956')
    d5=u*(1-u**4)-Q('1.0956')/4
    assert d5<Q('.239')
    for v,h,U,L in [('0','.3','.286','.327'),('.3','.5','.345','.364'),
                     ('.5','.55','.377','.385'),('.55','1','.389','.3897')]:
        v,h,U,L=map(Q,(v,h,U,L))
        a=u*(1-h*h)
        d=u*h*h+max(Q(0),a-Q('.66'),2*a-Q('1.0956'))/4
        assert min(d,d5)+Q('.15')<U<L<(A(v)+A(Q(0)))/2
    assert t*Q(7,8)**2<Q(1,3)
    assert (1-t*Q(3,4)**2)/4>Q('.19')>Q('.18')>Q('.204')*Q(7,8)
    assert c*c-Q(15,16)**2>4*Q('.42')
    def J(v,d,w):
        s=(1+v)/2
        return s*((c-s)**2+Q('.204')*d*d)+Q('.42')*w*v*(1-v*v)
    for d in map(Q,[0,1]):
        for v in [Q(0),Q(7,8)]:
            assert J(v,d,Q(0))>Q('.41')+Q('.19')*d*d
        assert J(Q(0),d,t)>J(Q(3,4),d,t)
    s=Q(15,16)
    assert (c-s)*(c-3*s)/2+Q('.42')*t*(1-3*Q(7,8)**2)>-Q('.62')
    assert Q('.62')*Q(3,8)/8<Q('.03')
    # Homogenize (1+y)(41+19 y²)/800 - .03 y - (3/16)y²(1-y²/4)².
    mono=[Q(41,800),Q(41,800)-Q('.03'),Q(19,800)-Q(3,16),
          Q(19,800),Q(3,32),Q(0),-Q(3,256)]
    transformed=[6400*sum(mono[i]*comb(6-i,j-i) for i in range(j+1)) for j in range(7)]
    assert transformed==[328,2104,4552,3880,1048,112,93]
    assert J(Q(3,4),Q(0),Q(0))==Q(5887,12800)
    assert Q('.42')*Q(3,4)*(1-Q(3,4)**2)==Q('.1378125')
    for a,target in [(Q(1,4),Q(3,16)),(Q(3,8),Q(9,32))]:
        assert Q(21,64)-Q('.204')*(1-Q(7,8)*a)<target
    for a,d,F,M,floor in [(Q(1,4),0,'.415',Q(7,16),'.10'),
                           (Q(1,4),1,'.5239',Q(7,16),'.055'),
                           (Q(3,8),1,'.5239',Q(37,64),'.0013')]:
        assert Q(F)-M+a*J(Q(3,4),Q(d),t)-Q('.204')*d*d>Q(floor)


def through_four(row):
    r,q,p,C=row[3:]
    def moment(s,b):
        assert s<b*b
        return s+(b*b-s)*(1-s)**2/((2-s)**2-s*b*b)
    v=r/2
    m=Q(0)
    for w in (v,-v):
        D=2+w*(q-w)
        m+=(q+w)*D/(4*q)*moment(((q+w)/D)**2,p)
    return Q(1,2)+C/4+m/(4*C)


def check():
    scalar()
    rows=[(1,2,3,4,5,10,16),(1,996,997,998,999,1000,1600),
          (995,996,997,998,999,1000,1600),(1,2,3,4,5,1000,1600),
          (3,14,15,17,53,60,97),(3,14,15,17,53,60,120)]
    for raw in rows:
        for den in [raw[-1]+1,10**7]:
            row=tuple(Q(v,den) for v in raw)
            F=through_four(row)
            assert F<=joint(row,'3456210')
            late={o:v for o,v in scores(row,bits=140) if o.index('6')>=4}
            assert len(late)==2160 and max(late.values())+35<F*2**140,raw
            for j in [4,5,6]:
                best=max((o for o in late if o[j]=='6'),key=late.get)
                assert joint(row,best)<F,(raw,best)
    # Distinct obstructions to extending the benchmark or the full ADO comparison.
    row=tuple(Q(i,10**6) for i in (995,996,997,998,999,1000,1450))
    assert through_four(row)<joint(row,'1345620')<joint(row,'3456210')
    row=tuple(Q(i,101000000) for i in (45971,50363,58944,97346,98537,100000,101000))
    assert joint(row,'2345610')>joint(row,'3456210')
    print('[PASS] late positions, rational bounds and coefficients,',
          2*len(rows),'profiles × 2,160 late orders, two exact obstructions')


if __name__=='__main__':
    try:
        if not __debug__: raise RuntimeError('assertions disabled')
        check()
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,exc)
        sys.exit(1)
