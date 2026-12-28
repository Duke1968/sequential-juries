from fractions import Fraction as Q
from pathlib import Path
import itertools,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'core'))
from exact import advance,root

def B(a):
    z=[x.as_integer_ratio() for x in a]
    states=root(z[0]); value=a[0]/4
    for i,b in enumerate(z[1:],2):
        states,g=advance(states,b,i)
        value+=g
    return value

def target(a):
    x,b,h,z=a
    U=(x/2+b)/(2+x/2*(b-x/2))
    if h<=U and z<=U:
        h,z=max(h,z),min(h,z)
    return (min(x,h),max(x,h),b,z)

def check():
    if not __debug__:raise ValueError('assertions required')
    rows=0
    for A in itertools.combinations(range(1,14),4):
        for x,b,h,z in itertools.permutations(A):
            if b<max(x,h): continue
            a=tuple(Q(i,14) for i in (x,b,h,z))
            assert B(target(a))>B(a),a
            rows+=1
    for x,b in itertools.combinations(range(1,12),2):
        x,b=Q(x,12),Q(b,12)
        U=(x/2+b)/(2+x/2*(b-x/2))
        for h in (U,(U+b)/2):
            C=(U+h)/(2+U*(h-U))
            for z in (U/2,U,C,(b+C)/2):
                a=x,b,h,z
                assert B(target(a))>B(a),a
                rows+=1
    print('[PASS]',rows,'exact rotations including equality thresholds')
if __name__=='__main__':
    try:check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
