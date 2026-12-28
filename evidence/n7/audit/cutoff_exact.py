"""Independent exact margins on M/a6=3/2 and a common two-sided ratio neighborhood."""
from fractions import Fraction as Q
from likelihood import exhaustive
from itertools import permutations

ROWS=(
    ('3456210',(42,43,44,45,79,80,120),240,5252551),
    ('2456310',(28,48,54,70,79,80,120),240,69914717),
    ('2356410',(54,56,57,77,79,80,120),240,1532573),
    ('3456120',(2842,2962,3004,3225,4748,6600,9900),100000,38891),
)

def verify():
    allwords=set(map(''.join,permutations('0123456')))
    # Vary only the strongest coordinate by a6 times the ratio displacement.
    step=Q(1,10**10)
    for name,nums,b,bound in ROWS:
        a=tuple(Q(x,b) for x in nums)
        assert all(x<y for x,y in zip((0,)+a,a+(1,))) and 2*a[6]==3*a[5]
        scores,_=exhaustive(nums,b)
        assert set(scores)==allwords
        second=max(s for w,s in scores.items() if w!=name)
        gap=scores[name]-second
        runners=sorted(w for w,s in scores.items() if s==second)
        L=Q(7,4)+sum((22-3*i)/(8*x) for i,x in enumerate(a))
        r=step*a[5]
        assert r<min(a[0]/2,a[6]-a[5],1-a[6])
        assert min(abs(2*x-a[6]) for x in a[:6])>r
        assert gap>Q(bound,10**12)>2*L*r
        print('[PASS]',name,'runner(s)',','.join(runners),'gap times 10^12 floor',gap*10**12//1,
              'q',sum(2*x<=a[-1] for x in a),flush=True)
    print('[PASS] 20160 exact scores, four necessary orders at every ratio within 10^-10 of 3/2')

if __name__=='__main__':
    try:
        if not __debug__:raise ValueError('enable assertions')
        verify()
    except Exception as e:
        import traceback
        print('[FAIL]',type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno)
        raise SystemExit(1)
