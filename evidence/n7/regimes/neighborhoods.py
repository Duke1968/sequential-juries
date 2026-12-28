"""Explicit rational winning boxes for the strict witnesses."""
import csv,sys
from pathlib import Path
from fractions import Fraction as Q
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'core'))
from exact import scores,ORDERS

def boxes():
    with (base.parent/'search'/'witnesses.csv').open() as f:
        rows=list(csv.reader(f))[1:]
    for order,d,*xs in rows:
        a=[Q(int(x),int(d)) for x in xs]
        data=dict(scores(a,90))
        assert tuple(data)==ORDERS
        gap=Q(data[order]-max(v for o,v in data.items() if o!=order)-35,2**90)
        assert gap>0
        L=Q(7,4)+sum(Q(3*(6-i)+4,8)/x for i,x in enumerate(a))
        r0=min(v-u for u,v in zip([0]+a,a+[1]))/3
        r=min(gap/(2*L),r0)
        h=1
        while Q(1,h)>r: h*=10
        yield order,d,' '.join(xs),int(r*h),h,gap.numerator,gap.denominator

if __name__=='__main__':
    try:
        if not __debug__: raise ValueError('enable assertions')
        records=list(boxes())
        with (base/'boxes.csv').open('w') as f:
            w=csv.writer(f)
            w.writerow(['winner','center_den','center_numerators','radius_num','radius_den','gap_num','gap_den'])
            w.writerows(records)
        print('[PASS]',len(records),'certified winning neighborhoods, all 5040 rivals including the winner checked at each center')
    except Exception as exc:
        print('[FAIL]',type(exc).__name__,str(exc))
        sys.exit(1)
