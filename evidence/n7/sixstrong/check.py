"""Exact conditional tests of the stopped insertion comparison."""
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import advance,root,joint,rho

def K(q,t):
    return (t+q)/(2+q*(t-q))

def theta(c):
    return c*(6-c*c)/(4+2*c*c)

def case(row):
    x,y,h,b,c,d,a=row
    if y<=x/2 or h>=a or a>=min(b,c,d):return
    u,U=K(-x/2,y),K(x/2,y)
    if u>=h:return
    if d>theta(c) and d>c:return
    if d>c and b>2*c and K(-a,b)<c and U<a:return
    small=d>theta(c) and b<d/8
    lam=a*(h*h-u*u)/(h*(a*a-u*u))
    states,_=advance(root(x.as_integer_ratio()),y.as_integer_ratio(),2)
    final=Q()
    for state in states:
        values=[]
        for order in ((h,b,c,d,a),(b,c,d),(a,b,c,d)):
            V=Q()
            live=[state]
            for i,t in enumerate(order,3):
                live,g=advance(live,t.as_integer_ratio(),i)
                if i==7:final+=g
                else:V+=g
            values.append(V)
        old,delete,swap=values
        diff=delete-old if small else (1-lam)*delete+lam*swap-old
        assert diff>=0 and (state[-1]!=1 or diff>0),(row,state[-1],diff)
    if not final:
        A=sorted(row)
        orders=[(x,y)+tail for tail in ((h,b,c,d,a),(b,c,d,a,h),(a,b,c,d,h))]
        codes=[''.join(str(A.index(v)) for v in order) for order in orders]
        vals=[rho(A,o) for o in codes]
        assert vals[0]<max(vals[1:])
        assert vals==[joint(A,o) for o in codes]
    return U<a,d>c,d>theta(c),not final,small

def run():
    if not __debug__:raise RuntimeError('enable assertions')
    rng=Random(2112)
    tests=[]
    for _ in range(2000):
        x,y,h,a,b,c,d=[Q(v,200) for v in rng.sample(range(1,200),7)]
        h,a,b,c,d=sorted([h,a,b,c,d])
        for B,C,D in [(b,c,d),(b,d,c),(d,c,b)]:
            v=case((x,y,h,B,C,D,a))
            if v:tests.append(v)
    for j in range(1,8):
        for h,a,b,c,d in [(10,15,40,92,91),(19,22,47,99,97),(31,33,61,95,94),
                          (11,21,60,30,39),(11,21,61,30,39)]:
            x,y=2*j,2*j+1
            if len({x,y,h,a,b,c,d})<7:continue
            v=case(tuple(Q(w,100) for w in (x,y,h,b,c,d,a)))
            if v:tests.append(v)
    for j in range(1,28):
        for h,a,b in [(10,13,15),(11,18,21),(25,26,30),(20,29,44),(45,62,70)]:
            row=tuple(Q(v,1000) for v in (j,2*j,h,b,990,945,a))
            if len(set(row))!=7:continue
            v=case(row)
            if v:tests.append(v)
    counts=[sum(z) for z in zip(*tests)]
    assert all(counts) and len(counts)==5
    print('[PASS]',len(tests),'stopped insertions,',counts[0],'active agreement branches,',
          counts[1],'ascending fifth-sixth,',counts[2],'above theta,',counts[3],'seventh copies,',counts[4],'small-b deletions')
if __name__=='__main__':
    try:run()
    except Exception as e:print('[FAIL]',type(e).__name__,e);sys.exit(1)
