"""Run with python3 n7/core/verify.py."""
from exact import Q,rho,scores,winners,ORDERS,joint
import sys
examples=[('3564210',(10,13,14,104,105,106,118),1237),('4563210',(4,5,6,1076,1077,1088,1367),4222),
('3456210',(1,6,7,10,11,12,13),19),('2456310',(1,2,3,4,5,6,7),13),
('2356410',(1,8,9,13,14,15,16),25),('3456120',(18,19,20,30,49,52,53),57),
('3465210',(2,3,4,12,14,15,16),62),('3465120',(56,57,58,137,177,178,192),1127)]
def check():
    if not __debug__: raise ValueError('enable assertions')
    n=0
    for j,(want,row,den) in enumerate(examples+[('',(1,2,4,8,16,32,64),100)]):
        a=tuple(Q(x,den) for x in row)
        data=dict(scores(a,80))
        assert tuple(data)==ORDERS
        best=max(data.values())
        sample=set(ORDERS[j::739])|{o for o in ORDERS if data[o]+35>best}
        for o in sorted(sample):
            y=rho(a,o)
            assert data[o]<=y*(1<<80)<data[o]+35,(a,o,'gain sum')
            assert y==joint(a,o),(a,o,'joint likelihoods')
            n+=1
        if want:
            assert data[want]==best and max(v for o,v in data.items() if o!=want)+35<best,(row,want,max(data,key=data.get))
            print('[PASS] unique global maximum',want,row,'/',den,flush=True)
        if j==0: assert winners(a,12)==winners(a,90)
    print(f'[PASS] n=7, {j+1} full scans, {n} exact joint-likelihood cross-checks, coarse/refined winners agree')
if __name__=='__main__':
    try: check()
    except Exception as e:
        print('[FAIL]',type(e).__name__,e)
        sys.exit(1)
